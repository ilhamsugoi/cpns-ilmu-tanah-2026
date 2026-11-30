"""
Export CPNS 2026 formations from Kementerian Pertanian portal dump (kementan_2026_s1.json)
for S-1 Ilmu Tanah & related S-1 Pertanian / Ilmu Pertanian majors
to neatly styled Excel (.xlsx) and UTF-8 BOM CSV (.csv) with verified office addresses.
"""

from __future__ import annotations

import csv
import json
import math
import re
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from export_formasi_ilmu_tanah import (
    EXACT_MAJORS,
    PERTANIAN_MAJORS,
    RELATED_SDL_MAJORS,
    split_pendidikan,
)
from kementan_addresses import resolve_kementan_office

BASE_DIR = Path(__file__).resolve().parent
INPUT_JSON = BASE_DIR / "kementan_2026_s1.json"

OUT_XLSX = BASE_DIR / "formasi_cpns_kementan_2026_ilmu_tanah.xlsx"
OUT_XLSX_FALLBACK = BASE_DIR / "formasi_cpns_kementan_2026_ilmu_tanah_rapi.xlsx"
OUT_CSV_EXACT = BASE_DIR / "formasi_cpns_kementan_2026_s1_ilmu_tanah.csv"
OUT_CSV_COMBINED = BASE_DIR / "formasi_cpns_kementan_2026_gabungan.csv"

LOWER_WORDS = {"dan", "di", "ke", "dari", "untuk", "pada", "yang", "atau", "serta", "dalam", "dengan"}
UPPER_WORDS = {
    "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
    "APBN", "ASN", "BPPSDMP", "BRMP", "BPLIP", "BPMPT", "BBSDLP", "BSIP",
    "DKI", "DIY", "NTB", "NTT", "PSP", "PPVTPP", "LIP", "TP", "S-1", "D-IV", "CPNS", "PPPK", "UPT", "SDM",
}


def smart_title_id(text: str) -> str:
    """Convert ALL-CAPS Indonesian government unit/job names into clean Title Case."""
    s = " ".join((text or "").strip().split())
    if not s:
        return ""
    # Only re-case if mostly uppercase (or normalize hyphenated uppercase tail like "Guru Ahli Pertama - GURU ...")
    words = s.split(" ")
    out: list[str] = []
    for idx, w in enumerate(words):
        if "/" in w:
            sub = "/".join(smart_title_id(part) for part in w.split("/"))
            out.append(sub)
            continue
        clean = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if clean.upper() in UPPER_WORDS:
            out.append(w.upper())
        elif idx > 0 and clean.lower() in LOWER_WORDS:
            out.append(w.lower())
        elif w.isupper() and len(clean) > 1:
            if "-" in w:
                parts = w.split("-")
                out.append("-".join(p.upper() if p.upper() in UPPER_WORDS else p.capitalize() for p in parts))
            else:
                out.append(w.capitalize())
        else:
            out.append(w)
    return " ".join(out)


def classify_kementan_jabatan(jabatan: str) -> str:
    low = (jabatan or "").lower()
    jf_markers = ("ahli pertama", "ahli muda", "ahli madya", "asisten ahli", "lektor", "terampil", "mahir", "penyelia", "pemula")
    if any(m in low for m in jf_markers):
        return "Fungsional (JF)"
    return "Pelaksana (JP)"


COLUMNS = [
    ("No", 5),
    ("Kategori", 25),
    ("Jabatan", 36),
    ("Jenis Jabatan", 16),
    ("Jenis Formasi", 22),
    ("Kuota", 8),
    ("Jml Jurusan", 11),
    ("Rasio Jur/Kuota", 13),
    ("Unit Penempatan", 38),
    ("Kota / Kabupaten", 20),
    ("Provinsi", 20),
    ("Alamat Kantor", 46),
    ("Google Maps", 14),
    ("Unit Induk", 34),
    ("Kualifikasi Cocok", 22),
    ("Semua Kualifikasi Pendidikan", 48),
    ("Deskripsi Tugas", 50),
    ("ID Kementan", 12),
]

CSV_FIELDS = [col[0] for col in COLUMNS]


def make_maps_url(office: dict[str, str], unit: str) -> str:
    alamat = office.get("alamat", "")
    kantor = office.get("kantor", "") or unit
    if not alamat:
        return ""
    query = f"{kantor}, {alamat}" if kantor else alamat
    return f"https://www.google.com/maps/search/?api=1&query={quote_plus(query)}"


def build_row(item: dict[str, Any], category: str, matched: list[str]) -> dict[str, Any]:
    quals = split_pendidikan(item.get("kualifikasi"))
    kuota = int(item.get("kuota") or 0)
    njur = len(quals)
    ratio = round(njur / kuota, 2) if kuota > 0 else float(njur)

    jabatan_raw = str(item.get("jabatan") or "").strip()
    jabatan = smart_title_id(jabatan_raw) if jabatan_raw.isupper() or " - " in jabatan_raw else jabatan_raw
    jf_label = classify_kementan_jabatan(jabatan_raw)

    induk_list = item.get("induk") or []
    induk_raw = " | ".join(str(x).strip() for x in induk_list if str(x).strip()) if isinstance(induk_list, list) else str(induk_list)
    unit_raw = str(item.get("unit") or "").strip()

    office = resolve_kementan_office(unit_raw, induk_raw)
    unit_clean = smart_title_id(unit_raw)
    induk_clean = smart_title_id(induk_raw)

    jenis_label = str(item.get("jenisLabel") or item.get("jenis") or "").strip()
    if jenis_label == "Lulusan Terbaik (Cumlaude)":
        jenis_label = "Cumlaude (Lulusan Terbaik)"

    return {
        "Kategori": category,
        "Jabatan": jabatan,
        "Jenis Jabatan": jf_label,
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
        "Kualifikasi Cocok": ", ".join(matched) if matched else "-",
        "Semua Kualifikasi Pendidikan": " / ".join(quals),
        "Deskripsi Tugas": str(item.get("deskripsi") or "").strip(),
        "ID Kementan": item.get("id"),
    }


def sort_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cat_rank = {
        "S-1 Ilmu Tanah (Eksplisit)": 0,
        "Terkait Sumber Daya Lahan": 1,
        "S-1 Pertanian / Ilmu Pertanian": 2,
        "Non-Ilmu Tanah (S-1 Lainnya)": 3,
    }
    return sorted(
        rows,
        key=lambda r: (
            cat_rank.get(r["Kategori"], 9),
            0 if r["Jenis Formasi"].lower() == "umum" else 1,
            r["Rasio Jur/Kuota"],
            -r["Kuota"],
            r["Jabatan"].lower(),
            r["Unit Penempatan"].lower(),
        ),
    )


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for idx, row in enumerate(rows, 1):
            writer.writerow({"No": idx, **row})


def estimate_row_height(row: dict[str, Any], col_widths: dict[str, int]) -> float:
    """Compute a crisp, scannable row height based on primary columns (excluding verbose right-tail columns)."""
    primary_cols = [
        "Kategori", "Jabatan", "Unit Penempatan", "Alamat Kantor",
        "Unit Induk", "Kualifikasi Cocok",
    ]
    max_lines = 1
    for col in primary_cols:
        text = str(row.get(col) or "")
        if not text:
            continue
        width = max(col_widths.get(col, 20) - 3, 10)
        lines = 0
        for para in text.split("\n"):
            lines += max(1, math.ceil(len(para) / width))
        if lines > max_lines:
            max_lines = lines
    # 14pt per line + 8pt padding, cleanly bounded 28..64pt so ~10-14 rows fit comfortably on screen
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

    # Subtle status badge fills
    cat_exact_fill = PatternFill("solid", fgColor="DCFCE7")
    cat_exact_font = Font(name="Calibri", size=10, bold=True, color="166534")
    cat_pert_fill = PatternFill("solid", fgColor="DBEAFE")
    cat_pert_font = Font(name="Calibri", size=10, bold=True, color="1E40AF")

    jp_fill = PatternFill("solid", fgColor="FEF3C7")
    jp_font = Font(name="Calibri", size=10, bold=True, color="92400E")

    ratio_good_fill = PatternFill("solid", fgColor="DCFCE7")
    ratio_good_font = Font(name="Calibri", size=10, bold=True, color="166534")
    ratio_mid_fill = PatternFill("solid", fgColor="FEF9C3")
    ratio_mid_font = Font(name="Calibri", size=10, bold=True, color="854D0E")

    col_widths = dict(COLUMNS)
    ws.views.sheetView[0].showGridLines = True
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{max(len(rows) + 1, 2)}"

    ws.row_dimensions[1].height = 30
    for c_idx, (title, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=c_idx, value=title)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
        ws.column_dimensions[get_column_letter(c_idx)].width = width

    center_cols = {"No", "Jenis Jabatan", "Jenis Formasi", "Kuota", "Jml Jurusan", "Rasio Jur/Kuota", "Google Maps", "ID Kementan"}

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

            if col_name == "Kategori":
                if val == "S-1 Ilmu Tanah (Eksplisit)":
                    cell.fill = cat_exact_fill
                    cell.font = cat_exact_font
                elif val == "S-1 Pertanian / Ilmu Pertanian":
                    cell.fill = cat_pert_fill
                    cell.font = cat_pert_font
            elif col_name == "Jabatan":
                cell.font = bold_body
            elif col_name == "Jenis Jabatan" and val == "Pelaksana (JP)":
                cell.fill = jp_fill
                cell.font = jp_font
            elif col_name == "Kuota":
                cell.font = bold_body
                cell.number_format = "#,##0"
            elif col_name in ("No", "Jml Jurusan", "ID Kementan"):
                cell.number_format = "#,##0"
            elif col_name == "Rasio Jur/Kuota":
                cell.number_format = "0.00"
                if isinstance(val, (int, float)):
                    if val <= 2.0:
                        cell.fill = ratio_good_fill
                        cell.font = ratio_good_font
                    elif val <= 5.0:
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
    raw: dict[str, Any],
    exact_rows: list[dict[str, Any]],
    pertanian_rows: list[dict[str, Any]],
    combined_rows: list[dict[str, Any]],
    all_rows: list[dict[str, Any]],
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

    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 18
    ws.column_dimensions["E"].width = 42

    ws["A1"] = "REKAP FORMASI CPNS KEMENTERIAN PERTANIAN 2026 — S-1 ILMU TANAH & TERKAIT"
    ws["A1"].font = title_font
    ws.merge_cells("A1:E1")
    ws.row_dimensions[1].height = 26

    ringkasan = raw.get("ringkasan") or {}
    ws["A2"] = "Sumber: https://casn.pertanian.go.id/2026/formasi (Tahap Persiapan — belum tayang di SSCASN BKN) | Alamat kantor terverifikasi pertanian.go.id"
    ws["A2"].font = Font(name="Calibri", size=10, italic=True, color="475569")
    ws.merge_cells("A2:E2")

    # Table 1: Overview
    r = 4
    ws.cell(row=r, column=1, value="1. Ringkasan Kategori").font = sub_font
    r += 1
    ws.row_dimensions[r].height = 24
    for c_idx, h in enumerate(["Kategori", "Sheet", "Jumlah Formasi", "Total Kuota", "Keterangan"], 1):
        cell = ws.cell(row=r, column=c_idx, value=h)
        cell.font = sec_font
        cell.fill = sec_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center" if c_idx in (2, 3, 4) else "left", vertical="center")

    overview = [
        ("S-1 Ilmu Tanah (Eksplisit)", "S1_Ilmu_Tanah", len(exact_rows), sum(x["Kuota"] for x in exact_rows), "Eksplisit S-1 ILMU TANAH (linier langsung; termasuk seluruh formasi Sains Tanah & MSDL)"),
        ("S-1 Pertanian / Ilmu Pertanian", "Pertanian_Terkait", len(pertanian_rows), sum(x["Kuota"] for x in pertanian_rows), "Tanpa Ilmu Tanah eksplisit; cek ketentuan linieritas di pengumuman Kementan"),
        ("TOTAL GABUNGAN (Ilmu Tanah + Pertanian)", "Gabungan_64_Formasi", len(combined_rows), sum(x["Kuota"] for x in combined_rows), "Gabungan rapi lengkap dengan alamat kantor & link Google Maps"),
        ("Total S-1 / D-IV+S-1 Kementan 2026", "Semua_S1_Kementan", len(all_rows), sum(x["Kuota"] for x in all_rows), "Referensi seluruh formasi S-1/D-IV+S-1 di portal Kementan 2026"),
        ("Total Portal Kementan 2026 (SMA–S2)", "-", ringkasan.get("jumlah", 0), ringkasan.get("kuota", 0), "Angka resmi portal casn.pertanian.go.id/2026/formasi"),
    ]
    for idx, row_vals in enumerate(overview):
        r += 1
        ws.row_dimensions[r].height = 24
        is_total = row_vals[0].startswith("TOTAL")
        for c_idx, val in enumerate(row_vals, 1):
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

    # Table 2: Sebaran Provinsi (Gabungan 64 Formasi)
    r += 2
    ws.cell(row=r, column=1, value="2. Sebaran Wilayah Penempatan (Gabungan 64 Formasi)").font = sub_font
    r += 1
    ws.row_dimensions[r].height = 24
    for c_idx, h in enumerate(["Provinsi", "S-1 Ilmu Tanah (Kuota)", "Pertanian Terkait (Kuota)", "Total Kuota", "Unit Penempatan Utama"], 1):
        cell = ws.cell(row=r, column=c_idx, value=h)
        cell.font = sec_font
        cell.fill = sec_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center" if c_idx in (2, 3, 4) else "left", vertical="center")

    by_prov: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in combined_rows:
        by_prov[row["Provinsi"]].append(row)

    for idx, (prov, grp) in enumerate(sorted(by_prov.items(), key=lambda kv: -sum(x["Kuota"] for x in kv[1]))):
        r += 1
        k_exact = sum(x["Kuota"] for x in grp if x["Kategori"] == "S-1 Ilmu Tanah (Eksplisit)")
        k_pert = sum(x["Kuota"] for x in grp if x["Kategori"] != "S-1 Ilmu Tanah (Eksplisit)")
        k_tot = k_exact + k_pert
        units = sorted({x["Kota / Kabupaten"] for x in grp})
        unit_summary = ", ".join(units) + f" ({len(grp)} formasi)"
        ws.row_dimensions[r].height = 22
        for c_idx, val in enumerate((prov, k_exact, k_pert, k_tot, unit_summary), 1):
            cell = ws.cell(row=r, column=c_idx, value=val)
            cell.font = bold_font if c_idx == 4 else reg_font
            cell.border = border
            if idx % 2 == 1:
                cell.fill = zebra_fill
            if c_idx in (2, 3, 4):
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # Table 3: Breakdown Jabatan (S-1 Ilmu Tanah Eksplisit)
    r += 2
    ws.cell(row=r, column=1, value="3. Rincian Jabatan — S-1 Ilmu Tanah (Eksplisit)").font = sub_font
    r += 1
    ws.row_dimensions[r].height = 24
    for c_idx, h in enumerate(["Jabatan", "Jenis Formasi", "Formasi", "Total Kuota", "Rentang Jurusan Pesaing"], 1):
        cell = ws.cell(row=r, column=c_idx, value=h)
        cell.font = sec_font
        cell.fill = sec_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center" if c_idx >= 2 else "left", vertical="center")

    by_jab: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in exact_rows:
        by_jab[(row["Jabatan"], row["Jenis Formasi"])].append(row)

    for idx, ((jab, jns), grp) in enumerate(sorted(by_jab.items(), key=lambda kv: -sum(x["Kuota"] for x in kv[1]))):
        r += 1
        ws.row_dimensions[r].height = 22
        min_j = min(x["Jml Jurusan"] for x in grp)
        max_j = max(x["Jml Jurusan"] for x in grp)
        j_range = f"{min_j} jurusan" if min_j == max_j else f"{min_j}–{max_j} jurusan"
        for c_idx, val in enumerate((jab, jns, len(grp), sum(x["Kuota"] for x in grp), j_range), 1):
            cell = ws.cell(row=r, column=c_idx, value=val)
            cell.font = reg_font
            cell.border = border
            if idx % 2 == 1:
                cell.fill = zebra_fill
            if c_idx in (3, 4):
                cell.number_format = "#,##0"
                cell.alignment = Alignment(horizontal="right", vertical="center")
            elif c_idx in (2, 5):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

    # Notes
    r += 2
    notes = [
        "Catatan Penting:",
        "1. Data diambil dari portal resmi https://casn.pertanian.go.id/2026/formasi (tahap persiapan; belum tayang di SSCASN BKN).",
        "2. Portal Kementan belum mencantumkan rentang gaji, batas usia, dan persyaratan berkas detail pada data formasi.",
        "3. Warna hijau pada kolom Rasio Jur/Kuota menandakan rasio <= 2,00 (persaingan lintas jurusan sangat rendah); kuning = 2,01–5,00.",
        "4. Klik 'Buka Maps' pada kolom Google Maps untuk melihat lokasi kantor penempatan.",
    ]
    for line in notes:
        r += 1
        ws.cell(row=r, column=1, value=line).font = bold_font if line.startswith("Catatan") else reg_font
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)


def main() -> None:
    raw = json.loads(INPUT_JSON.read_text(encoding="utf-8"))
    items: list[dict[str, Any]] = raw["data"]

    exact_rows: list[dict[str, Any]] = []
    sdl_rows: list[dict[str, Any]] = []
    pertanian_rows: list[dict[str, Any]] = []
    all_rows: list[dict[str, Any]] = []

    for item in items:
        quals = split_pendidikan(item.get("kualifikasi"))
        qset = set(quals)

        exact_hits = sorted(qset & EXACT_MAJORS)
        sdl_hits = sorted(qset & RELATED_SDL_MAJORS)
        pertanian_hits = sorted(qset & PERTANIAN_MAJORS)

        if exact_hits:
            row = build_row(item, "S-1 Ilmu Tanah (Eksplisit)", exact_hits + sdl_hits)
            exact_rows.append(row)
            all_rows.append(row)
        elif sdl_hits:
            row = build_row(item, "Terkait Sumber Daya Lahan", sdl_hits)
            sdl_rows.append(row)
            all_rows.append(row)
        elif pertanian_hits:
            row = build_row(item, "S-1 Pertanian / Ilmu Pertanian", pertanian_hits)
            pertanian_rows.append(row)
            all_rows.append(row)
        else:
            row = build_row(item, "Non-Ilmu Tanah (S-1 Lainnya)", [])
            all_rows.append(row)

    exact_rows = sort_rows(exact_rows)
    pertanian_rows = sort_rows(pertanian_rows)
    combined_rows = sort_rows(exact_rows + sdl_rows + pertanian_rows)
    all_rows = sort_rows(all_rows)

    # Verify 100% address coverage on combined 64 formations
    missing_addr = [r["Unit Penempatan"] for r in combined_rows if r["Alamat Kantor"] == "-"]
    if missing_addr:
        raise RuntimeError(f"Missing address for units: {set(missing_addr)}")

    write_csv(OUT_CSV_EXACT, exact_rows)
    write_csv(OUT_CSV_COMBINED, combined_rows)

    wb = Workbook()
    ws_sum = wb.active
    ws_sum.title = "Ringkasan"
    build_summary_sheet(ws_sum, raw, exact_rows, pertanian_rows, combined_rows, all_rows)

    ws_exact = wb.create_sheet("S1_Ilmu_Tanah")
    style_data_sheet(ws_exact, exact_rows, "14532D")

    ws_pert = wb.create_sheet("Pertanian_Terkait")
    style_data_sheet(ws_pert, pertanian_rows, "1E40AF")

    ws_comb = wb.create_sheet("Gabungan_64_Formasi")
    style_data_sheet(ws_comb, combined_rows, "0F766E")

    ws_all = wb.create_sheet("Semua_S1_Kementan")
    style_data_sheet(ws_all, all_rows, "334155")

    saved_path = OUT_XLSX
    try:
        wb.save(OUT_XLSX)
    except PermissionError:
        saved_path = OUT_XLSX_FALLBACK
        wb.save(OUT_XLSX_FALLBACK)

    jf_cnt = sum(1 for r in combined_rows if r["Jenis Jabatan"] == "Fungsional (JF)")
    jp_cnt = sum(1 for r in combined_rows if r["Jenis Jabatan"] == "Pelaksana (JP)")
    provs = sorted({r["Provinsi"] for r in combined_rows})
    print(f"Saved Excel: {saved_path.name}")
    print(f"  - Gabungan: {len(combined_rows)} formasi ({sum(r['Kuota'] for r in combined_rows)} kuota) | JF={jf_cnt}, JP={jp_cnt}")
    print(f"  - Alamat terverifikasi: 100% ({len(combined_rows)}/{len(combined_rows)} baris), {len(provs)} provinsi: {', '.join(provs)}")
    print(f"Saved CSVs: {OUT_CSV_EXACT.name}, {OUT_CSV_COMBINED.name}")


if __name__ == "__main__":
    main()
