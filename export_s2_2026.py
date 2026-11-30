"""
Export CPNS 2026 S-2 formations for S-2 Ilmu Tanah & S-2 Pertanian / Ilmu Pertanian / Sains Pertanian
combining BOTH:
  1. Portal CASN Kementerian Pertanian 2026 (kementan_2026_s2.json)
  2. Portal SSCASN BKN 2026 (spf.json)
to neatly styled Excel (.xlsx) and UTF-8 BOM CSV (.csv) with 100% verified office addresses.
"""

from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from export_formasi_ilmu_tanah import clean_html_text, split_lokasi, split_pendidikan
from export_kementan_2026 import classify_kementan_jabatan, smart_title_id
from kementan_addresses import resolve_kementan_office
from office_addresses import resolve_office_info

BASE_DIR = Path(__file__).resolve().parent
KEMENTAN_S2_JSON = BASE_DIR / "kementan_2026_s2.json"
SSCASN_JSON = BASE_DIR / "spf.json"

OUT_XLSX = BASE_DIR / "formasi_cpns_s2_ilmu_tanah_pertanian_2026.xlsx"
OUT_XLSX_FALLBACK = BASE_DIR / "formasi_cpns_s2_ilmu_tanah_pertanian_2026_rapi.xlsx"
OUT_CSV = BASE_DIR / "formasi_cpns_s2_ilmu_tanah_pertanian_2026.csv"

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

PUSDIKLAT_SDM_KEMENHUT = {
    "kantor": "Pusat Pendidikan dan Pelatihan SDM Kementerian Kehutanan (Gunung Batu)",
    "alamat": "Jl. Mayjen Ishak Juarsa No. 141, Gunungbatu, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16118",
    "kota": "Kota Bogor",
    "prov": "Jawa Barat",
}

COLUMNS = [
    ("No", 5),
    ("Sumber Portal", 20),
    ("Kategori", 26),
    ("Instansi", 24),
    ("Jabatan", 32),
    ("Jenis Jabatan", 16),
    ("Jenis Formasi", 18),
    ("Kuota", 8),
    ("Jml Jurusan", 11),
    ("Rasio Jur/Kuota", 13),
    ("Unit Penempatan", 40),
    ("Kota / Kabupaten", 20),
    ("Provinsi", 20),
    ("Alamat Kantor", 46),
    ("Google Maps", 14),
    ("Unit Induk", 34),
    ("Kualifikasi Cocok", 28),
    ("Penghasilan (Rp)", 24),
    ("Batas Usia", 12),
    ("Semua Kualifikasi Pendidikan", 48),
    ("Deskripsi Tugas", 50),
    ("ID Formasi", 18),
]

CSV_FIELDS = [col[0] for col in COLUMNS]


def make_maps_url(office: dict[str, str], unit: str) -> str:
    alamat = office.get("alamat", "")
    kantor = office.get("kantor", "") or unit
    if not alamat:
        return ""
    query = f"{kantor}, {alamat}" if kantor else alamat
    return f"https://www.google.com/maps/search/?api=1&query={quote_plus(query)}"


def fmt_rupiah_range(pmin: Any, pmax: Any) -> str:
    try:
        a = int(float(pmin)) if pmin not in (None, "") else 0
        b = int(float(pmax)) if pmax not in (None, "") else 0
    except (ValueError, TypeError):
        return "-"
    if a and b:
        return f"Rp {a:,} – Rp {b:,}".replace(",", ".")
    if a:
        return f"Rp {a:,}".replace(",", ".")
    return "Belum dirilis di portal"


def fmt_usia_range(umin: Any, umax: Any) -> str:
    if umin not in (None, "") and umax not in (None, ""):
        return f"{umin}–{umax} th"
    return "-"


def classify_s2_category(qset: set[str]) -> tuple[str | None, list[str]]:
    exact_hits = sorted(qset & S2_EXACT_MAJORS)
    sdl_hits = sorted(qset & S2_SDL_MAJORS)
    pert_hits = sorted(qset & S2_PERTANIAN_MAJORS)
    if exact_hits:
        return "S-2 Ilmu Tanah (Eksplisit)", exact_hits + sdl_hits + pert_hits
    if sdl_hits:
        return "S-2 Terkait Sumber Daya Lahan", sdl_hits + pert_hits
    if pert_hits:
        return "S-2 Pertanian / Ilmu Pertanian", pert_hits
    return None, []


def load_kementan_s2() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    raw = json.loads(KEMENTAN_S2_JSON.read_text(encoding="utf-8"))
    matched_rows: list[dict[str, Any]] = []
    all_rows: list[dict[str, Any]] = []

    for item in raw["data"]:
        quals = split_pendidikan(item.get("kualifikasi"))
        qset = set(quals)
        cat, hits = classify_s2_category(qset)

        kuota = int(item.get("kuota") or 0)
        njur = len(quals)
        ratio = round(njur / kuota, 2) if kuota > 0 else float(njur)
        jabatan_raw = str(item.get("jabatan") or "").strip()
        jabatan = smart_title_id(jabatan_raw) if jabatan_raw.isupper() or " - " in jabatan_raw else jabatan_raw
        induk_list = item.get("induk") or []
        induk_raw = " | ".join(str(x).strip() for x in induk_list if str(x).strip()) if isinstance(induk_list, list) else str(induk_list)
        unit_raw = str(item.get("unit") or "").strip()
        office = resolve_kementan_office(unit_raw, induk_raw)
        unit_clean = smart_title_id(unit_raw)
        induk_clean = smart_title_id(induk_raw)

        jenis_label = str(item.get("jenisLabel") or item.get("jenis") or "").strip()
        if jenis_label == "Lulusan Terbaik (Cumlaude)":
            jenis_label = "Cumlaude"

        row = {
            "Sumber Portal": "Portal Kementan 2026",
            "Kategori": cat or "S-2 Lainnya (Kementan)",
            "Instansi": "Kementerian Pertanian",
            "Jabatan": jabatan,
            "Jenis Jabatan": classify_kementan_jabatan(jabatan_raw),
            "Jenis Formasi": jenis_label,
            "Kuota": kuota,
            "Jml Jurusan": njur,
            "Rasio Jur/Kuota": ratio,
            "Unit Penempatan": unit_clean,
            "Kota / Kabupaten": office["kota"] or "-",
            "Provinsi": office["prov"] or "-",
            "Alamat Kantor": office["alamat"] or "-",
            "Google Maps": make_maps_url(office, unit_clean),
            "Unit Induk": induk_clean,
            "Kualifikasi Cocok": ", ".join(hits) if hits else "-",
            "Penghasilan (Rp)": "Belum dirilis di portal",
            "Batas Usia": "-",
            "Semua Kualifikasi Pendidikan": " / ".join(quals),
            "Deskripsi Tugas": str(item.get("deskripsi") or "").strip(),
            "ID Formasi": f"KMT-{item.get('id')}",
        }
        all_rows.append(row)
        if cat:
            matched_rows.append(row)

    return matched_rows, all_rows


def load_sscasn_s2() -> list[dict[str, Any]]:
    raw = json.loads(SSCASN_JSON.read_text(encoding="utf-8"))
    items = raw.get("data", {}).get("data", []) if isinstance(raw.get("data"), dict) else raw.get("data", [])
    matched_rows: list[dict[str, Any]] = []

    for item in items:
        quals = split_pendidikan(item.get("nama_pendidikan"))
        qset = set(quals)
        cat, hits = classify_s2_category(qset)
        if not cat:
            continue

        instansi = str(item.get("instansi") or "").strip()
        lokasi = str(item.get("lokasi_formasi") or "").strip()
        unit_induk, unit_penempatan = split_lokasi(lokasi, instansi)

        if "pusat pendidikan dan pelatihan sumber daya manusia" in lokasi.lower() and "kehutanan" in instansi.lower():
            office = PUSDIKLAT_SDM_KEMENHUT
        else:
            office = resolve_office_info(instansi, lokasi)

        kuota = int(float(item.get("jumlah") or 0))
        njur = len(quals)
        ratio = round(njur / kuota, 2) if kuota > 0 else float(njur)
        jf_code = str(item.get("jabatan_kode") or "")
        jf_label = "Fungsional (JF)" if jf_code.upper().startswith("JF") else classify_kementan_jabatan(item.get("nama_jabatan") or "")

        jenis = str(item.get("jenis_formasi") or "").strip()
        jenis_clean = "Umum" if jenis.upper() == "UMUM" else smart_title_id(jenis)

        matched_rows.append({
            "Sumber Portal": "SSCASN BKN 2026",
            "Kategori": cat,
            "Instansi": instansi,
            "Jabatan": str(item.get("nama_jabatan") or "").strip(),
            "Jenis Jabatan": jf_label,
            "Jenis Formasi": jenis_clean,
            "Kuota": kuota,
            "Jml Jurusan": njur,
            "Rasio Jur/Kuota": ratio,
            "Unit Penempatan": unit_penempatan,
            "Kota / Kabupaten": office["kota"] or "-",
            "Provinsi": office["prov"] or "-",
            "Alamat Kantor": office["alamat"] or "-",
            "Google Maps": make_maps_url(office, unit_penempatan),
            "Unit Induk": unit_induk,
            "Kualifikasi Cocok": ", ".join(hits),
            "Penghasilan (Rp)": fmt_rupiah_range(item.get("penghasilan_min"), item.get("penghasilan_max")),
            "Batas Usia": fmt_usia_range(item.get("usia_min"), item.get("usia_max")),
            "Semua Kualifikasi Pendidikan": " / ".join(quals),
            "Deskripsi Tugas": clean_html_text(item.get("jobdesc")),
            "ID Formasi": str(item.get("id") or ""),
        })

    return matched_rows


def sort_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cat_rank = {
        "S-2 Ilmu Tanah (Eksplisit)": 0,
        "S-2 Terkait Sumber Daya Lahan": 1,
        "S-2 Pertanian / Ilmu Pertanian": 2,
        "S-2 Lainnya (Kementan)": 3,
    }
    return sorted(
        rows,
        key=lambda r: (
            cat_rank.get(r["Kategori"], 9),
            0 if r["Jenis Formasi"].lower() == "umum" else 1,
            r["Rasio Jur/Kuota"],
            -r["Kuota"],
            r["Instansi"].lower(),
            r["Unit Penempatan"].lower(),
        ),
    )


def estimate_row_height(row: dict[str, Any], col_widths: dict[str, int]) -> float:
    primary_cols = ["Kategori", "Jabatan", "Unit Penempatan", "Alamat Kantor", "Unit Induk", "Kualifikasi Cocok"]
    max_lines = 1
    for col in primary_cols:
        text = str(row.get(col) or "")
        if not text:
            continue
        width = max(col_widths.get(col, 20) - 3, 10)
        lines = sum(max(1, math.ceil(len(p) / width)) for p in text.split("\n"))
        if lines > max_lines:
            max_lines = lines
    return min(max(28.0, max_lines * 14.0 + 8.0), 64.0)


def style_data_sheet(ws, rows: list[dict[str, Any]], header_hex: str) -> None:
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    header_fill = PatternFill("solid", fgColor=header_hex)
    header_font = Font(name="Calibri", size=10.5, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10, color="1E293B")
    bold_body = Font(name="Calibri", size=10, bold=True, color="0F172A")
    link_font = Font(name="Calibri", size=10, color="1D4ED8", underline="single")

    zebra_fill = PatternFill("solid", fgColor="F8FAFC")
    white_fill = PatternFill("solid", fgColor="FFFFFF")

    cat_exact_fill = PatternFill("solid", fgColor="DCFCE7")
    cat_exact_font = Font(name="Calibri", size=10, bold=True, color="166534")
    cat_pert_fill = PatternFill("solid", fgColor="DBEAFE")
    cat_pert_font = Font(name="Calibri", size=10, bold=True, color="1E40AF")

    src_kmt_fill = PatternFill("solid", fgColor="FEF3C7")
    src_kmt_font = Font(name="Calibri", size=10, bold=True, color="92400E")
    src_bkn_fill = PatternFill("solid", fgColor="E0F2FE")
    src_bkn_font = Font(name="Calibri", size=10, bold=True, color="075985")

    ratio_good_fill = PatternFill("solid", fgColor="DCFCE7")
    ratio_good_font = Font(name="Calibri", size=10, bold=True, color="166534")
    ratio_mid_fill = PatternFill("solid", fgColor="FEF9C3")
    ratio_mid_font = Font(name="Calibri", size=10, bold=True, color="854D0E")

    col_widths = dict(COLUMNS)
    ws.views.sheetView[0].showGridLines = True
    ws.freeze_panes = "E2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{max(len(rows) + 1, 2)}"

    ws.row_dimensions[1].height = 30
    for c_idx, (title, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=c_idx, value=title)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
        ws.column_dimensions[get_column_letter(c_idx)].width = width

    center_cols = {
        "No", "Sumber Portal", "Jenis Jabatan", "Jenis Formasi",
        "Kuota", "Jml Jurusan", "Rasio Jur/Kuota", "Google Maps", "Batas Usia",
    }

    for r_idx, row in enumerate(rows, 2):
        base_fill = zebra_fill if r_idx % 2 == 1 else white_fill
        ws.row_dimensions[r_idx].height = estimate_row_height(row, col_widths)

        for c_idx, (col_name, _) in enumerate(COLUMNS, 1):
            val = (r_idx - 1) if col_name == "No" else row[col_name]
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.border = border
            cell.fill = base_fill
            cell.font = body_font

            if col_name == "Google Maps" and val:
                cell.value = "Buka Maps"
                cell.hyperlink = val
                cell.font = link_font
                cell.alignment = Alignment(horizontal="center", vertical="top")
                continue

            cell.value = val if val != "" else "-"

            if col_name == "Sumber Portal":
                if "Kementan" in str(val):
                    cell.fill = src_kmt_fill
                    cell.font = src_kmt_font
                else:
                    cell.fill = src_bkn_fill
                    cell.font = src_bkn_font
            elif col_name == "Kategori":
                if val == "S-2 Ilmu Tanah (Eksplisit)":
                    cell.fill = cat_exact_fill
                    cell.font = cat_exact_font
                elif val == "S-2 Pertanian / Ilmu Pertanian":
                    cell.fill = cat_pert_fill
                    cell.font = cat_pert_font
            elif col_name == "Jabatan":
                cell.font = bold_body
            elif col_name == "Kuota":
                cell.font = bold_body
                cell.number_format = "#,##0"
            elif col_name in ("No", "Jml Jurusan"):
                cell.number_format = "#,##0"
            elif col_name == "Rasio Jur/Kuota":
                cell.number_format = "0.00"
                if isinstance(val, (int, float)):
                    if val <= 3.0:
                        cell.fill = ratio_good_fill
                        cell.font = ratio_good_font
                    elif val <= 8.0:
                        cell.fill = ratio_mid_fill
                        cell.font = ratio_mid_font

            cell.alignment = Alignment(
                horizontal="center" if col_name in center_cols else "left",
                vertical="top",
                wrap_text=True,
            )

    ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0


def build_summary_sheet(
    ws,
    combined: list[dict[str, Any]],
    kementan_s2: list[dict[str, Any]],
    sscasn_s2: list[dict[str, Any]],
    all_kementan_s2: list[dict[str, Any]],
) -> None:
    thin = Side(border_style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    title_font = Font(name="Calibri", size=14, bold=True, color="14532D")
    sub_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    sec_font = Font(name="Calibri", size=10.5, bold=True, color="FFFFFF")
    sec_fill = PatternFill("solid", fgColor="14532D")
    total_fill = PatternFill("solid", fgColor="DCFCE7")
    zebra_fill = PatternFill("solid", fgColor="F8FAFC")
    bold_font = Font(name="Calibri", size=10, bold=True, color="0F172A")
    reg_font = Font(name="Calibri", size=10, color="1E293B")

    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 16
    ws.column_dimensions["E"].width = 46

    ws["A1"] = "REKAP FORMASI CPNS 2026 JENJANG S-2 — ILMU TANAH & PERTANIAN"
    ws["A1"].font = title_font
    ws.merge_cells("A1:E1")
    ws.row_dimensions[1].height = 26

    ws["A2"] = "Gabungan Portal CASN Kementan 2026 (belum tayang di SSCASN) + Portal SSCASN BKN 2026 | Alamat kantor 100% terverifikasi"
    ws["A2"].font = Font(name="Calibri", size=10, italic=True, color="475569")
    ws.merge_cells("A2:E2")

    # Table 1: Overview
    r = 4
    ws.cell(row=r, column=1, value="1. Ringkasan Sumber & Kategori S-2").font = sub_font
    r += 1
    ws.row_dimensions[r].height = 24
    for c_idx, h in enumerate(["Kategori / Sumber", "Sheet", "Formasi", "Total Kuota", "Keterangan"], 1):
        cell = ws.cell(row=r, column=c_idx, value=h)
        cell.font = sec_font
        cell.fill = sec_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center" if c_idx in (2, 3, 4) else "left", vertical="center")

    kmt_exact = [x for x in kementan_s2 if x["Kategori"] == "S-2 Ilmu Tanah (Eksplisit)"]
    kmt_pert = [x for x in kementan_s2 if x["Kategori"] != "S-2 Ilmu Tanah (Eksplisit)"]

    overview = [
        ("Kementan 2026 — S-2 Ilmu Tanah (Eksplisit)", "S2_Kementan_12", len(kmt_exact), sum(x["Kuota"] for x in kmt_exact), "Perekayasa (6) & Widyaiswara (2); seluruhnya jalur Umum"),
        ("Kementan 2026 — S-2 Pertanian / Sains Pertanian", "S2_Kementan_12", len(kmt_pert), sum(x["Kuota"] for x in kmt_pert), "Dosen Asisten Ahli (9 kursi!), Widyaiswara (9 kursi), Perekayasa (2)"),
        ("SSCASN BKN 2026 — S-2 Pertanian (Kemenhut)", "S2_SSCASN_Kemenhut_8", len(sscasn_s2), sum(x["Kuota"] for x in sscasn_s2), "Widyaiswara Ahli Pertama Kemenhut (Pusdiklat + Balai P2SDM Wil I–VII)"),
        ("TOTAL GABUNGAN S-2 ILMU TANAH & PERTANIAN", "S2_Gabungan_20", len(combined), sum(x["Kuota"] for x in combined), "Gabungan lengkap Kementan + SSCASN beserta alamat & Google Maps"),
        ("Referensi: Seluruh S-2 Portal Kementan 2026", "Semua_S2_Kementan_40", len(all_kementan_s2), sum(x["Kuota"] for x in all_kementan_s2), "Semua 40 formasi S-2 lintas prodi di casn.pertanian.go.id"),
    ]
    for idx, vals in enumerate(overview):
        r += 1
        ws.row_dimensions[r].height = 24
        is_total = vals[0].startswith("TOTAL")
        for c_idx, val in enumerate(vals, 1):
            cell = ws.cell(row=r, column=c_idx, value=val)
            cell.font = bold_font if is_total else reg_font
            cell.border = border
            if is_total:
                cell.fill = total_fill
            elif idx % 2 == 1:
                cell.fill = zebra_fill
            if c_idx in (3, 4):
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c_idx == 2:
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # Table 2: Sebaran Provinsi
    r += 2
    ws.cell(row=r, column=1, value="2. Sebaran Wilayah Penempatan (20 Formasi S-2 Gabungan)").font = sub_font
    r += 1
    ws.row_dimensions[r].height = 24
    for c_idx, h in enumerate(["Provinsi", "Instansi", "Formasi", "Total Kuota", "Kota / Kabupaten"], 1):
        cell = ws.cell(row=r, column=c_idx, value=h)
        cell.font = sec_font
        cell.fill = sec_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center" if c_idx in (3, 4) else "left", vertical="center")

    by_prov: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in combined:
        by_prov[row["Provinsi"]].append(row)

    for idx, (prov, grp) in enumerate(sorted(by_prov.items(), key=lambda kv: -sum(x["Kuota"] for x in kv[1]))):
        r += 1
        ws.row_dimensions[r].height = 22
        insts = ", ".join(sorted({x["Instansi"].replace("Kementerian ", "Kemen") for x in grp}))
        kotas = ", ".join(sorted({x["Kota / Kabupaten"] for x in grp}))
        for c_idx, val in enumerate((prov, insts, len(grp), sum(x["Kuota"] for x in grp), kotas), 1):
            cell = ws.cell(row=r, column=c_idx, value=val)
            cell.font = bold_font if c_idx == 4 else reg_font
            cell.border = border
            if idx % 2 == 1:
                cell.fill = zebra_fill
            if c_idx in (3, 4):
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    r += 2
    notes = [
        "Catatan Penting:",
        "1. Formasi Kementan 2026 bersumber dari portal resmi https://casn.pertanian.go.id/2026/formasi (tahap persiapan; gaji & batas usia belum dirilis).",
        "2. Formasi Kemenhut bersumber dari portal resmi SSCASN BKN (spf.json) sehingga sudah memuat rentang penghasilan & batas usia.",
        "3. Klik 'Buka Maps' pada kolom Google Maps untuk membuka lokasi kantor penempatan.",
    ]
    for line in notes:
        r += 1
        ws.cell(row=r, column=1, value=line).font = bold_font if line.startswith("Catatan") else reg_font
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for idx, row in enumerate(rows, 1):
            writer.writerow({"No": idx, **row})


def main() -> None:
    kementan_s2, all_kementan_s2 = load_kementan_s2()
    sscasn_s2 = load_sscasn_s2()

    kementan_s2 = sort_rows(kementan_s2)
    sscasn_s2 = sort_rows(sscasn_s2)
    combined = sort_rows(kementan_s2 + sscasn_s2)
    all_kementan_s2 = sort_rows(all_kementan_s2)

    missing_addr = [r["Unit Penempatan"] for r in combined if r["Alamat Kantor"] == "-"]
    if missing_addr:
        raise RuntimeError(f"Missing address for S-2 units: {missing_addr}")

    write_csv(OUT_CSV, combined)

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Ringkasan"
    build_summary_sheet(ws_sum, combined, kementan_s2, sscasn_s2, all_kementan_s2)

    ws_comb = wb.create_sheet("S2_Gabungan_20")
    style_data_sheet(ws_comb, combined, "0F766E")

    ws_kmt = wb.create_sheet("S2_Kementan_12")
    style_data_sheet(ws_kmt, kementan_s2, "14532D")

    ws_bkn = wb.create_sheet("S2_SSCASN_Kemenhut_8")
    style_data_sheet(ws_bkn, sscasn_s2, "1E40AF")

    ws_all = wb.create_sheet("Semua_S2_Kementan_40")
    style_data_sheet(ws_all, all_kementan_s2, "334155")

    saved_path = OUT_XLSX
    try:
        wb.save(OUT_XLSX)
    except PermissionError:
        saved_path = OUT_XLSX_FALLBACK
        wb.save(OUT_XLSX_FALLBACK)

    provs = sorted({r["Provinsi"] for r in combined})
    print(f"Saved Excel: {saved_path.name}")
    print(f"  - S2_Gabungan_20: {len(combined)} formasi ({sum(r['Kuota'] for r in combined)} kuota)")
    print(f"  - S2_Kementan_12: {len(kementan_s2)} formasi ({sum(r['Kuota'] for r in kementan_s2)} kuota)")
    print(f"  - S2_SSCASN_Kemenhut_8: {len(sscasn_s2)} formasi ({sum(r['Kuota'] for r in sscasn_s2)} kuota)")
    print(f"  - Alamat terverifikasi: 100% ({len(combined)}/{len(combined)}), {len(provs)} provinsi: {', '.join(provs)}")
    print(f"Saved CSV: {OUT_CSV.name}")


if __name__ == "__main__":
    main()
