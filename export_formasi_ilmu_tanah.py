"""
Export CPNS 2026 formations from SSCASN spf.json for S-1 Ilmu Tanah & related majors
to styled Excel (.xlsx) and UTF-8 BOM CSV (.csv).
"""

from __future__ import annotations

import csv
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from office_addresses import classify_jabatan, resolve_office_info

BASE_DIR = Path(__file__).resolve().parent
INPUT_JSON = BASE_DIR / "spf.json"
OUT_XLSX = BASE_DIR / "formasi_cpns_s1_ilmu_tanah_sdl_pertanian_2026.xlsx"
OUT_CSV_EXACT = BASE_DIR / "formasi_cpns_s1_ilmu_tanah_2026.csv"
OUT_CSV_COMBINED = BASE_DIR / "formasi_cpns_s1_ilmu_tanah_sdl_pertanian_2026.csv"

EXACT_MAJORS = {"S-1 ILMU TANAH"}
RELATED_SDL_MAJORS = {
    "S-1 SAINS TANAH",
    "S-1 MANAJEMEN SUMBER DAYA LAHAN",
    "S-1 PENGELOLAAN SUMBER DAYA LAHAN",
    "S-1 MANAJEMEN ATAU PENGELOLAAN SUMBER DAYA LAHAN",
}
PERTANIAN_MAJORS = {
    "S-1 PERTANIAN",
    "S-1 ILMU PERTANIAN",
    "S-1 SAINS PERTANIAN",
}
ALL_MAJOR_S1 = {"S-1 SEMUA JURUSAN"}


def split_pendidikan(raw: str | None) -> list[str]:
    """Mirror SSCASN DaftarFormasi.js education splitter (| or / outside parentheses)."""
    if not raw:
        return []
    parts: list[str] = []
    depth = 0
    cur: list[str] = []
    for ch in raw:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch in ("|", "/") and depth == 0:
            token = " ".join("".join(cur).strip().upper().split())
            if token:
                parts.append(token)
            cur = []
        else:
            cur.append(ch)
    token = " ".join("".join(cur).strip().upper().split())
    if token:
        parts.append(token)
    return parts


def clean_html_text(text: str | None) -> str:
    if not text:
        return ""
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    return re.sub(r"\r\n?", "\n", text).strip()


def format_persyaratan(row: dict[str, Any]) -> str:
    items = list(row.get("persyaratan") or [])
    if str(row.get("is_butuh_str")) == "1":
        items.append(
            {
                "nama": "Surat Tanda Register (STR) Tenaga Kesehatan",
                "mandatory": 1,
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

    lines: list[str] = []
    for idx, item in enumerate(items, 1):
        nama = clean_html_text(item.get("nama"))
        if not nama:
            continue
        if item.get("jenis_formasi_nama"):
            tag = f"Wajib - {item['jenis_formasi_nama']}"
        elif item.get("mandatory") == 1:
            tag = "Wajib"
        else:
            tag = "Tambahan/Opsional"
        lines.append(f"{idx}. [{tag}] {nama}")
    return "\n".join(lines)


def split_lokasi(lokasi: str | None, instansi: str | None = None) -> tuple[str, str]:
    if not lokasi:
        return "", ""
    parts = [p.strip() for p in lokasi.split("|") if p.strip()]
    if not parts:
        return "", ""
    # Handle cases where lokasi_formasi doesn't start with instansi name (e.g. Kemensos PPPK)
    if instansi and parts[0].lower() != instansi.strip().lower():
        if len(parts) >= 2:
            return parts[0], " | ".join(parts[1:])
        return parts[0], parts[0]
    if len(parts) >= 3:
        return parts[1], " | ".join(parts[2:])
    if len(parts) == 2:
        return parts[1], parts[1]
    return parts[0], parts[0]


def to_int_or_none(val: Any) -> int | None:
    if val is None or val == "":
        return None
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return None


COLUMNS = [
    "No",
    "Kategori_Filter",
    "Jurusan_Cocok",
    "Nama_Event",
    "Jenis_Pengadaan",
    "Instansi",
    "Kode_Jabatan",
    "Kelompok_Jabatan",
    "Nama_Jabatan",
    "Jenis_Formasi",
    "Jumlah_Kebutuhan",
    "Unit_Induk_Ditjen",
    "Unit_Penempatan",
    "Kantor_Induk",
    "Alamat_Kantor",
    "Kota_Kabupaten",
    "Provinsi",
    "Lokasi_Formasi_Lengkap",
    "Usia_Min",
    "Usia_Max",
    "Penghasilan_Min",
    "Penghasilan_Max",
    "Group_Pendidikan",
    "Kualifikasi_Pendidikan_Lengkap",
    "Deskripsi_Pekerjaan",
    "Persyaratan_Administrasi",
    "ID_Formasi",
]


def build_record(row: dict[str, Any], kategori: str, matched_majors: list[str]) -> dict[str, Any]:
    instansi = row.get("instansi") or ""
    lokasi = row.get("lokasi_formasi") or ""
    unit_induk, unit_penempatan = split_lokasi(lokasi, instansi)
    office = resolve_office_info(instansi, lokasi)
    return {
        "No": 0,
        "Kategori_Filter": kategori,
        "Jurusan_Cocok": " | ".join(matched_majors),
        "Nama_Event": row.get("nama_event") or "",
        "Jenis_Pengadaan": row.get("jenis_pengadaan") or "",
        "Instansi": instansi,
        "Kode_Jabatan": row.get("jabatan_kode") or "",
        "Kelompok_Jabatan": classify_jabatan(row.get("jabatan_kode")),
        "Nama_Jabatan": row.get("nama_jabatan") or "",
        "Jenis_Formasi": row.get("jenis_formasi") or "",
        "Jumlah_Kebutuhan": to_int_or_none(row.get("jumlah")) or 0,
        "Unit_Induk_Ditjen": unit_induk,
        "Unit_Penempatan": unit_penempatan,
        "Kantor_Induk": office["kantor"],
        "Alamat_Kantor": office["alamat"],
        "Kota_Kabupaten": office["kota"],
        "Provinsi": office["prov"],
        "Lokasi_Formasi_Lengkap": lokasi,
        "Usia_Min": to_int_or_none(row.get("usia_min")),
        "Usia_Max": to_int_or_none(row.get("usia_max")),
        "Penghasilan_Min": to_int_or_none(row.get("penghasilan_min")),
        "Penghasilan_Max": to_int_or_none(row.get("penghasilan_max")),
        "Group_Pendidikan": row.get("group_pendidikan") or "",
        "Kualifikasi_Pendidikan_Lengkap": row.get("nama_pendidikan") or "",
        "Deskripsi_Pekerjaan": clean_html_text(row.get("jobdesc")),
        "Persyaratan_Administrasi": format_persyaratan(row),
        "ID_Formasi": row.get("id") or "",
    }


def sort_and_number(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    records.sort(
        key=lambda r: (
            r["Kategori_Filter"],
            r["Instansi"],
            r["Nama_Jabatan"],
            r["Jenis_Formasi"],
            r["Lokasi_Formasi_Lengkap"],
        )
    )
    numbered: list[dict[str, Any]] = []
    for idx, rec in enumerate(records, 1):
        copy = dict(rec)
        copy["No"] = idx
        numbered.append(copy)
    return numbered


def write_csv(path: Path, records: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(records)


def style_data_sheet(ws, records: list[dict[str, Any]]) -> None:
    header_fill = PatternFill(start_color="1270A0", end_color="1270A0", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10, color="1E293B")
    zebra_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    thin_side = Side(style="thin", color="E2E8F0")
    border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    ws.append(COLUMNS)
    for col_idx in range(1, len(COLUMNS) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
    ws.row_dimensions[1].height = 28

    num_cols_currency = {"Penghasilan_Min", "Penghasilan_Max"}
    num_cols_center = {"No", "Jumlah_Kebutuhan", "Usia_Min", "Usia_Max", "Kode_Jabatan", "Jenis_Pengadaan"}

    for row_idx, rec in enumerate(records, 2):
        row_vals = [rec[c] for c in COLUMNS]
        ws.append(row_vals)
        is_zebra = row_idx % 2 == 1
        for col_idx, col_name in enumerate(COLUMNS, 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.font = body_font
            cell.border = border
            if is_zebra:
                cell.fill = zebra_fill
            if col_name in num_cols_currency:
                cell.number_format = '#,##0'
                cell.alignment = Alignment(horizontal="right", vertical="top")
            elif col_name in num_cols_center:
                cell.alignment = Alignment(horizontal="center", vertical="top")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)

    widths = {
        "No": 6,
        "Kategori_Filter": 26,
        "Jurusan_Cocok": 34,
        "Nama_Event": 26,
        "Jenis_Pengadaan": 16,
        "Instansi": 26,
        "Kode_Jabatan": 14,
        "Kelompok_Jabatan": 20,
        "Nama_Jabatan": 34,
        "Jenis_Formasi": 22,
        "Jumlah_Kebutuhan": 16,
        "Unit_Induk_Ditjen": 34,
        "Unit_Penempatan": 42,
        "Kantor_Induk": 34,
        "Alamat_Kantor": 48,
        "Kota_Kabupaten": 22,
        "Provinsi": 22,
        "Lokasi_Formasi_Lengkap": 50,
        "Usia_Min": 10,
        "Usia_Max": 10,
        "Penghasilan_Min": 16,
        "Penghasilan_Max": 16,
        "Group_Pendidikan": 22,
        "Kualifikasi_Pendidikan_Lengkap": 50,
        "Deskripsi_Pekerjaan": 45,
        "Persyaratan_Administrasi": 55,
        "ID_Formasi": 38,
    }
    for col_idx, col_name in enumerate(COLUMNS, 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = widths.get(col_name, 20)

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{max(1, len(records) + 1)}"


def build_summary_sheet(
    ws,
    exact_rows: list[dict[str, Any]],
    related_rows: list[dict[str, Any]],
    pertanian_rows: list[dict[str, Any]],
    pppk_rows: list[dict[str, Any]],
    total_all_dataset: int,
) -> None:
    title_font = Font(name="Calibri", size=14, bold=True, color="1270A0")
    sub_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    hdr_fill = PatternFill(start_color="1270A0", end_color="1270A0", fill_type="solid")
    hdr_font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10, color="1E293B")
    bold_font = Font(name="Calibri", size=10, bold=True, color="0F172A")
    total_fill = PatternFill(start_color="E0F2FE", end_color="E0F2FE", fill_type="solid")
    thin_side = Side(style="thin", color="CBD5E1")
    border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    ws["A1"] = "RINGKASAN FORMASI CASN 2026 - S-1 ILMU TANAH, SUMBER DAYA LAHAN & PERTANIAN"
    ws["A1"].font = title_font
    ws["A2"] = f"Sumber: Portal Resmi SSCASN BKN (spf.json) | Total seluruh data portal: {total_all_dataset:,} formasi"
    ws["A2"].font = Font(name="Calibri", size=10, italic=True, color="475569")

    # Table 1: Ringkasan per Kategori
    ws["A4"] = "1. Ringkasan per Kategori"
    ws["A4"].font = sub_font
    headers1 = ["Kategori", "Jenis Pengadaan", "Jumlah Formasi (Baris)", "Total Kuota (Orang)", "Sheet Terkait"]
    for idx, h in enumerate(headers1, 1):
        c = ws.cell(row=5, column=idx, value=h)
        c.fill = hdr_fill
        c.font = hdr_font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border

    all_cpns = exact_rows + related_rows + pertanian_rows
    rows_t1 = [
        (
            "S-1 Ilmu Tanah (Eksplisit)",
            "CPNS",
            len(exact_rows),
            sum(r["Jumlah_Kebutuhan"] for r in exact_rows),
            "S1_Ilmu_Tanah",
        ),
        (
            "Jurusan Terkait - Sumber Daya Lahan (tanpa S-1 Ilmu Tanah eksplisit)",
            "CPNS",
            len(related_rows),
            sum(r["Jumlah_Kebutuhan"] for r in related_rows),
            "Terkait_Sumber_Daya_Lahan",
        ),
        (
            "Tambahan - S-1 Pertanian / Ilmu Pertanian (di luar kategori di atas)",
            "CPNS",
            len(pertanian_rows),
            sum(r["Jumlah_Kebutuhan"] for r in pertanian_rows),
            "Tambahan_Pertanian",
        ),
        (
            "Total CPNS Gabungan",
            "CPNS",
            len(all_cpns),
            sum(r["Jumlah_Kebutuhan"] for r in all_cpns),
            "Semua_CPNS_Gabungan",
        ),
        (
            "Bonus: S-1 Semua Jurusan",
            "PPPK Teknis",
            len(pppk_rows),
            sum(r["Jumlah_Kebutuhan"] for r in pppk_rows),
            "PPPK_S1_Semua_Jurusan",
        ),
    ]
    for offset, row_vals in enumerate(rows_t1, 6):
        is_total = row_vals[0].startswith("Total")
        for col_idx, val in enumerate(row_vals, 1):
            c = ws.cell(row=offset, column=col_idx, value=val)
            c.font = bold_font if is_total else body_font
            c.border = border
            if is_total:
                c.fill = total_fill
            if col_idx in (3, 4):
                c.number_format = "#,##0"
                c.alignment = Alignment(horizontal="right")
            elif col_idx == 2:
                c.alignment = Alignment(horizontal="center")

    # Table 2: Rincian CPNS per Kategori, Instansi, Jabatan, Jenis Formasi
    start_row = 13
    ws.cell(row=start_row, column=1, value="2. Rincian Formasi CPNS per Jabatan & Jenis Formasi").font = sub_font
    headers2 = ["Kategori", "Instansi", "Nama Jabatan", "Jenis Formasi", "Jumlah Baris", "Total Kuota"]
    for idx, h in enumerate(headers2, 1):
        c = ws.cell(row=start_row + 1, column=idx, value=h)
        c.fill = hdr_fill
        c.font = hdr_font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border

    agg_count: Counter[tuple[str, str, str, str]] = Counter()
    agg_kuota: defaultdict[tuple[str, str, str, str], int] = defaultdict(int)
    for r in all_cpns:
        key = (r["Kategori_Filter"], r["Instansi"], r["Nama_Jabatan"], r["Jenis_Formasi"])
        agg_count[key] += 1
        agg_kuota[key] += r["Jumlah_Kebutuhan"]

    cur_row = start_row + 2
    for key in sorted(agg_count.keys()):
        kat, inst, jab, jf = key
        vals = [kat, inst, jab, jf, agg_count[key], agg_kuota[key]]
        for col_idx, val in enumerate(vals, 1):
            c = ws.cell(row=cur_row, column=col_idx, value=val)
            c.font = body_font
            c.border = border
            if col_idx in (5, 6):
                c.number_format = "#,##0"
                c.alignment = Alignment(horizontal="right")
        cur_row += 1

    # Total row for Table 2
    total_vals = [
        "TOTAL CPNS",
        "",
        "",
        "",
        sum(agg_count.values()),
        sum(agg_kuota.values()),
    ]
    for col_idx, val in enumerate(total_vals, 1):
        c = ws.cell(row=cur_row, column=col_idx, value=val)
        c.font = bold_font
        c.fill = total_fill
        c.border = border
        if col_idx in (5, 6):
            c.number_format = "#,##0"
            c.alignment = Alignment(horizontal="right")

    col_widths = [56, 26, 38, 24, 20, 18]
    for idx, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A6"


def main() -> None:
    with INPUT_JSON.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    all_data: list[dict[str, Any]] = payload.get("data") or []

    exact_records: list[dict[str, Any]] = []
    related_records: list[dict[str, Any]] = []
    pertanian_records: list[dict[str, Any]] = []
    pppk_all_major_records: list[dict[str, Any]] = []

    for row in all_data:
        pend_tokens = split_pendidikan(row.get("nama_pendidikan"))
        pend_set = set(pend_tokens)
        is_cpns = (row.get("jenis_pengadaan") or "").upper() == "CPNS"

        matched_exact = sorted(pend_set & EXACT_MAJORS)
        matched_related = sorted(pend_set & RELATED_SDL_MAJORS)
        matched_pertanian = sorted(pend_set & PERTANIAN_MAJORS)
        matched_all = sorted(pend_set & ALL_MAJOR_S1)

        if is_cpns and matched_exact:
            matched_list = matched_exact + matched_related + matched_pertanian
            exact_records.append(build_record(row, "1. S-1 Ilmu Tanah", matched_list))
        elif is_cpns and matched_related:
            matched_list = matched_related + matched_pertanian
            related_records.append(build_record(row, "2. Terkait (Sumber Daya Lahan)", matched_list))
        elif is_cpns and matched_pertanian:
            pertanian_records.append(build_record(row, "3. Pertanian / Ilmu Pertanian", matched_pertanian))
        elif matched_all:
            pppk_all_major_records.append(build_record(row, "S-1 Semua Jurusan (PPPK)", matched_all))

    exact_records = sort_and_number(exact_records)
    related_records = sort_and_number(related_records)
    pertanian_records = sort_and_number(pertanian_records)
    combined_cpns = sort_and_number(exact_records + related_records + pertanian_records)
    pppk_all_major_records = sort_and_number(pppk_all_major_records)

    # Write CSV files
    write_csv(OUT_CSV_EXACT, exact_records)
    write_csv(OUT_CSV_COMBINED, combined_cpns)

    # Write Excel workbook
    wb = Workbook()
    ws_summary = wb.active
    ws_summary.title = "Ringkasan"
    build_summary_sheet(
        ws_summary,
        exact_records,
        related_records,
        pertanian_records,
        pppk_all_major_records,
        len(all_data),
    )

    ws_exact = wb.create_sheet("S1_Ilmu_Tanah")
    style_data_sheet(ws_exact, exact_records)

    ws_related = wb.create_sheet("Terkait_Sumber_Daya_Lahan")
    style_data_sheet(ws_related, related_records)

    ws_pertanian = wb.create_sheet("Tambahan_Pertanian")
    style_data_sheet(ws_pertanian, pertanian_records)

    ws_combined = wb.create_sheet("Semua_CPNS_Gabungan")
    style_data_sheet(ws_combined, combined_cpns)

    ws_pppk = wb.create_sheet("PPPK_S1_Semua_Jurusan")
    style_data_sheet(ws_pppk, pppk_all_major_records)

    wb.save(OUT_XLSX)

    print(f"Total dataset spf.json        : {len(all_data):,}")
    print(f"CPNS S-1 Ilmu Tanah           : {len(exact_records):,} formasi ({sum(r['Jumlah_Kebutuhan'] for r in exact_records):,} kuota)")
    print(f"CPNS Terkait (SD Lahan)       : {len(related_records):,} formasi ({sum(r['Jumlah_Kebutuhan'] for r in related_records):,} kuota)")
    print(f"CPNS Tambahan Pertanian       : {len(pertanian_records):,} formasi ({sum(r['Jumlah_Kebutuhan'] for r in pertanian_records):,} kuota)")
    print(f"CPNS Gabungan Total           : {len(combined_cpns):,} formasi ({sum(r['Jumlah_Kebutuhan'] for r in combined_cpns):,} kuota)")
    print(f"PPPK S-1 Semua Jurusan        : {len(pppk_all_major_records):,} formasi ({sum(r['Jumlah_Kebutuhan'] for r in pppk_all_major_records):,} kuota)")
    print(f"Saved Excel                   : {OUT_XLSX}")
    print(f"Saved CSV (Exact)             : {OUT_CSV_EXACT}")
    print(f"Saved CSV (Combined)          : {OUT_CSV_COMBINED}")


if __name__ == "__main__":
    main()
