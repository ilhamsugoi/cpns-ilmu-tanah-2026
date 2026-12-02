"""
Generate a compact, deduplicated JSON dataset for the static web app
from spf.json, including S-1 Ilmu Tanah, Sumber Daya Lahan, Pertanian,
S-2 Ilmu Tanah & Pertanian, Bonus PPPK, Fungsional/Pelaksana classification,
and 100% verified office addresses + provinces.
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

from export_formasi_ilmu_tanah import (
    ALL_MAJOR_S1,
    EXACT_MAJORS,
    PERTANIAN_MAJORS,
    RELATED_SDL_MAJORS,
    clean_html_text,
    split_lokasi,
    split_pendidikan,
    to_int_or_none,
)
from office_addresses import classify_jabatan, resolve_office_info

BASE_DIR = Path(__file__).resolve().parent
INPUT_JSON = BASE_DIR / "spf.json"
WEB_DIR = BASE_DIR / "web"
OUT_JSON = WEB_DIR / "data" / "formasi.json"

S2_EXACT_MAJORS = {"S-2 ILMU TANAH"}
S2_SDL_MAJORS = {
    "S-2 SAINS TANAH",
    "S-2 MANAJEMEN SUMBER DAYA LAHAN",
    "S-2 MANAJEMEN SUMBER DAYA LAHAN KERING",
    "S-2 PENGELOLAAN SUMBER DAYA LAHAN",
}
S2_PERTANIAN_MAJORS = {
    "S-2 PERTANIAN",
    "S-2 ILMU PERTANIAN",
    "S-2 SAINS PERTANIAN",
    "S-2 ILMU ATAU SAINS PERTANIAN",
}

LOWER_WORDS = {"dan", "di", "ke", "dari", "untuk", "pada", "yang", "atau", "serta", "dalam", "dengan"}
UPPER_WORDS = {
    "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
    "APBN", "ASN", "BPPSDMP", "BRMP", "BPLIP", "BPMPT", "BBSDLP", "BSIP",
    "BPDAS", "BKSDA", "BBKSDA", "BPHL", "BPKH", "BPSILHK", "BBPMKP", "BBPKH",
    "BIN", "BPS", "BKKBN", "UIN", "KB",
    "DKI", "DIY", "NTB", "NTT", "PSP", "PPVTPP", "LIP", "TP", "S-1", "S-2", "D-IV",
    "CPNS", "PPPK", "UPT", "SDM", "RI",
}


def normalize_caps(text: str) -> str:
    """Convert ALL-CAPS government unit/job strings into clean Indonesian Title Case."""
    s = " ".join((text or "").strip().split())
    if not s:
        return ""
    letters = [ch for ch in s if ch.isalpha()]
    if not letters:
        return s
    upper_ratio = sum(1 for ch in letters if ch.isupper()) / len(letters)
    if upper_ratio < 0.85:
        return s

    words = s.split(" ")
    out: list[str] = []
    for idx, w in enumerate(words):
        if "/" in w:
            out.append("/".join(normalize_caps(part) for part in w.split("/")))
            continue
        clean = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if clean.upper() in UPPER_WORDS:
            out.append(w.upper())
        elif idx > 0 and clean.lower() in LOWER_WORDS:
            out.append(w.lower())
        elif "-" in w:
            parts = w.split("-")
            out.append("-".join(p.upper() if p.upper() in UPPER_WORDS else p.capitalize() for p in parts))
        else:
            out.append(w.capitalize())
    return " ".join(out)


def build_req_list(row: dict[str, Any]) -> list[dict[str, Any]]:
    items = list(row.get("persyaratan") or [])
    if str(row.get("is_butuh_str")) == "1":
        items.append(
            {
                "nama": "Surat Tanda Register (STR) Tenaga Kesehatan",
                "mandatory": 1,
                "jenis_formasi_nama": None,
            }
        )
    if (row.get("jenis_formasi") or "").upper() == "PENYANDANG DISABILITAS":
        items.append(
            {
                "nama": "Surat Keterangan Disabilitas dari Unit Kesehatan Pemerintah + Surat Disabilitas",
                "mandatory": 1,
                "jenis_formasi_nama": "PENYANDANG DISABILITAS",
            }
        )
        items.append(
            {
                "nama": "Link Video Disabilitas",
                "mandatory": 1,
                "jenis_formasi_nama": "PENYANDANG DISABILITAS",
            }
        )

    cleaned = []
    for item in items:
        nama = clean_html_text(item.get("nama"))
        if not nama:
            continue
        cleaned.append(
            {
                "n": nama,
                "w": 1 if (item.get("mandatory") == 1 or item.get("jenis_formasi_nama")) else 0,
                "jf": item.get("jenis_formasi_nama") or "",
            }
        )
    return cleaned


class Pool:
    def __init__(self) -> None:
        self._map: dict[str, int] = {}
        self.items: list[Any] = []

    def intern(self, value: Any) -> int:
        key = json.dumps(value, ensure_ascii=False, sort_keys=True)
        idx = self._map.get(key)
        if idx is None:
            idx = len(self.items)
            self._map[key] = idx
            self.items.append(value)
        return idx


def main() -> None:
    with INPUT_JSON.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    all_data: list[dict[str, Any]] = payload.get("data") or []

    edu_pool = Pool()
    desc_pool = Pool()
    req_pool = Pool()
    office_pool = Pool()

    records: list[dict[str, Any]] = []

    for row in all_data:
        pend_tokens = split_pendidikan(row.get("nama_pendidikan"))
        pend_set = set(pend_tokens)
        is_cpns = (row.get("jenis_pengadaan") or "").upper() == "CPNS"

        matched_exact = sorted(pend_set & EXACT_MAJORS)
        matched_related = sorted(pend_set & RELATED_SDL_MAJORS)
        matched_pertanian = sorted(pend_set & PERTANIAN_MAJORS)
        matched_all = sorted(pend_set & ALL_MAJOR_S1)

        matched_s2_exact = sorted(pend_set & S2_EXACT_MAJORS)
        matched_s2_sdl = sorted(pend_set & S2_SDL_MAJORS)
        matched_s2_pert = sorted(pend_set & S2_PERTANIAN_MAJORS)

        if is_cpns and matched_exact:
            cat = "ilmu_tanah"
            matched = matched_exact + matched_related + matched_pertanian
        elif is_cpns and matched_related:
            cat = "sdl"
            matched = matched_related + matched_pertanian
        elif is_cpns and matched_pertanian:
            cat = "pertanian"
            matched = matched_pertanian
        elif is_cpns and (matched_s2_exact or matched_s2_sdl or matched_s2_pert):
            cat = "s2"
            matched = matched_s2_exact + matched_s2_sdl + matched_s2_pert
        elif matched_all:
            cat = "pppk"
            matched = matched_all
        else:
            continue

        instansi = row.get("instansi") or ""
        lokasi = row.get("lokasi_formasi") or ""
        unit_induk_raw, unit_raw = split_lokasi(lokasi, instansi)
        unit_induk = normalize_caps(unit_induk_raw)
        unit = normalize_caps(unit_raw)
        jab = normalize_caps(row.get("nama_jabatan") or "")

        office = resolve_office_info(instansi, lokasi)
        office_idx = office_pool.intern(
            {
                "knt": office["kantor"],
                "alm": office["alamat"],
                "kot": office["kota"],
                "prv": office["prov"],
            }
        )
        edu_idx = edu_pool.intern(pend_tokens)
        desc_idx = desc_pool.intern(clean_html_text(row.get("jobdesc")))
        req_idx = req_pool.intern(build_req_list(row))

        records.append(
            {
                "id": row.get("id") or "",
                "cat": cat,
                "m": matched,
                "ev": row.get("nama_event") or "",
                "jp": row.get("jenis_pengadaan") or "",
                "ins": instansi,
                "kd": row.get("jabatan_kode") or "",
                "kj": classify_jabatan(row.get("jabatan_kode")),
                "jab": jab,
                "jf": row.get("jenis_formasi") or "",
                "q": to_int_or_none(row.get("jumlah")) or 0,
                "e1": unit_induk,
                "u": unit,
                "lok": lokasi,
                "oi": office_idx,
                "sn": office["sub_note"],
                "umin": to_int_or_none(row.get("usia_min")),
                "umax": to_int_or_none(row.get("usia_max")),
                "gmin": to_int_or_none(row.get("penghasilan_min")),
                "gmax": to_int_or_none(row.get("penghasilan_max")),
                "gp": row.get("group_pendidikan") or "",
                "ei": edu_idx,
                "di": desc_idx,
                "ri": req_idx,
            }
        )

    cat_order = {"ilmu_tanah": 1, "sdl": 2, "pertanian": 3, "s2": 4, "pppk": 5}
    records.sort(
        key=lambda r: (
            cat_order.get(r["cat"], 9),
            r["ins"],
            r["jab"],
            r["jf"],
            r["lok"],
        )
    )

    # Verify 100% office address coverage
    bad_offices = [o for o in office_pool.items if o["prv"] in ("", "-") or "lihat pengumuman" in o["alm"].lower()]
    if bad_offices:
        raise RuntimeError(f"Unmapped office addresses detected: {bad_offices[:5]}")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    bundle = {
        "meta": {
            "updated_at": datetime.now().strftime("%d %b %Y"),
            "source": "SSCASN BKN (sscasn.bkn.go.id)",
            "total_portal": len(all_data),
            "counts": {
                "ilmu_tanah": sum(1 for r in records if r["cat"] == "ilmu_tanah"),
                "sdl": sum(1 for r in records if r["cat"] == "sdl"),
                "pertanian": sum(1 for r in records if r["cat"] == "pertanian"),
                "s2": sum(1 for r in records if r["cat"] == "s2"),
                "pppk": sum(1 for r in records if r["cat"] == "pppk"),
            },
            "quotas": {
                "ilmu_tanah": sum(r["q"] for r in records if r["cat"] == "ilmu_tanah"),
                "sdl": sum(r["q"] for r in records if r["cat"] == "sdl"),
                "pertanian": sum(r["q"] for r in records if r["cat"] == "pertanian"),
                "s2": sum(r["q"] for r in records if r["cat"] == "s2"),
                "pppk": sum(r["q"] for r in records if r["cat"] == "pppk"),
            },
        },
        "pools": {
            "edu": edu_pool.items,
            "desc": desc_pool.items,
            "req": req_pool.items,
            "office": office_pool.items,
        },
        "items": records,
    }

    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))

    size_kb = OUT_JSON.stat().st_size / 1024
    print(f"Generated {OUT_JSON} ({size_kb:.1f} KB)")
    print(
        f"Records: {len(records)} | counts={bundle['meta']['counts']} | "
        f"offices: {len(office_pool.items)} (100% verified)"
    )


if __name__ == "__main__":
    main()
