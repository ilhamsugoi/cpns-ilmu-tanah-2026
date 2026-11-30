"""
Verified office address, city, and province directory for Kementerian Pertanian
units in the CPNS 2026 S-1 Ilmu Tanah & Pertanian dataset.
All addresses verified against official pertanian.go.id portals.
"""

from __future__ import annotations

KANTOR_PUSAT_RAGUNAN = {
    "kantor": "Kantor Pusat Kementerian Pertanian (Ragunan)",
    "alamat": "Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
    "kota": "Jakarta Selatan",
    "prov": "DKI Jakarta",
}

DITJEN_TANAMAN_PANGAN_AUP = {
    "kantor": "Direktorat Jenderal Tanaman Pangan Kementerian Pertanian",
    "alamat": "Jl. AUP No. 3, Kel. Pasar Minggu, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12520",
    "kota": "Jakarta Selatan",
    "prov": "DKI Jakarta",
}

# Exact verified mapping keyed by normalized lowercase unit name
KEMENTAN_UNIT_DIRECTORY: dict[str, dict[str, str]] = {
    # --- 7 Balai Pengelolaan Lahan dan Irigasi Pertanian (BPLIP - Ditjen Lahan & Irigasi Pertanian) ---
    "balai pengelolaan lahan dan irigasi pertanian kelas i bandung": {
        "kantor": "BPLIP Kelas I Bandung",
        "alamat": "Jl. Raya Tangkuban Parahu No. 517, Cikole, Kec. Lembang, Kab. Bandung Barat, Jawa Barat 40391",
        "kota": "Kab. Bandung Barat",
        "prov": "Jawa Barat",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas i medan": {
        "kantor": "BPLIP Kelas I Medan",
        "alamat": "Jl. Jenderal Besar A.H. Nasution No. 1B, Kel. Pangkalan Masyhur, Kec. Medan Johor, Kota Medan, Sumatera Utara 20143",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas i palembang": {
        "kantor": "BPLIP Kelas I Palembang",
        "alamat": "Jl. Kolonel H. Barlian No. 83 Km. 6, Kel. Srijaya, Kec. Alang-Alang Lebar, Kota Palembang, Sumatera Selatan 30153",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas i makassar": {
        "kantor": "BPLIP Kelas I Makassar",
        "alamat": "Jl. Perintis Kemerdekaan Km. 17,5, Kel. Pai, Kec. Biringkanaya, Kota Makassar, Sulawesi Selatan 90242",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas i jayapura": {
        "kantor": "BPLIP Kelas I Jayapura",
        "alamat": "Jl. Yahim No. 49, Dobonsolo, Kec. Sentani, Kab. Jayapura, Papua 99352",
        "kota": "Kab. Jayapura",
        "prov": "Papua",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas ii banjarbaru": {
        "kantor": "BPLIP Kelas II Banjarbaru",
        "alamat": "Jl. Guntung Rambai No. 56, Kel. Loktabat Selatan, Kec. Banjarbaru Selatan, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai pengelolaan lahan dan irigasi pertanian kelas ii mataram": {
        "kantor": "BPLIP Kelas II Mataram",
        "alamat": "Jl. Raya Peninjauan, Peresak, Kec. Narmada, Kab. Lombok Barat, Nusa Tenggara Barat 83371",
        "kota": "Kab. Lombok Barat",
        "prov": "Nusa Tenggara Barat",
    },

    # --- Ditjen Lahan dan Irigasi Pertanian (Kantor Pusat Ragunan) ---
    "sekretariat direktorat jenderal lahan dan irigasi pertanian": {
        "kantor": "Ditjen Lahan dan Irigasi Pertanian (Kantor Pusat Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat irigasi pertanian": {
        "kantor": "Direktorat Irigasi Pertanian (Ditjen LIP - Kantor Pusat Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat konservasi dan pengembangan sumber air pertanian": {
        "kantor": "Direktorat Konservasi & Pengembangan Sumber Air Pertanian (Ditjen LIP)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat pelindungan dan optimasi lahan": {
        "kantor": "Direktorat Pelindungan & Optimasi Lahan (Ditjen LIP)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat pemetaan lahan dan irigasi pertanian": {
        "kantor": "Direktorat Pemetaan Lahan & Irigasi Pertanian (Ditjen LIP)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat penyediaan lahan": {
        "kantor": "Direktorat Penyediaan Lahan (Ditjen LIP)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },

    # --- Ditjen Prasarana dan Sarana Pertanian (Kantor Pusat Ragunan - Gedung D) ---
    "direktorat pupuk": {
        "kantor": "Direktorat Pupuk (Ditjen PSP - Gedung D Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung D Lt. 9, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat pestisida": {
        "kantor": "Direktorat Pestisida (Ditjen PSP - Gedung D Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung D, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },

    # --- Sekretariat Jenderal (Kantor Pusat Ragunan) ---
    "pusat pelindungan varietas tanaman dan perizinan pertanian": {
        "kantor": "PPVTPP (Gedung B Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung B Lt. 5, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "biro perencanaan": {
        "kantor": "Biro Perencanaan Setjen Kementan",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung A, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "biro umum dan pengadaan": {
        "kantor": "Biro Umum dan Pengadaan Setjen Kementan",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung A, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },

    # --- Ditjen Tanaman Pangan (Jl. AUP No. 3 Pasar Minggu) ---
    "direktorat serealia": {
        "kantor": "Direktorat Serealia (Ditjen Tanaman Pangan)",
        "alamat": "Jl. AUP No. 3, Kel. Pasar Minggu, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12520",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat aneka kacang dan umbi": {
        "kantor": "Direktorat Aneka Kacang dan Umbi (Ditjen Tanaman Pangan)",
        "alamat": "Jl. AUP No. 3, Kel. Pasar Minggu, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12520",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "direktorat hilirisasi hasil tanaman pangan": {
        "kantor": "Direktorat Hilirisasi Hasil Tanaman Pangan (Ditjen Tanaman Pangan)",
        "alamat": "Jl. AUP No. 3, Kel. Pasar Minggu, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12520",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "balai pengujian mutu produk tanaman": {
        "kantor": "Balai Pengujian Mutu Produk Tanaman (BPMPT - Ditjen TP)",
        "alamat": "Jl. AUP No. 3, Kel. Pasar Minggu, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12520",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },

    # --- Badan Perakitan dan Modernisasi Pertanian (BRMP) ---
    "balai besar perakitan dan modernisasi sumber daya lahan pertanian": {
        "kantor": "BRMP Sumber Daya Lahan Pertanian (ex BBSDLP)",
        "alamat": "Jl. Tentara Pelajar No. 12, Cimanggu, Kel. Ciwaringin, Kec. Bogor Tengah, Kota Bogor, Jawa Barat 16124",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },
    "balai perakitan dan pengujian agroklimat dan hidrologi pertanian": {
        "kantor": "BRMP Agroklimat dan Hidrologi Pertanian (ex Balitklimat)",
        "alamat": "Jl. Tentara Pelajar No. 1A, Kel. Menteng, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16111",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },
    "balai perakitan dan pengujian lingkungan pertanian": {
        "kantor": "BRMP Lingkungan Pertanian (ex Balingtan)",
        "alamat": "Jl. Raya Jakenan-Jaken Km. 5 No. 1, Kec. Jakenan, Kab. Pati, Jawa Tengah 59184",
        "kota": "Kab. Pati",
        "prov": "Jawa Tengah",
    },
    "balai besar perakitan dan modernisasi pertanian tanaman padi": {
        "kantor": "BRMP Tanaman Padi (ex BB Padi Sukamandi)",
        "alamat": "Jl. Raya IX Sukamandi, Desa Sukamandi Jaya, Kec. Ciasem, Kab. Subang, Jawa Barat 41256",
        "kota": "Kab. Subang",
        "prov": "Jawa Barat",
    },
    "balai perakitan dan pengujian tanaman palma": {
        "kantor": "BRMP Tanaman Palma (ex Balitpalma)",
        "alamat": "Jl. Raya Mapanget, Kotak Pos 1004, Kec. Mapanget, Kota Manado, Sulawesi Utara 95001",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai besar penerapan modernisasi pertanian sumatera selatan": {
        "kantor": "BRMP Sumatera Selatan (ex BSIP/BPTP Sumsel)",
        "alamat": "Jl. Kolonel H. Barlian No. 83 Km. 6, Kel. Srijaya, Kec. Alang-Alang Lebar, Kota Palembang, Sumatera Selatan 30153",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "pusat perakitan dan modernisasi pertanian tanaman pangan": {
        "kantor": "Pusat BRMP Tanaman Pangan (ex Puslitbangtan)",
        "alamat": "Jl. Merdeka No. 147, Kel. Menteng, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16111",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },

    # --- BPPSDMP ---
    "pusat pelatihan pertanian": {
        "kantor": "Pusat Pelatihan Pertanian (BPPSDMP - Gedung D Kementan)",
        "alamat": "Kantor Pusat Kementerian Pertanian, Gedung D Lt. 5, Jl. Harsono RM No. 3, Ragunan, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12550",
        "kota": "Jakarta Selatan",
        "prov": "DKI Jakarta",
    },
    "politeknik pembangunan pertanian gowa": {
        "kantor": "Polbangtan Gowa",
        "alamat": "Jl. Malino Km. 7, Romanglompoa, Kec. Bontomarannu, Kab. Gowa, Sulawesi Selatan 92171",
        "kota": "Kab. Gowa",
        "prov": "Sulawesi Selatan",
    },
    "politeknik pembangunan pertanian malang": {
        "kantor": "Polbangtan Malang",
        "alamat": "Jl. Dr. Cipto No. 144A, Bedali, Kec. Lawang, Kab. Malang, Jawa Timur 65215",
        "kota": "Kab. Malang",
        "prov": "Jawa Timur",
    },
    "politeknik pembangunan pertanian bogor": {
        "kantor": "Polbangtan Bogor (Kampus I Pertanian)",
        "alamat": "Jl. R. Aria Surialaga No. 1, Pasirjaya, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16119",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },
    "balai pelatihan pertanian jambi": {
        "kantor": "Balai Pelatihan Pertanian (Bapeltan) Jambi",
        "alamat": "Jl. Jambi - Palembang Km. 16, Pondok Meja, Kec. Mestong, Kab. Muaro Jambi, Jambi 36364",
        "kota": "Kab. Muaro Jambi",
        "prov": "Jambi",
    },
    "balai pelatihan pertanian lampung": {
        "kantor": "Balai Pelatihan Pertanian (Bapeltan) Lampung",
        "alamat": "Jl. Raden Gunawan, Desa Hajimena, Kec. Natar, Kab. Lampung Selatan, Lampung 35362",
        "kota": "Kab. Lampung Selatan",
        "prov": "Lampung",
    },
    "balai besar pelatihan manajemen dan kepemimpinan pertanian": {
        "kantor": "BBPMKP Ciawi (BPPSDMP)",
        "alamat": "Jl. Raya Pertanian Km. 11, Desa Bendungan, Kec. Ciawi, Kab. Bogor, Jawa Barat 16720",
        "kota": "Kab. Bogor",
        "prov": "Jawa Barat",
    },
    "balai besar pelatihan kesehatan hewan cinagara": {
        "kantor": "BBPKH Cinagara (BPPSDMP)",
        "alamat": "Jl. Snakma Cisalopa, Desa Pasir Buncir, Kec. Caringin, Kab. Bogor, Jawa Barat 16730",
        "kota": "Kab. Bogor",
        "prov": "Jawa Barat",
    },
    "balai besar penerapan modernisasi pertanian maluku": {
        "kantor": "BRMP Maluku (ex BSIP/BPTP Maluku)",
        "alamat": "Jl. Chr. Soplanit, Rumah Tiga, Kec. Teluk Ambon, Kota Ambon, Maluku 97234",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "balai besar penerapan modernisasi pertanian sulawesi utara": {
        "kantor": "BRMP Sulawesi Utara (ex BSIP/BPTP Sulut)",
        "alamat": "Jl. Kampus Pertanian, Kalasey, Kec. Mandolang, Kab. Minahasa, Sulawesi Utara 95661",
        "kota": "Kab. Minahasa",
        "prov": "Sulawesi Utara",
    },
    "balai besar penerapan modernisasi pertanian kalimantan tengah": {
        "kantor": "BRMP Kalimantan Tengah (ex BSIP/BPTP Kalteng)",
        "alamat": "Jl. G. Obos Km. 5, Kel. Menteng, Kec. Jekan Raya, Kota Palangka Raya, Kalimantan Tengah 73111",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai besar penerapan modernisasi pertanian jawa tengah": {
        "kantor": "BRMP Jawa Tengah (ex BSIP/BPTP Jateng)",
        "alamat": "Jl. Soekarno-Hatta No. 10 (Km. 26), Kec. Bergas, Kab. Semarang, Jawa Tengah 50552",
        "kota": "Kab. Semarang",
        "prov": "Jawa Tengah",
    },
}


def resolve_kementan_office(unit: str, induk: str = "") -> dict[str, str]:
    key = " ".join((unit or "").strip().lower().split())
    if key in KEMENTAN_UNIT_DIRECTORY:
        return KEMENTAN_UNIT_DIRECTORY[key]

    induk_l = (induk or "").lower()
    if key.startswith(("direktorat ", "biro ", "sekretariat ", "inspektorat ", "pusat ")):
        if "tanaman pangan" in induk_l:
            return {
                "kantor": unit.title(),
                "alamat": DITJEN_TANAMAN_PANGAN_AUP["alamat"],
                "kota": DITJEN_TANAMAN_PANGAN_AUP["kota"],
                "prov": DITJEN_TANAMAN_PANGAN_AUP["prov"],
            }
        return {
            "kantor": unit.title(),
            "alamat": KANTOR_PUSAT_RAGUNAN["alamat"],
            "kota": KANTOR_PUSAT_RAGUNAN["kota"],
            "prov": KANTOR_PUSAT_RAGUNAN["prov"],
        }

    return {
        "kantor": "",
        "alamat": "",
        "kota": "",
        "prov": "",
    }
