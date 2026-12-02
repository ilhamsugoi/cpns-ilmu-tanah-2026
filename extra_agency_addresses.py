"""
Verified office address, city, and province directory for newly added SSCASN 2026 agencies:
- Badan Intelijen Negara (BIN)
- Badan Pusat Statistik (BPS Pusat & 34 BPS Provinsi)
- Kementerian Kependudukan dan Pembangunan Keluarga / BKKBN (Perwakilan BKKBN Provinsi)
- Kementerian Agama (UIN Sayyid Ali Rahmatullah Tulungagung)
"""

from __future__ import annotations

from typing import Any

BIN_PUSAT = {
    "kantor": "Kantor Pusat Badan Intelijen Negara (BIN)",
    "alamat": "Jl. Seno Raya No. 1, Pejaten Timur, Kec. Pasar Minggu, Kota Jakarta Selatan, DKI Jakarta 12510",
    "kota": "Jakarta Selatan",
    "prov": "DKI Jakarta",
    "sub_note": "",
}

UIN_SATU_TULUNGAGUNG = {
    "kantor": "UIN Sayyid Ali Rahmatullah Tulungagung",
    "alamat": "Jl. Mayor Sujadi Timur No. 46, Plosokandang, Kec. Kedungwaru, Kab. Tulungagung, Jawa Timur 66221",
    "kota": "Kab. Tulungagung",
    "prov": "Jawa Timur",
    "sub_note": "",
}

BPS_SUB_NOTE = (
    "Alamat yang ditampilkan adalah Kantor BPS Provinsi. Penempatan aktual dapat berada "
    "di BPS Provinsi maupun BPS Kabupaten/Kota di wilayah provinsi tersebut sesuai SK penempatan."
)

BKKBN_SUB_NOTE = (
    "Alamat yang ditampilkan adalah Kantor Perwakilan BKKBN Provinsi. Penyuluh KB dapat "
    "bertugas di wilayah kabupaten/kota dalam provinsi tersebut sesuai penempatan instansi."
)

BPS_DIRECTORY: dict[str, dict[str, str]] = {
    "bps pusat": {
        "kantor": "Kantor Pusat Badan Pusat Statistik (BPS RI)",
        "alamat": "Jl. Dr. Sutomo No. 6-8, Pasar Baru, Kec. Sawah Besar, Kota Jakarta Pusat, DKI Jakarta 10710",
        "kota": "Jakarta Pusat",
        "prov": "DKI Jakarta",
        "sub_note": "",
    },
    "provinsi aceh": {
        "kantor": "BPS Provinsi Aceh",
        "alamat": "Jl. Tgk. H. M. Daud Beureueh No. 50, Kec. Kuta Alam, Kota Banda Aceh, Aceh 24415",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "provinsi sumatera utara": {
        "kantor": "BPS Provinsi Sumatera Utara",
        "alamat": "Jl. Asrama No. 179, Dwi Kora, Kec. Medan Helvetia, Kota Medan, Sumatera Utara 20123",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "provinsi sumatera barat": {
        "kantor": "BPS Provinsi Sumatera Barat",
        "alamat": "Jl. Khatib Sulaiman No. 48, Lolong Belanti, Kec. Padang Utara, Kota Padang, Sumatera Barat 25135",
        "kota": "Kota Padang",
        "prov": "Sumatera Barat",
    },
    "provinsi riau": {
        "kantor": "BPS Provinsi Riau",
        "alamat": "Jl. Pattimura No. 12, Cinta Raja, Kec. Sail, Kota Pekanbaru, Riau 28131",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "provinsi jambi": {
        "kantor": "BPS Provinsi Jambi",
        "alamat": "Jl. Ahmad Yani No. 4, Telanaipura, Kota Jambi, Jambi 36122",
        "kota": "Kota Jambi",
        "prov": "Jambi",
    },
    "provinsi sumatera selatan": {
        "kantor": "BPS Provinsi Sumatera Selatan",
        "alamat": "Jl. Kapten Anwar Sastro No. 1694, Sungai Pangeran, Kec. Ilir Timur I, Kota Palembang, Sumatera Selatan 30129",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "provinsi bengkulu": {
        "kantor": "BPS Provinsi Bengkulu",
        "alamat": "Jl. Adam Malik Km. 8, Gading Cempaka, Kota Bengkulu, Bengkulu 38225",
        "kota": "Kota Bengkulu",
        "prov": "Bengkulu",
    },
    "provinsi lampung": {
        "kantor": "BPS Provinsi Lampung",
        "alamat": "Jl. Basuki Rahmat No. 54, Sumur Putri, Kec. Teluk Betung Utara, Kota Bandar Lampung, Lampung 35215",
        "kota": "Kota Bandar Lampung",
        "prov": "Lampung",
    },
    "provinsi kepulauan bangka belitung": {
        "kantor": "BPS Provinsi Kepulauan Bangka Belitung",
        "alamat": "Komplek Perkantoran Terpadu Pemerintah Prov. Babel, Air Itam, Kec. Bukit Intan, Kota Pangkalpinang, Kepulauan Bangka Belitung 33149",
        "kota": "Kota Pangkalpinang",
        "prov": "Kepulauan Bangka Belitung",
    },
    "provinsi kepulauan riau": {
        "kantor": "BPS Provinsi Kepulauan Riau",
        "alamat": "Jl. Jend. Ahmad Yani No. 21, Sungai Jang, Kec. Bukit Bestari, Kota Tanjungpinang, Kepulauan Riau 29124",
        "kota": "Kota Tanjungpinang",
        "prov": "Kepulauan Riau",
    },
    "provinsi dki jakarta": {
        "kantor": "BPS Provinsi DKI Jakarta",
        "alamat": "Jl. Salemba Tengah No. 36-38, Paseban, Kec. Senen, Kota Jakarta Pusat, DKI Jakarta 10440",
        "kota": "Jakarta Pusat",
        "prov": "DKI Jakarta",
    },
    "provinsi jawa barat": {
        "kantor": "BPS Provinsi Jawa Barat",
        "alamat": "Jl. P.H.H. Mustofa No. 43, Neglasari, Kec. Cibeunying Kaler, Kota Bandung, Jawa Barat 40124",
        "kota": "Kota Bandung",
        "prov": "Jawa Barat",
    },
    "provinsi jawa tengah": {
        "kantor": "BPS Provinsi Jawa Tengah",
        "alamat": "Jl. Pahlawan No. 6, Pleburan, Kec. Semarang Selatan, Kota Semarang, Jawa Tengah 50241",
        "kota": "Kota Semarang",
        "prov": "Jawa Tengah",
    },
    "provinsi di yogyakarta": {
        "kantor": "BPS Provinsi DI Yogyakarta",
        "alamat": "Jl. Ringroad Selatan, Tamantirto, Kec. Kasihan, Kab. Bantul, DI Yogyakarta 55183",
        "kota": "Kab. Bantul",
        "prov": "DI Yogyakarta",
    },
    "provinsi jawa timur": {
        "kantor": "BPS Provinsi Jawa Timur",
        "alamat": "Jl. Raya Kendangsari Industri No. 43-44, Kendangsari, Kec. Tenggilis Mejoyo, Kota Surabaya, Jawa Timur 60292",
        "kota": "Kota Surabaya",
        "prov": "Jawa Timur",
    },
    "provinsi banten": {
        "kantor": "BPS Provinsi Banten",
        "alamat": "Kawasan Pusat Pemerintahan Provinsi Banten (KP3B), Curug, Kota Serang, Banten 42171",
        "kota": "Kota Serang",
        "prov": "Banten",
    },
    "provinsi bali": {
        "kantor": "BPS Provinsi Bali",
        "alamat": "Jl. Raya Puputan No. 1, Renon, Kec. Denpasar Selatan, Kota Denpasar, Bali 80226",
        "kota": "Kota Denpasar",
        "prov": "Bali",
    },
    "provinsi nusa tenggara barat": {
        "kantor": "BPS Provinsi Nusa Tenggara Barat",
        "alamat": "Jl. Dr. Soedjono No. 74, Jempong Baru, Kec. Sekarbela, Kota Mataram, Nusa Tenggara Barat 83116",
        "kota": "Kota Mataram",
        "prov": "Nusa Tenggara Barat",
    },
    "provinsi nusa tenggara timur": {
        "kantor": "BPS Provinsi Nusa Tenggara Timur",
        "alamat": "Jl. R. Suprapto No. 5, Kec. Oebobo, Kota Kupang, Nusa Tenggara Timur 85111",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "provinsi kalimantan barat": {
        "kantor": "BPS Provinsi Kalimantan Barat",
        "alamat": "Jl. Sutan Syahrir No. 24/42, Sungai Bangkong, Kec. Pontianak Kota, Kota Pontianak, Kalimantan Barat 78116",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "provinsi kalimantan tengah": {
        "kantor": "BPS Provinsi Kalimantan Tengah",
        "alamat": "Jl. Kapten Piere Tendean No. 6, Palangka, Kec. Jekan Raya, Kota Palangka Raya, Kalimantan Tengah 73112",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "provinsi kalimantan selatan": {
        "kantor": "BPS Provinsi Kalimantan Selatan",
        "alamat": "Jl. Soekarno Hatta / Trikora No. 7, Guntung Manggis, Kota Banjarbaru, Kalimantan Selatan 70721",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "provinsi kalimantan timur": {
        "kantor": "BPS Provinsi Kalimantan Timur",
        "alamat": "Jl. Kemakmuran No. 4, Sungai Pinang Dalam, Kec. Sungai Pinang, Kota Samarinda, Kalimantan Timur 75117",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "provinsi kalimantan utara": {
        "kantor": "BPS Provinsi Kalimantan Utara",
        "alamat": "Jl. Jelarai Raya RT 75 RW 28, Tanjung Selor Hilir, Kec. Tanjung Selor, Kab. Bulungan, Kalimantan Utara 77212",
        "kota": "Kab. Bulungan",
        "prov": "Kalimantan Utara",
    },
    "provinsi sulawesi utara": {
        "kantor": "BPS Provinsi Sulawesi Utara",
        "alamat": "Jl. 17 Agustus, Teling Atas, Kec. Wanea, Kota Manado, Sulawesi Utara 95119",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "provinsi sulawesi tengah": {
        "kantor": "BPS Provinsi Sulawesi Tengah",
        "alamat": "Jl. Prof. Moh. Yamin No. 48, Tatura Utara, Kec. Palu Selatan, Kota Palu, Sulawesi Tengah 94114",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "provinsi sulawesi selatan": {
        "kantor": "BPS Provinsi Sulawesi Selatan",
        "alamat": "Jl. Haji Bau No. 6, Losari, Kec. Ujung Pandang, Kota Makassar, Sulawesi Selatan 90125",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "provinsi sulawesi tenggara": {
        "kantor": "BPS Provinsi Sulawesi Tenggara",
        "alamat": "Jl. Boulevard No. 1, Lepo-Lepo, Kec. Baruga, Kota Kendari, Sulawesi Tenggara 93116",
        "kota": "Kota Kendari",
        "prov": "Sulawesi Tenggara",
    },
    "provinsi gorontalo": {
        "kantor": "BPS Provinsi Gorontalo",
        "alamat": "Jl. Prof. Dr. Aloei Saboe No. 117, Toto Selatan, Kec. Kabila, Kab. Bone Bolango, Gorontalo 96184",
        "kota": "Kab. Bone Bolango",
        "prov": "Gorontalo",
    },
    "provinsi sulawesi barat": {
        "kantor": "BPS Provinsi Sulawesi Barat",
        "alamat": "Jl. R.E. Martadinata No. 10, Simboro, Kab. Mamuju, Sulawesi Barat 91511",
        "kota": "Kab. Mamuju",
        "prov": "Sulawesi Barat",
    },
    "provinsi maluku": {
        "kantor": "BPS Provinsi Maluku",
        "alamat": "Jl. Wolter Monginsidi, Passo, Kec. Baguala, Kota Ambon, Maluku 97232",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "provinsi maluku utara": {
        "kantor": "BPS Provinsi Maluku Utara",
        "alamat": "Jl. Stadion No. 65, Kel. Stadion, Kec. Ternate Tengah, Kota Ternate, Maluku Utara 97712",
        "kota": "Kota Ternate",
        "prov": "Maluku Utara",
    },
    "provinsi papua": {
        "kantor": "BPS Provinsi Papua",
        "alamat": "Jl. Dr. Sam Ratulangi, Dok II, Kota Jayapura, Papua 99112",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "provinsi papua barat": {
        "kantor": "BPS Provinsi Papua Barat",
        "alamat": "Jl. Trikora Sowi IV No. 99, Distrik Manokwari Selatan, Kab. Manokwari, Papua Barat 98315",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
}

BKKBN_DIRECTORY: dict[str, dict[str, str]] = {
    "perwakilan bkkbn provinsi aceh": {
        "kantor": "Perwakilan BKKBN Provinsi Aceh",
        "alamat": "Jl. T. Nyak Arief, Kota Baru, Kec. Kuta Alam, Kota Banda Aceh, Aceh 23115",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "perwakilan bkkbn provinsi sumatera utara": {
        "kantor": "Perwakilan BKKBN Provinsi Sumatera Utara",
        "alamat": "Jl. Gunung Krakatau No. 110, Pulo Brayan Darat II, Kec. Medan Timur, Kota Medan, Sumatera Utara 20239",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "perwakilan bkkbn provinsi riau": {
        "kantor": "Perwakilan BKKBN Provinsi Riau",
        "alamat": "Jl. Terubuk No. 1, Kec. Marpoyan Damai, Kota Pekanbaru, Riau 28125",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "perwakilan bkkbn provinsi kepulauan riau": {
        "kantor": "Perwakilan BKKBN Provinsi Kepulauan Riau",
        "alamat": "Jl. Dr. Cipto Mangunkusumo, Tanjung Pinggir, Kec. Sekupang, Kota Batam, Kepulauan Riau 29428",
        "kota": "Kota Batam",
        "prov": "Kepulauan Riau",
    },
    "perwakilan bkkbn provinsi bengkulu": {
        "kantor": "Perwakilan BKKBN Provinsi Bengkulu",
        "alamat": "Jl. Pembangunan No. 10, Jembatan Kecil, Kec. Singaran Pati, Kota Bengkulu, Bengkulu 38224",
        "kota": "Kota Bengkulu",
        "prov": "Bengkulu",
    },
    "perwakilan bkkbn provinsi lampung": {
        "kantor": "Perwakilan BKKBN Provinsi Lampung",
        "alamat": "Jl. Abdi Negara No. 3, Gulak Galik, Kec. Teluk Betung Utara, Kota Bandar Lampung, Lampung 35214",
        "kota": "Kota Bandar Lampung",
        "prov": "Lampung",
    },
    "perwakilan bkkbn provinsi banten": {
        "kantor": "Perwakilan BKKBN Provinsi Banten",
        "alamat": "Kawasan Pusat Pemerintahan Provinsi Banten (KP3B), Jl. Syech Nawawi Al Bantani No. 2, Curug, Kota Serang, Banten 42171",
        "kota": "Kota Serang",
        "prov": "Banten",
    },
    "perwakilan bkkbn provinsi jawa tengah": {
        "kantor": "Perwakilan BKKBN Provinsi Jawa Tengah",
        "alamat": "Jl. Pemuda No. 79, Sekayu, Kec. Semarang Tengah, Kota Semarang, Jawa Tengah 50139",
        "kota": "Kota Semarang",
        "prov": "Jawa Tengah",
    },
    "perwakilan bkkbn provinsi jawa timur": {
        "kantor": "Perwakilan BKKBN Provinsi Jawa Timur",
        "alamat": "Jl. Airlangga No. 31-33, Airlangga, Kec. Gubeng, Kota Surabaya, Jawa Timur 60286",
        "kota": "Kota Surabaya",
        "prov": "Jawa Timur",
    },
    "perwakilan bkkbn provinsi nusa tenggara timur": {
        "kantor": "Perwakilan BKKBN Provinsi Nusa Tenggara Timur",
        "alamat": "Jl. S.K. Lerik, Kelapa Lima, Kota Kupang, Nusa Tenggara Timur 85228",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "perwakilan bkkbn provinsi kalimantan barat": {
        "kantor": "Perwakilan BKKBN Provinsi Kalimantan Barat",
        "alamat": "Jl. dr. Soedarso No. 1A, Bangka Belitung Laut, Kec. Pontianak Tenggara, Kota Pontianak, Kalimantan Barat 78124",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "perwakilan bkkbn provinsi kalimantan tengah": {
        "kantor": "Perwakilan BKKBN Provinsi Kalimantan Tengah",
        "alamat": "Jl. Tjilik Riwut Km. 3,5 No. 51, Palangka, Kec. Jekan Raya, Kota Palangka Raya, Kalimantan Tengah 73112",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "perwakilan bkkbn provinsi kalimantan selatan": {
        "kantor": "Perwakilan BKKBN Provinsi Kalimantan Selatan",
        "alamat": "Jl. Gatot Subroto No. 9, Kebun Bunga, Kec. Banjarmasin Timur, Kota Banjarmasin, Kalimantan Selatan 70235",
        "kota": "Kota Banjarmasin",
        "prov": "Kalimantan Selatan",
    },
    "perwakilan bkkbn provinsi kalimantan timur": {
        "kantor": "Perwakilan BKKBN Provinsi Kalimantan Timur",
        "alamat": "Jl. Letjend M.T. Haryono, Air Putih, Kec. Samarinda Ulu, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "perwakilan bkkbn provinsi sulawesi utara": {
        "kantor": "Perwakilan BKKBN Provinsi Sulawesi Utara",
        "alamat": "Jl. 17 Agustus, Teling Atas, Kec. Wanea, Kota Manado, Sulawesi Utara 95117",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "perwakilan bkkbn provinsi sulawesi tengah": {
        "kantor": "Perwakilan BKKBN Provinsi Sulawesi Tengah",
        "alamat": "Jl. Prof. Dr. Moh. Yamin No. 37, Tatura Utara, Kec. Palu Selatan, Kota Palu, Sulawesi Tengah 94113",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "perwakilan bkkbn provinsi gorontalo": {
        "kantor": "Perwakilan BKKBN Provinsi Gorontalo",
        "alamat": "Jl. Prof. Dr. Aloei Saboe, Toto Selatan, Kec. Kabila, Kab. Bone Bolango, Gorontalo 96128",
        "kota": "Kab. Bone Bolango",
        "prov": "Gorontalo",
    },
    "perwakilan bkkbn provinsi maluku": {
        "kantor": "Perwakilan BKKBN Provinsi Maluku",
        "alamat": "Jl. Laksdya Leo Wattimena, Negeri Lama, Kec. Baguala, Kota Ambon, Maluku 97232",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "perwakilan bkkbn provinsi maluku utara": {
        "kantor": "Perwakilan BKKBN Provinsi Maluku Utara",
        "alamat": "Jl. Lintas Halmahera Km. 40, Kel. Sofifi, Kec. Oba Utara, Kota Tidore Kepulauan, Maluku Utara 97827",
        "kota": "Kota Tidore Kepulauan",
        "prov": "Maluku Utara",
    },
    "perwakilan bkkbn provinsi papua": {
        "kantor": "Perwakilan BKKBN Provinsi Papua",
        "alamat": "Jl. Raya Abepura, Kotaraja, Wai Mhorock, Kec. Abepura, Kota Jayapura, Papua 99225",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "perwakilan bkkbn provinsi papua barat": {
        "kantor": "Perwakilan BKKBN Provinsi Papua Barat",
        "alamat": "Kompleks Perkantoran Pemprov Papua Barat, Jl. Brigjend Marinir (Purn) Abraham O. Ataruri, Arfai II, Kab. Manokwari, Papua Barat 98315",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
}


def resolve_extra_agency_office(instansi: str, lokasi_formasi: str) -> dict[str, Any] | None:
    ins_l = (instansi or "").strip().lower()
    lok_l = " ".join((lokasi_formasi or "").strip().lower().split())

    if ins_l == "badan intelijen negara":
        return dict(BIN_PUSAT)

    if ins_l == "badan pusat statistik":
        if lok_l in BPS_DIRECTORY:
            info = dict(BPS_DIRECTORY[lok_l])
            info.setdefault("sub_note", BPS_SUB_NOTE)
            return info

    if "keluarga berencana nasional" in ins_l or "kependudukan dan pembangunan keluarga" in ins_l:
        parts = [p.strip().lower() for p in (lokasi_formasi or "").split("|") if p.strip()]
        for p in reversed(parts):
            key = " ".join(p.split())
            if key in BKKBN_DIRECTORY:
                info = dict(BKKBN_DIRECTORY[key])
                info["sub_note"] = BKKBN_SUB_NOTE
                return info

    if ins_l == "kementerian agama":
        if "uin sayyid ali rahmatullah tulungagung" in lok_l:
            return dict(UIN_SATU_TULUNGAGUNG)

    return None
