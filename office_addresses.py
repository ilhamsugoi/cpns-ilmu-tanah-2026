"""
Verified office address & province directory for all Satker / UPT / Kantor Pusat
in the CPNS & PPPK 2026 Ilmu Tanah / Sumber Daya Lahan / Pertanian dataset.
"""

from __future__ import annotations

from typing import Any

KANTOR_PUSAT_KEMENHUT = {
    "kantor": "Kantor Pusat Kementerian Kehutanan (Gedung Manggala Wanabakti)",
    "alamat": "Gedung Manggala Wanabakti, Jl. Jenderal Gatot Subroto, Senayan, Kec. Tanah Abang, Kota Jakarta Pusat, DKI Jakarta 10270",
    "kota": "Jakarta Pusat",
    "prov": "DKI Jakarta",
}

KAMPUS_GUNUNG_BATU_BOGOR = {
    "kantor": "Kompleks Kementerian Kehutanan Gunung Batu Bogor",
    "alamat": "Jl. Raya Gunung Batu No. 5, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16118",
    "kota": "Kota Bogor",
    "prov": "Jawa Barat",
}

BADAN_GIZI_NASIONAL = {
    "kantor": "Kantor Pusat Badan Gizi Nasional (BGN)",
    "alamat": "Jl. Kebon Sirih No. 1, Gambir, Kec. Menteng, Kota Jakarta Pusat, DKI Jakarta 10340",
    "kota": "Jakarta Pusat",
    "prov": "DKI Jakarta",
}

# Exact mapping for UPT / Satker Daerah & Khusus (case-insensitive normalized keys)
SATKER_DIRECTORY: dict[str, dict[str, str]] = {
    # --- BBKSDA (8) ---
    "balai besar konservasi sumber daya alam jawa barat": {
        "kantor": "BBKSDA Jawa Barat",
        "alamat": "Jl. Gedebage Selatan No. 117, Cisaranten Kidul, Kec. Rancasari, Kota Bandung, Jawa Barat 40293",
        "kota": "Kota Bandung",
        "prov": "Jawa Barat",
    },
    "balai besar konservasi sumber daya alam jawa timur": {
        "kantor": "BBKSDA Jawa Timur",
        "alamat": "Komplek Dinas Kehutanan Prov. Jatim, Jl. Bandara Juanda, Kab. Sidoarjo, Jawa Timur 61253",
        "kota": "Kab. Sidoarjo",
        "prov": "Jawa Timur",
    },
    "balai besar konservasi sumber daya alam nusa tenggara timur": {
        "kantor": "BBKSDA Nusa Tenggara Timur",
        "alamat": "Jl. S.K. Lerik, Kel. Kelapa Lima, Kec. Kelapa Lima, Kota Kupang, Nusa Tenggara Timur 85228",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "balai besar konservasi sumber daya alam papua": {
        "kantor": "BBKSDA Papua",
        "alamat": "Jl. Raya Abepura - Kotaraja, Padang Bulan/Waena, Kota Jayapura, Papua",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "balai besar konservasi sumber daya alam papua barat daya": {
        "kantor": "BBKSDA Papua Barat Daya",
        "alamat": "Jl. Sungai Maruni Km. 10, Klawuyuk, Kota Sorong, Papua Barat Daya",
        "kota": "Kota Sorong",
        "prov": "Papua Barat Daya",
    },
    "balai besar konservasi sumber daya alam riau": {
        "kantor": "BBKSDA Riau",
        "alamat": "Jl. H.R. Soebrantas Km. 8,5, Sidomulyo Barat, Kec. Tampan, Kota Pekanbaru, Riau 28294",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "balai besar konservasi sumber daya alam sulawesi selatan": {
        "kantor": "BBKSDA Sulawesi Selatan",
        "alamat": "Jl. Perintis Kemerdekaan Km. 13,7, Kota Makassar, Sulawesi Selatan 90242",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai besar konservasi sumber daya alam sumatera utara": {
        "kantor": "BBKSDA Sumatera Utara",
        "alamat": "Jl. Sisingamangaraja Km. 5,5 No. 14, Marindal, Kota Medan, Sumatera Utara",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    # --- BKSDA (18) ---
    "balai konservasi sumber daya alam aceh": {
        "kantor": "BKSDA Aceh",
        "alamat": "Komplek Kantor Kehutanan, Jl. Cut Nyak Dhien Km. 1,2, Simpang Dodik, Kel. Emperom, Kec. Jaya Baru, Kota Banda Aceh, Aceh 23236",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "balai konservasi sumber daya alam bali": {
        "kantor": "BKSDA Bali",
        "alamat": "Jl. Suwung Batan Kendal No. 37, Sesetan, Denpasar Selatan, Kota Denpasar, Bali 80223",
        "kota": "Kota Denpasar",
        "prov": "Bali",
    },
    "balai konservasi sumber daya alam bengkulu": {
        "kantor": "BKSDA Bengkulu",
        "alamat": "Jl. Mahoni No. 55, Padang Jati, Kec. Ratu Samban, Kota Bengkulu, Bengkulu 38222",
        "kota": "Kota Bengkulu",
        "prov": "Bengkulu",
    },
    "balai konservasi sumber daya alam jakarta": {
        "kantor": "BKSDA Jakarta",
        "alamat": "Jl. Salemba Raya No. 9, Kota Jakarta Pusat, DKI Jakarta 10440",
        "kota": "Jakarta Pusat",
        "prov": "DKI Jakarta",
    },
    "balai konservasi sumber daya alam jambi": {
        "kantor": "BKSDA Jambi",
        "alamat": "Jl. Arief Rachman Hakim No. 10B Lt. II, Telanaipura, Kota Jambi, Jambi 36124",
        "kota": "Kota Jambi",
        "prov": "Jambi",
    },
    "balai konservasi sumber daya alam jawa tengah": {
        "kantor": "BKSDA Jawa Tengah",
        "alamat": "Jl. Dr. Suratmo No. 171, Kalibanteng Kidul, Kec. Semarang Barat, Kota Semarang, Jawa Tengah 50147",
        "kota": "Kota Semarang",
        "prov": "Jawa Tengah",
    },
    "balai konservasi sumber daya alam kalimantan barat": {
        "kantor": "BKSDA Kalimantan Barat",
        "alamat": "Jl. Jenderal Ahmad Yani No. 121, Kota Pontianak, Kalimantan Barat 78124",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "balai konservasi sumber daya alam kalimantan selatan": {
        "kantor": "BKSDA Kalimantan Selatan",
        "alamat": "Jl. Sungai Ulin No. 28B / Jl. Ir. P.M. Noor No. 58, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai konservasi sumber daya alam kalimantan tengah": {
        "kantor": "BKSDA Kalimantan Tengah",
        "alamat": "Jl. Yos Sudarso No. 3, Kota Palangka Raya, Kalimantan Tengah 73112",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai konservasi sumber daya alam kalimantan timur": {
        "kantor": "BKSDA Kalimantan Timur",
        "alamat": "Jl. Teuku Umar RT. 34, Kel. Karang Asam Hilir, Kec. Sungai Kunjang, Kota Samarinda, Kalimantan Timur",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "balai konservasi sumber daya alam maluku": {
        "kantor": "BKSDA Maluku",
        "alamat": "Jl. Kebun Cengkeh, Batu Merah, Kota Ambon, Maluku 97128",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "balai konservasi sumber daya alam nusa tenggara barat": {
        "kantor": "BKSDA Nusa Tenggara Barat",
        "alamat": "Jl. Majapahit No. 54B, Kekalik Jaya, Kec. Sekarbela, Kota Mataram, Nusa Tenggara Barat 83115",
        "kota": "Kota Mataram",
        "prov": "Nusa Tenggara Barat",
    },
    "balai konservasi sumber daya alam sulawesi tengah": {
        "kantor": "BKSDA Sulawesi Tengah",
        "alamat": "Jl. Prof. Moh. Yamin No. 19, Birobuli Utara, Kec. Palu Selatan, Kota Palu, Sulawesi Tengah 94121",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "balai konservasi sumber daya alam sulawesi tenggara": {
        "kantor": "BKSDA Sulawesi Tenggara",
        "alamat": "Jl. Laute No. 7, Mandonga, Kota Kendari, Sulawesi Tenggara 93111",
        "kota": "Kota Kendari",
        "prov": "Sulawesi Tenggara",
    },
    "balai konservasi sumber daya alam sulawesi utara": {
        "kantor": "BKSDA Sulawesi Utara",
        "alamat": "Jl. Tololiu Supit, Tingkulu, Kota Manado, Sulawesi Utara 95117",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai konservasi sumber daya alam sumatera barat": {
        "kantor": "BKSDA Sumatera Barat",
        "alamat": "Jl. Khatib Sulaiman No. 46, Kota Padang, Sumatera Barat",
        "kota": "Kota Padang",
        "prov": "Sumatera Barat",
    },
    "balai konservasi sumber daya alam sumatera selatan": {
        "kantor": "BKSDA Sumatera Selatan",
        "alamat": "Jl. Kol. H. Burlian Km. 6 No. 79 (Punti Kayu), Sukarami, Kota Palembang, Sumatera Selatan 30153",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai konservasi sumber daya alam yogyakarta": {
        "kantor": "BKSDA Yogyakarta",
        "alamat": "Jl. Dr. Rajiman Km. 0,4, Tridadi, Kec. Sleman, Kab. Sleman, DI Yogyakarta 55511",
        "kota": "Kab. Sleman",
        "prov": "DI Yogyakarta",
    },
    # --- BPKH Wilayah (18) ---
    "balai pemantapan kawasan hutan wilayah iii": {
        "kantor": "BPKH Wilayah III Pontianak",
        "alamat": "Jl. Jenderal Ahmad Yani No. 121, Kota Pontianak, Kalimantan Barat 78124",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "balai pemantapan kawasan hutan wilayah iv": {
        "kantor": "BPKH Wilayah IV Samarinda",
        "alamat": "Jl. Rapak Indah No. 184, Karang Asam Ulu, Kec. Sungai Kunjang, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "balai pemantapan kawasan hutan wilayah v": {
        "kantor": "BPKH Wilayah V Banjarbaru",
        "alamat": "Jl. Ir. Pangeran M. Noor, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai pemantapan kawasan hutan wilayah vi": {
        "kantor": "BPKH Wilayah VI Manado",
        "alamat": "Jl. Tujuh Belas Agustus, Kec. Wanea, Kota Manado, Sulawesi Utara 95119",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai pemantapan kawasan hutan wilayah vii": {
        "kantor": "BPKH Wilayah VII Makassar",
        "alamat": "Jl. Racing Center I No. 1 (Jl. Prof. Dr. Abdurahman Basalamah), Panaikang, Kota Makassar, Sulawesi Selatan",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai pemantapan kawasan hutan wilayah viii": {
        "kantor": "BPKH Wilayah VIII Denpasar",
        "alamat": "Jl. Kapten Tantular No. 1, Komplek Niti Mandala Renon, Kota Denpasar, Bali 80234",
        "kota": "Kota Denpasar",
        "prov": "Bali",
    },
    "balai pemantapan kawasan hutan wilayah x": {
        "kantor": "BPKH Wilayah X Jayapura",
        "alamat": "Jl. Raya Abepura, Kotaraja, Kota Jayapura, Papua 99531",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "balai pemantapan kawasan hutan wilayah xii": {
        "kantor": "BPKH Wilayah XII Tanjungpinang",
        "alamat": "Jl. Ganet Km. 14, Kel. Pinang Kencana, Kec. Tanjungpinang Timur, Kota Tanjungpinang, Kepulauan Riau 29112",
        "kota": "Kota Tanjungpinang",
        "prov": "Kepulauan Riau",
    },
    "balai pemantapan kawasan hutan wilayah xiii": {
        "kantor": "BPKH Wilayah XIII Pangkalpinang",
        "alamat": "Jl. Raya Pasir Padi, Kel. Air Itam/Temberan, Kec. Bukit Intan, Kota Pangkalpinang, Kep. Bangka Belitung",
        "kota": "Kota Pangkalpinang",
        "prov": "Kep. Bangka Belitung",
    },
    "balai pemantapan kawasan hutan wilayah xiv": {
        "kantor": "BPKH Wilayah XIV Kupang",
        "alamat": "Jl. Perintis Kemerdekaan I, Kayu Putih, Kota Kupang, Nusa Tenggara Timur",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "balai pemantapan kawasan hutan wilayah xv": {
        "kantor": "BPKH Wilayah XV Gorontalo",
        "alamat": "Jl. Rusli Datau, Kel. Dulomo Selatan, Kec. Kota Utara, Kota Gorontalo, Gorontalo",
        "kota": "Kota Gorontalo",
        "prov": "Gorontalo",
    },
    "balai pemantapan kawasan hutan wilayah xvi": {
        "kantor": "BPKH Wilayah XVI Palu",
        "alamat": "Jl. Abdul Rahman Saleh No. 18, Kel. Birobuli Utara, Kec. Palu Selatan, Kota Palu, Sulawesi Tengah",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "balai pemantapan kawasan hutan wilayah xvii": {
        "kantor": "BPKH Wilayah XVII Manokwari",
        "alamat": "Jl. Angkasa Mulyono No. 17, Amban, Kab. Manokwari, Papua Barat",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    "balai pemantapan kawasan hutan wilayah xviii": {
        "kantor": "BPKH Wilayah XVIII Banda Aceh",
        "alamat": "Jl. Cut Nyak Dhien Km. 1,9 No. 28A, Kota Banda Aceh, Aceh 23351",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "balai pemantapan kawasan hutan wilayah xix": {
        "kantor": "BPKH Wilayah XIX Pekanbaru",
        "alamat": "Jl. Majalengka No. 101, Sidomulyo Timur, Kec. Marpoyan Damai, Kota Pekanbaru, Riau",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "balai pemantapan kawasan hutan wilayah xx": {
        "kantor": "BPKH Wilayah XX Bandar Lampung",
        "alamat": "Jl. Pramuka No. 20 / Jl. Raden Gunawan No. 41, Rajabasa, Kota Bandar Lampung, Lampung 35154",
        "kota": "Kota Bandar Lampung",
        "prov": "Lampung",
    },
    "balai pemantapan kawasan hutan wilayah xxi": {
        "kantor": "BPKH Wilayah XXI Palangka Raya",
        "alamat": "Jl. R.T.A. Milono Km. 7 / Jl. G. Obos No. 147, Kota Palangka Raya, Kalimantan Tengah 73112",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai pemantapan kawasan hutan wilayah xxii": {
        "kantor": "BPKH Wilayah XXII Kendari",
        "alamat": "Jl. Balai Kota III No. 42, Kota Kendari, Sulawesi Tenggara",
        "kota": "Kota Kendari",
        "prov": "Sulawesi Tenggara",
    },
    # --- Balai Gakkum (5) ---
    "balai penegakan hukum kehutanan wilayah jawa, bali, dan nusa tenggara": {
        "kantor": "Balai Gakkum Kehutanan Wil. Jabalnusra",
        "alamat": "Jl. Bandara Juanda No. 100, Kab. Sidoarjo, Jawa Timur 61253",
        "kota": "Kab. Sidoarjo",
        "prov": "Jawa Timur",
    },
    "balai penegakan hukum kehutanan wilayah kalimantan": {
        "kantor": "Balai Gakkum Kehutanan Wil. Kalimantan",
        "alamat": "Jl. R.T.A. Milono Km. 8,5, Kel. Sabaru, Kota Palangka Raya, Kalimantan Tengah (serta seksi di Samarinda & Pontianak)",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai penegakan hukum kehutanan wilayah maluku dan papua": {
        "kantor": "Balai Gakkum Kehutanan Wil. Maluku & Papua",
        "alamat": "Jl. Reremi Permai No. 18, Kel. Manokwari Barat, Kab. Manokwari, Papua Barat",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    "balai penegakan hukum kehutanan wilayah sulawesi": {
        "kantor": "Balai Gakkum Kehutanan Wil. Sulawesi",
        "alamat": "Jl. Perintis Kemerdekaan Km. 17, Sudiang, Kota Makassar, Sulawesi Selatan",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai penegakan hukum kehutanan wilayah sumatera": {
        "kantor": "Balai Gakkum Kehutanan Wil. Sumatera",
        "alamat": "Jl. STM Suka Eka No. 9, Kel. Sukamaju, Kec. Medan Johor, Kota Medan, Sumatera Utara",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    # --- Balai Pengendalian Kebakaran Hutan / PPI (5) ---
    "balai pengendalian kebakaran hutan wilayah jawa, bali, dan nusa tenggara": {
        "kantor": "Balai Pengendalian Kebakaran Hutan Wil. Jabalnusra",
        "alamat": "Jl. By Pass Ngurah Rai Km. 21, Suwung Kauh, Kota Denpasar, Bali",
        "kota": "Kota Denpasar",
        "prov": "Bali",
    },
    "balai pengendalian kebakaran hutan wilayah kalimantan": {
        "kantor": "Balai Pengendalian Kebakaran Hutan Wil. Kalimantan",
        "alamat": "Jl. Jenderal Soedirman No. 8, Kec. Jekan Raya, Kota Palangka Raya, Kalimantan Tengah 73111",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai pengendalian kebakaran hutan wilayah maluku dan papua": {
        "kantor": "Balai Pengendalian Kebakaran Hutan Wil. Maluku & Papua",
        "alamat": "Jl. Reremi Puncak, Kab. Manokwari, Papua Barat",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    "balai pengendalian kebakaran hutan wilayah sulawesi": {
        "kantor": "Balai Pengendalian Kebakaran Hutan Wil. Sulawesi",
        "alamat": "Jl. Perintis Kemerdekaan Km. 16,5, Komplek Bulurokeng Permai No. 1, Kel. Pai, Kec. Biringkanaya, Kota Makassar, Sulawesi Selatan 90242",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai pengendalian kebakaran hutan wilayah sumatera": {
        "kantor": "Balai Pengendalian Kebakaran Hutan Wil. Sumatera",
        "alamat": "Jl. AMD, Kel. Talang Jambe, Kec. Sukarami, Kota Palembang, Sumatera Selatan 30152",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    # --- BPDAS (32) ---
    "balai pengelolaan daerah aliran sungai agam kuantan": {
        "kantor": "BPDAS Agam Kuantan",
        "alamat": "Jl. Khatib Sulaiman No. 46, Kota Padang, Sumatera Barat 25137",
        "kota": "Kota Padang",
        "prov": "Sumatera Barat",
    },
    "balai pengelolaan daerah aliran sungai ake malamo": {
        "kantor": "BPDAS Ake Malamo",
        "alamat": "Jl. Kalumata Puncak, Kota Ternate, Maluku Utara 97718",
        "kota": "Kota Ternate",
        "prov": "Maluku Utara",
    },
    "balai pengelolaan daerah aliran sungai barito": {
        "kantor": "BPDAS Barito",
        "alamat": "Jl. Sungai Ulin No. 28, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai pengelolaan daerah aliran sungai batanghari": {
        "kantor": "BPDAS Batanghari",
        "alamat": "Jl. Arif Rahman Hakim No. 10B, Telanaipura, Kota Jambi, Jambi 36124",
        "kota": "Kota Jambi",
        "prov": "Jambi",
    },
    "balai pengelolaan daerah aliran sungai benain noelmina": {
        "kantor": "BPDAS Benain Noelmina",
        "alamat": "Jl. Frans Seda (Jl. El Tari II), Kota Kupang, Nusa Tenggara Timur 85111",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "balai pengelolaan daerah aliran sungai bone limboto": {
        "kantor": "BPDAS Bone Limboto",
        "alamat": "Jl. Yusuf Hasiru, Limboto, Kab. Gorontalo, Gorontalo 96211",
        "kota": "Kab. Gorontalo",
        "prov": "Gorontalo",
    },
    "balai pengelolaan daerah aliran sungai brantas sampean": {
        "kantor": "BPDAS Brantas Sampean",
        "alamat": "Jl. R. Moh. Mangundiprojo No. 1, Buduran, Kab. Sidoarjo, Jawa Timur 61252",
        "kota": "Kab. Sidoarjo",
        "prov": "Jawa Timur",
    },
    "balai pengelolaan daerah aliran sungai cimanuk citanduy": {
        "kantor": "BPDAS Cimanuk Citanduy",
        "alamat": "Jl. Soekarno Hatta No. 751 (Km. 11,2), Kota Bandung, Jawa Barat 40292",
        "kota": "Kota Bandung",
        "prov": "Jawa Barat",
    },
    "balai pengelolaan daerah aliran sungai citarum ciliwung": {
        "kantor": "BPDAS Citarum Ciliwung",
        "alamat": "Jl. Rasamala No. 39-40, Taman Yasmin, Kota Bogor, Jawa Barat",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },
    "balai pengelolaan daerah aliran sungai dodokan moyosari": {
        "kantor": "BPDAS Dodokan Moyosari",
        "alamat": "Jl. Majapahit No. 54C, Kota Mataram, Nusa Tenggara Barat 83125",
        "kota": "Kota Mataram",
        "prov": "Nusa Tenggara Barat",
    },
    "balai pengelolaan daerah aliran sungai indragiri rokan": {
        "kantor": "BPDAS Indragiri Rokan",
        "alamat": "Jl. H.R. Soebrantas Km. 8,5, Kota Pekanbaru, Riau 28294",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "balai pengelolaan daerah aliran sungai jeneberang saddang": {
        "kantor": "BPDAS Jeneberang Saddang",
        "alamat": "Jl. Perintis Kemerdekaan Km. 16,5, Kota Makassar, Sulawesi Selatan 90242",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai pengelolaan daerah aliran sungai kahayan": {
        "kantor": "BPDAS Kahayan",
        "alamat": "Jl. R.T.A. Milono Km. 2,5, Kota Palangka Raya, Kalimantan Tengah 73111",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai pengelolaan daerah aliran sungai kapuas": {
        "kantor": "BPDAS Kapuas",
        "alamat": "Jl. Jenderal Ahmad Yani No. 121, Kota Pontianak, Kalimantan Barat 78124",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "balai pengelolaan daerah aliran sungai karama": {
        "kantor": "BPDAS Karama",
        "alamat": "Jl. Bau Massepe No. 12, Kel. Binanga, Kec. Mamuju, Kab. Mamuju, Sulawesi Barat 91511",
        "kota": "Kab. Mamuju",
        "prov": "Sulawesi Barat",
    },
    "balai pengelolaan daerah aliran sungai ketahun": {
        "kantor": "BPDAS Ketahun",
        "alamat": "Jl. Jati No. 39, Sawah Lebar, Kota Bengkulu, Bengkulu 38225",
        "kota": "Kota Bengkulu",
        "prov": "Bengkulu",
    },
    "balai pengelolaan daerah aliran sungai konaweha": {
        "kantor": "BPDAS Konaweha",
        "alamat": "Kota Kendari, Provinsi Sulawesi Tenggara (cek titik persis via Google Maps)",
        "kota": "Kota Kendari",
        "prov": "Sulawesi Tenggara",
    },
    "balai pengelolaan daerah aliran sungai krueng aceh": {
        "kantor": "BPDAS Krueng Aceh",
        "alamat": "Jl. Cut Nyak Dhien Km. 1,2, Emperom, Kec. Jaya Baru, Kota Banda Aceh, Aceh 23232",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "balai pengelolaan daerah aliran sungai mahakam berau": {
        "kantor": "BPDAS Mahakam Berau",
        "alamat": "Jl. H.M. Ardans / Jl. M.T. Haryono, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "balai pengelolaan daerah aliran sungai memberamo": {
        "kantor": "BPDAS Mamberamo",
        "alamat": "Jl. Raya Abepura - Kotaraja (Komplek Persemaian Skyland), Kota Jayapura, Papua 99351",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "balai pengelolaan daerah aliran sungai musi": {
        "kantor": "BPDAS Musi",
        "alamat": "Komplek Perkantoran Kehutanan Punti Kayu, Jl. Kol. H. Burlian Km. 6,5, Kota Palembang, Sumatera Selatan",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai pengelolaan daerah aliran sungai palu poso": {
        "kantor": "BPDAS Palu Poso",
        "alamat": "Jl. Prof. Moh. Yamin No. 2A, Birobuli Utara, Kec. Palu Selatan, Kota Palu, Sulawesi Tengah 94111",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "balai pengelolaan daerah aliran sungai pemali jratun": {
        "kantor": "BPDAS Pemali Jratun",
        "alamat": "Jl. Raya Kedungmundu No. 26, Kota Semarang, Jawa Tengah 50273",
        "kota": "Kota Semarang",
        "prov": "Jawa Tengah",
    },
    "balai pengelolaan daerah aliran sungai remu ransiki": {
        "kantor": "BPDAS Remu Ransiki",
        "alamat": "Jl. Drs. Esau Sesa, Sowi Gunung, Kab. Manokwari, Papua Barat 98312",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    "balai pengelolaan daerah aliran sungai sei jang duriangkang": {
        "kantor": "BPDAS Sei Jang Duriangkang",
        "alamat": "Jl. Daeng Kamboja Km. 14, Kel. Air Raja, Tanjungpinang Timur, Kota Tanjungpinang, Kepulauan Riau 29112",
        "kota": "Kota Tanjungpinang",
        "prov": "Kepulauan Riau",
    },
    "balai pengelolaan daerah aliran sungai serayu opak progo": {
        "kantor": "BPDAS Serayu Opak Progo",
        "alamat": "Jl. Gedongkuning No. 172A, Kota Yogyakarta, DI Yogyakarta 55171",
        "kota": "Kota Yogyakarta",
        "prov": "DI Yogyakarta",
    },
    "balai pengelolaan daerah aliran sungai solo": {
        "kantor": "BPDAS Solo",
        "alamat": "Jl. Tentara Pelajar, Plempungan, Bolon, Kec. Colomadu, Kab. Karanganyar, Jawa Tengah 57178",
        "kota": "Kab. Karanganyar",
        "prov": "Jawa Tengah",
    },
    "balai pengelolaan daerah aliran sungai tondano": {
        "kantor": "BPDAS Tondano",
        "alamat": "Jl. Tololiu Supit II No. 10, Tingkulu, Kec. Wanea, Kota Manado, Sulawesi Utara",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai pengelolaan daerah aliran sungai unda anyar": {
        "kantor": "BPDAS Unda Anyar",
        "alamat": "Jl. By Pass Ngurah Rai Km. 23,5 No. 6, Tuban, Kuta, Kab. Badung, Bali 80361",
        "kota": "Kab. Badung",
        "prov": "Bali",
    },
    "balai pengelolaan daerah aliran sungai waehapu batu merah": {
        "kantor": "BPDAS Waehapu Batu Merah",
        "alamat": "Gedung Kehutanan Pamahanu Ewang Lt. 2, Jl. Kebun Cengkeh, Batu Merah, Kec. Sirimau, Kota Ambon, Maluku",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "balai pengelolaan daerah aliran sungai wampu sei ular": {
        "kantor": "BPDAS Wampu Sei Ular",
        "alamat": "Jl. Sisingamangaraja Km. 5,5 No. 14, Marendal, Kota Medan, Sumatera Utara 20147",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "balai pengelolaan daerah aliran sungai way seputih way sekampung": {
        "kantor": "BPDAS Way Seputih Way Sekampung",
        "alamat": "Komplek Kehutanan Rajabasa, Jl. H. Zainal Abidin Pagar Alam, Kota Bandar Lampung, Lampung 35144",
        "kota": "Kota Bandar Lampung",
        "prov": "Lampung",
    },
    # --- BPHL Wilayah I - XVIII (18) ---
    "balai pengelolaan hutan lestari wilayah i": {
        "kantor": "BPHL Wilayah I Banda Aceh",
        "alamat": "Jl. Soekarno-Hatta No. 5, Lamblang Manyang, Kec. Darul Imarah, Kab. Aceh Besar, Aceh",
        "kota": "Kab. Aceh Besar",
        "prov": "Aceh",
    },
    "balai pengelolaan hutan lestari wilayah ii": {
        "kantor": "BPHL Wilayah II Medan",
        "alamat": "Jl. Sisingamangaraja Km. 5,5 No. 14, Harjosari II, Kec. Medan Amplas, Kota Medan, Sumatera Utara 20217",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "balai pengelolaan hutan lestari wilayah iii": {
        "kantor": "BPHL Wilayah III Pekanbaru",
        "alamat": "Jl. Arifin Ahmad, Kota Pekanbaru, Riau",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "balai pengelolaan hutan lestari wilayah iv": {
        "kantor": "BPHL Wilayah IV Jambi",
        "alamat": "Jl. Arif Rahman Hakim No. 10A, Kota Jambi, Jambi",
        "kota": "Kota Jambi",
        "prov": "Jambi",
    },
    "balai pengelolaan hutan lestari wilayah v": {
        "kantor": "BPHL Wilayah V Palembang",
        "alamat": "Jl. Letjen Harun Sohar, Tanjung Api-Api No. 32, Kebun Bunga, Kec. Sukarami, Kota Palembang, Sumatera Selatan",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai pengelolaan hutan lestari wilayah vi": {
        "kantor": "BPHL Wilayah VI Bandar Lampung",
        "alamat": "Jl. Pramuka No. 49, Kel. Kemiling Raya, Kota Bandar Lampung, Lampung",
        "kota": "Kota Bandar Lampung",
        "prov": "Lampung",
    },
    "balai pengelolaan hutan lestari wilayah vii": {
        "kantor": "BPHL Wilayah VII (Jawa Barat / Regional Jawa)",
        "alamat": "Wilayah Kerja Jawa Barat & Banten (cek titik kantor terbaru melalui portal phl.kehutanan.go.id / Google Maps)",
        "kota": "Bandung / Jawa Barat",
        "prov": "Jawa Barat",
    },
    "balai pengelolaan hutan lestari wilayah viii": {
        "kantor": "BPHL Wilayah VIII Surabaya",
        "alamat": "Jl. Delta Mandala I No. 7, Semambung, Kec. Gedangan, Kab. Sidoarjo / Surabaya, Jawa Timur (Wil. Kerja Jatim, Jateng, DIY)",
        "kota": "Surabaya / Sidoarjo",
        "prov": "Jawa Timur",
    },
    "balai pengelolaan hutan lestari wilayah ix": {
        "kantor": "BPHL Wilayah IX (Bali & Nusa Tenggara)",
        "alamat": "Jl. Dharma Bakti No. 7, Desa Langko, Kec. Lingsar, Kab. Lombok Barat, Nusa Tenggara Barat 83371",
        "kota": "Kab. Lombok Barat",
        "prov": "Nusa Tenggara Barat",
    },
    "balai pengelolaan hutan lestari wilayah x": {
        "kantor": "BPHL Wilayah X Pontianak",
        "alamat": "Jl. Jenderal Ahmad Yani No. 121, Kota Pontianak, Kalimantan Barat 78124",
        "kota": "Kota Pontianak",
        "prov": "Kalimantan Barat",
    },
    "balai pengelolaan hutan lestari wilayah xi": {
        "kantor": "BPHL Wilayah XI Banjarbaru",
        "alamat": "Jl. Ir. Pangeran M. Noor, Kel. Sungai Besar, Banjarbaru Utara, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai pengelolaan hutan lestari wilayah xii": {
        "kantor": "BPHL Wilayah XII Palangka Raya",
        "alamat": "Jl. R.T.A. Milono Km. 5,5, Kota Palangka Raya, Kalimantan Tengah",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai pengelolaan hutan lestari wilayah xiii": {
        "kantor": "BPHL Wilayah XIII Samarinda",
        "alamat": "Jl. Rapak Indah No. 99, Karang Asam Ulu, Kec. Sungai Kunjang, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "balai pengelolaan hutan lestari wilayah xiv": {
        "kantor": "BPHL Wilayah XIV Ambon",
        "alamat": "Gedung Pamahanu Ewang Lt. 3, Jl. Kebun Cengkeh, Batu Merah, Kec. Sirimau, Kota Ambon, Maluku 97128",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "balai pengelolaan hutan lestari wilayah xv": {
        "kantor": "BPHL Wilayah XV Makassar",
        "alamat": "Tamalanrea Indah, Kec. Tamalanrea, Kota Makassar, Sulawesi Selatan",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai pengelolaan hutan lestari wilayah xvi": {
        "kantor": "BPHL Wilayah XVI Palu",
        "alamat": "Jl. Prof. Moh. Yamin No. 51, Kota Palu, Sulawesi Tengah",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "balai pengelolaan hutan lestari wilayah xvii": {
        "kantor": "BPHL Wilayah XVII Jayapura",
        "alamat": "Jl. Raya Abepura - Kotaraja, Kota Jayapura, Papua 99226",
        "kota": "Kota Jayapura",
        "prov": "Papua",
    },
    "balai pengelolaan hutan lestari wilayah xviii": {
        "kantor": "BPHL Wilayah XVIII Manokwari",
        "alamat": "Jl. Drs. Esau Sesa, Sowi, Kab. Manokwari, Papua Barat",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    # --- Balai P2SDM Wilayah I - VII (Permenhut No. 9 Tahun 2025) ---
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah i": {
        "kantor": "Balai P2SDM Wilayah I Pematangsiantar",
        "alamat": "Jl. Bali No. 12, Kel. Bane, Kec. Siantar Utara, Kota Pematangsiantar, Sumatera Utara 21142",
        "kota": "Kota Pematangsiantar",
        "prov": "Sumatera Utara",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah ii": {
        "kantor": "Balai P2SDM Wilayah II Pekanbaru",
        "alamat": "Jl. H.R. Soebrantas Km. 8,5, Kota Pekanbaru, Riau 28294",
        "kota": "Kota Pekanbaru",
        "prov": "Riau",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah iii": {
        "kantor": "Balai P2SDM Wilayah III Bogor (Rumpin)",
        "alamat": "Jl. Prada Samlawi, Kec. Rumpin, Kab. Bogor, Jawa Barat",
        "kota": "Kab. Bogor",
        "prov": "Jawa Barat",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah iv": {
        "kantor": "Balai P2SDM Wilayah IV Kadipaten",
        "alamat": "Jl. Raya Timur Sawala, Desa Cipaku, Kec. Kadipaten, Kab. Majalengka, Jawa Barat 45452",
        "kota": "Kab. Majalengka",
        "prov": "Jawa Barat",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah v": {
        "kantor": "Balai P2SDM Wilayah V Samarinda",
        "alamat": "Jl. P. Untung Suropati, Kec. Sungai Kunjang, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah vi": {
        "kantor": "Balai P2SDM Wilayah VI Makassar",
        "alamat": "Jl. Perintis Kemerdekaan Km. 17,5, Kota Makassar, Sulawesi Selatan",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai penyuluhan dan pengembangan sumber daya manusia wilayah vii": {
        "kantor": "Balai P2SDM Wilayah VII Kupang",
        "alamat": "Jl. Alfons Nisnoni No. 9, Kota Kupang, Nusa Tenggara Timur 85001",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    # --- BPTH Wilayah I - III (3) ---
    "balai perbenihan tanaman hutan wilayah i": {
        "kantor": "BPTH Wilayah I Palembang",
        "alamat": "Jl. Kol. H. Burlian Km. 6,5 (Punti Kayu), Srijaya, Kec. Alang-Alang Lebar, Kota Palembang, Sumatera Selatan",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai perbenihan tanaman hutan wilayah ii": {
        "kantor": "BPTH Wilayah II Makassar",
        "alamat": "Jl. Perintis Kemerdekaan Km. 17,5, Sudiang, Kota Makassar, Sulawesi Selatan",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "balai perbenihan tanaman hutan wilayah iii": {
        "kantor": "BPTH Wilayah III Yogyakarta",
        "alamat": "Jl. Palagan Tentara Pelajar Km. 15, Purwobinangun, Kec. Pakem, Kab. Sleman, DI Yogyakarta 55582",
        "kota": "Kab. Sleman",
        "prov": "DI Yogyakarta",
    },
    # --- Balai Perhutanan Sosial (13) ---
    "balai perhutanan sosial ambon": {
        "kantor": "Balai Perhutanan Sosial Ambon",
        "alamat": "Gedung Pamahanu Ewang Lt. 1, Jl. Kebun Cengkeh, Kota Ambon, Maluku",
        "kota": "Kota Ambon",
        "prov": "Maluku",
    },
    "balai perhutanan sosial banjarbaru": {
        "kantor": "Balai Perhutanan Sosial Banjarbaru",
        "alamat": "Jl. Ir. P.M. Noor No. 45, Kel. Sungai Ulin, Kec. Banjarbaru Utara, Kota Banjarbaru, Kalimantan Selatan 70714",
        "kota": "Kota Banjarbaru",
        "prov": "Kalimantan Selatan",
    },
    "balai perhutanan sosial bogor": {
        "kantor": "Balai Perhutanan Sosial Bogor",
        "alamat": "Jl. Pakuan Utara, Ciheuleut, Kel. Tegallega, Kec. Bogor Tengah, Kota Bogor, Jawa Barat 16127",
        "kota": "Kota Bogor",
        "prov": "Jawa Barat",
    },
    "balai perhutanan sosial denpasar": {
        "kantor": "Balai Perhutanan Sosial Denpasar",
        "alamat": "Jl. By Pass Ngurah Rai - Tuban, Kec. Kuta, Kab. Badung, Bali 80361",
        "kota": "Kab. Badung",
        "prov": "Bali",
    },
    "balai perhutanan sosial gowa": {
        "kantor": "Balai Perhutanan Sosial Gowa",
        "alamat": "Jl. Poros Malino Km. 30, Desa Bili-Bili, Kec. Bontomarannu, Kab. Gowa, Sulawesi Selatan 92171",
        "kota": "Kab. Gowa",
        "prov": "Sulawesi Selatan",
    },
    "balai perhutanan sosial kampar": {
        "kantor": "Balai Perhutanan Sosial Kampar",
        "alamat": "Jl. Raya Bangkinang - Kuok Km. 9, Kab. Kampar, Riau 28401",
        "kota": "Kab. Kampar",
        "prov": "Riau",
    },
    "balai perhutanan sosial kupang": {
        "kantor": "Balai Perhutanan Sosial Kupang",
        "alamat": "Jl. Alfons Nisnoni No. 7B, Kel. Airnona, Kec. Kota Raja, Kota Kupang, Nusa Tenggara Timur",
        "kota": "Kota Kupang",
        "prov": "Nusa Tenggara Timur",
    },
    "balai perhutanan sosial kutai kertanegara": {
        "kantor": "Balai Perhutanan Sosial Kutai Kartanegara",
        "alamat": "Jl. Soekarno-Hatta Km. 38 RT. 09, Kel. Sungai Merdeka, Kec. Samboja Barat, Kab. Kutai Kartanegara, Kalimantan Timur",
        "kota": "Kab. Kutai Kartanegara",
        "prov": "Kalimantan Timur",
    },
    "balai perhutanan sosial manado": {
        "kantor": "Balai Perhutanan Sosial Manado",
        "alamat": "Jl. Raya Adipura, Kel. Kima Atas, Kec. Mapanget, Kota Manado, Sulawesi Utara",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai perhutanan sosial manokwari": {
        "kantor": "Balai Perhutanan Sosial Manokwari",
        "alamat": "Jl. Inamberi, Susweni, Kab. Manokwari, Papua Barat 98313",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    "balai perhutanan sosial medan": {
        "kantor": "Balai Perhutanan Sosial Medan",
        "alamat": "Jl. STM Atas No. 99, Kel. Sukamaju, Kec. Medan Johor, Kota Medan, Sumatera Utara 20146",
        "kota": "Kota Medan",
        "prov": "Sumatera Utara",
    },
    "balai perhutanan sosial palembang": {
        "kantor": "Balai Perhutanan Sosial Palembang",
        "alamat": "Komplek Kehutanan Punti Kayu, Jl. Kol. H. Burlian Km. 6,5, Alang-Alang Lebar, Kota Palembang, Sumatera Selatan 30153",
        "kota": "Kota Palembang",
        "prov": "Sumatera Selatan",
    },
    "balai perhutanan sosial yogyakarta": {
        "kantor": "Balai Perhutanan Sosial Yogyakarta",
        "alamat": "Jl. Boyong No. 9, Kaliurang, Hargobinangun, Kec. Pakem, Kab. Sleman, DI Yogyakarta 55582",
        "kota": "Kab. Sleman",
        "prov": "DI Yogyakarta",
    },
    # --- SMKKN (2) ---
    "sekolah menengah kejuruan kehutanan negeri makassar": {
        "kantor": "SMK Kehutanan Negeri Makassar",
        "alamat": "Jl. Perintis Kemerdekaan Km. 17,5, Kel. Pai, Kec. Biringkanaya, Kota Makassar, Sulawesi Selatan 90243",
        "kota": "Kota Makassar",
        "prov": "Sulawesi Selatan",
    },
    "sekolah menengah kejuruan kehutanan negeri samarinda": {
        "kantor": "SMK Kehutanan Negeri Samarinda",
        "alamat": "Jl. P. Untung Surapati, Karang Asam Ulu, Kec. Sungai Kunjang, Kota Samarinda, Kalimantan Timur 75126",
        "kota": "Kota Samarinda",
        "prov": "Kalimantan Timur",
    },
    # --- BBTN (8) ---
    "balai besar taman nasional betung kerihun dan danau sentarum": {
        "kantor": "BBTN Betung Kerihun & Danau Sentarum",
        "alamat": "Jl. Banin No. 6, Kel. Kedamin Hilir, Kec. Putussibau Selatan, Kab. Kapuas Hulu, Kalimantan Barat 78714",
        "kota": "Kab. Kapuas Hulu",
        "prov": "Kalimantan Barat",
    },
    "balai besar taman nasional bromo tengger semeru": {
        "kantor": "BBTN Bromo Tengger Semeru",
        "alamat": "Jl. Raden Intan No. 6, Polowijen, Kec. Blimbing, Kota Malang, Jawa Timur 65125",
        "kota": "Kota Malang",
        "prov": "Jawa Timur",
    },
    "balai besar taman nasional bukit barisan selatan": {
        "kantor": "BBTN Bukit Barisan Selatan",
        "alamat": "Jl. Ir. H. Juanda No. 19, Terbaya, Kec. Kota Agung, Kab. Tanggamus, Lampung 35384",
        "kota": "Kab. Tanggamus",
        "prov": "Lampung",
    },
    "balai besar taman nasional gunung gede pangrango": {
        "kantor": "BBTN Gunung Gede Pangrango",
        "alamat": "Jl. Raya Cibodas, Cipanas, Kab. Cianjur, Jawa Barat 43253",
        "kota": "Kab. Cianjur",
        "prov": "Jawa Barat",
    },
    "balai besar taman nasional gunung leuser": {
        "kantor": "BBTN Gunung Leuser",
        "alamat": "Komplek Kantor Kehutanan, Jl. Cut Nyak Dhien Km. 1,2, Emperom, Kec. Jaya Baru, Kota Banda Aceh, Aceh 23236",
        "kota": "Kota Banda Aceh",
        "prov": "Aceh",
    },
    "balai besar taman nasional kerinci seblat": {
        "kantor": "BBTN Kerinci Seblat",
        "alamat": "Jl. Basuki Rachmat No. 11, Kota Sungai Penuh, Jambi 37101",
        "kota": "Kota Sungai Penuh",
        "prov": "Jambi",
    },
    "balai besar taman nasional lore lindu": {
        "kantor": "BBTN Lore Lindu",
        "alamat": "Jl. Prof. Moh. Yamin No. 53, Tatura Utara, Palu Selatan, Kota Palu, Sulawesi Tengah 94111",
        "kota": "Kota Palu",
        "prov": "Sulawesi Tengah",
    },
    "balai besar taman nasional teluk cendrawasih": {
        "kantor": "BBTN Teluk Cenderawasih",
        "alamat": "Jl. Drs. Esau Sesa, Sowi Gunung, Kab. Manokwari, Papua Barat",
        "kota": "Kab. Manokwari",
        "prov": "Papua Barat",
    },
    # --- BTN (40) ---
    "balai taman nasional aketajawe lolobata": {
        "kantor": "BTN Aketajawe Lolobata",
        "alamat": "Sofifi, Kec. Oba Utara, Kota Tidore Kepulauan (dan Resort Binagara, Wasile Selatan), Maluku Utara",
        "kota": "Kota Tidore Kepulauan",
        "prov": "Maluku Utara",
    },
    "balai taman nasional alas purwo": {
        "kantor": "BTN Alas Purwo",
        "alamat": "Jl. Brawijaya No. 20, Kab. Banyuwangi, Jawa Timur 68417",
        "kota": "Kab. Banyuwangi",
        "prov": "Jawa Timur",
    },
    "balai taman nasional bali barat": {
        "kantor": "BTN Bali Barat",
        "alamat": "Jl. Raya Cekik - Gilimanuk, Kab. Jembrana, Bali 82253",
        "kota": "Kab. Jembrana",
        "prov": "Bali",
    },
    "balai taman nasional baluran": {
        "kantor": "BTN Baluran",
        "alamat": "Jl. Raya Banyuwangi - Situbondo Km. 35, Kec. Banyuputih, Kab. Situbondo, Jawa Timur 68374",
        "kota": "Kab. Situbondo",
        "prov": "Jawa Timur",
    },
    "balai taman nasional bantimurung bulusaraung": {
        "kantor": "BTN Bantimurung Bulusaraung",
        "alamat": "Jl. Poros Maros - Bone Km. 12, Bantimurung, Kab. Maros, Sulawesi Selatan 90561",
        "kota": "Kab. Maros",
        "prov": "Sulawesi Selatan",
    },
    "balai taman nasional batang gadis": {
        "kantor": "BTN Batang Gadis",
        "alamat": "Jl. Willem Iskandar, Kel. Pidoli Dolok, Panyabungan, Kab. Mandailing Natal, Sumatera Utara",
        "kota": "Kab. Mandailing Natal",
        "prov": "Sumatera Utara",
    },
    "balai taman nasional berbak dan sembilang": {
        "kantor": "BTN Berbak dan Sembilang",
        "alamat": "Jl. Yos Sudarso Km. 4, Sejinjang, Jambi Timur, Kota Jambi, Jambi",
        "kota": "Kota Jambi",
        "prov": "Jambi",
    },
    "balai taman nasional bogani nani wartabone": {
        "kantor": "BTN Bogani Nani Wartabone",
        "alamat": "Jl. Raya AKD, Kel. Mongkonai Barat, Kec. Kotamobagu Barat, Kota Kotamobagu, Sulawesi Utara 95716",
        "kota": "Kota Kotamobagu",
        "prov": "Sulawesi Utara",
    },
    "balai taman nasional bukit baka bukit raya": {
        "kantor": "BTN Bukit Baka Bukit Raya",
        "alamat": "Jl. Dr. Wahidin Sudirohusodo No. 75, Kab. Sintang, Kalimantan Barat",
        "kota": "Kab. Sintang",
        "prov": "Kalimantan Barat",
    },
    "balai taman nasional bukit dua belas": {
        "kantor": "BTN Bukit Duabelas",
        "alamat": "Jl. Lintas Sumatera (Sarolangun-Bangko Km. 4), Bernai, Kec. Sarolangun, Kab. Sarolangun, Jambi 37481",
        "kota": "Kab. Sarolangun",
        "prov": "Jambi",
    },
    "balai taman nasional bukit tiga puluh": {
        "kantor": "BTN Bukit Tigapuluh",
        "alamat": "Jl. Lintas Timur Km. 3, Rengat Barat, Kab. Indragiri Hulu, Riau 29355",
        "kota": "Kab. Indragiri Hulu",
        "prov": "Riau",
    },
    "balai taman nasional bunaken": {
        "kantor": "BTN Bunaken",
        "alamat": "Jl. Raya Molas, Kota Manado, Sulawesi Utara 95242",
        "kota": "Kota Manado",
        "prov": "Sulawesi Utara",
    },
    "balai taman nasional gunung ciremai": {
        "kantor": "BTN Gunung Ciremai",
        "alamat": "Jl. Raya Kuningan - Cirebon Km. 9 No. 1, Manislor, Jalaksana, Kab. Kuningan, Jawa Barat 45554",
        "kota": "Kab. Kuningan",
        "prov": "Jawa Barat",
    },
    "balai taman nasional gunung halimun-salak": {
        "kantor": "BTN Gunung Halimun Salak",
        "alamat": "Jl. Raya Cipanas, Kec. Kabandungan, Parungkuda, Kab. Sukabumi, Jawa Barat 43368",
        "kota": "Kab. Sukabumi",
        "prov": "Jawa Barat",
    },
    "balai taman nasional gunung merapi": {
        "kantor": "BTN Gunung Merapi",
        "alamat": "Jl. Kaliurang Km. 22,6, Hargobinangun, Kec. Pakem, Kab. Sleman, DI Yogyakarta 55582",
        "kota": "Kab. Sleman",
        "prov": "DI Yogyakarta",
    },
    "balai taman nasional gunung merbabu": {
        "kantor": "BTN Gunung Merbabu",
        "alamat": "Jl. Merbabu No. 136, Kab. Boyolali, Jawa Tengah 57316",
        "kota": "Kab. Boyolali",
        "prov": "Jawa Tengah",
    },
    "balai taman nasional gunung palung": {
        "kantor": "BTN Gunung Palung",
        "alamat": "Jl. Gajah Mada, Kalinilam, Kab. Ketapang, Kalimantan Barat 78813",
        "kota": "Kab. Ketapang",
        "prov": "Kalimantan Barat",
    },
    "balai taman nasional gunung rinjani": {
        "kantor": "BTN Gunung Rinjani",
        "alamat": "Jl. Dr. Soedjono, Lingkar Selatan, Jempong Baru, Kec. Sekarbela, Kota Mataram, Nusa Tenggara Barat 83361",
        "kota": "Kota Mataram",
        "prov": "Nusa Tenggara Barat",
    },
    "balai taman nasional karimunjawa": {
        "kantor": "BTN Karimunjawa",
        "alamat": "Jl. Sinar Waluyo Raya No. 248, Ketileng, Kota Semarang, Jawa Tengah 50273 (kawasan kerja: Kep. Karimunjawa, Jepara)",
        "kota": "Kota Semarang",
        "prov": "Jawa Tengah",
    },
    "balai taman nasional kayan mentarang": {
        "kantor": "BTN Kayan Mentarang",
        "alamat": "Jl. Pusat Pemerintahan Pemda Malinau, Tanjung Belimbing, Kab. Malinau, Kalimantan Utara 77554",
        "kota": "Kab. Malinau",
        "prov": "Kalimantan Utara",
    },
    "balai taman nasional kelimutu": {
        "kantor": "BTN Kelimutu",
        "alamat": "Jl. El Tari No. 16, Kab. Ende, Nusa Tenggara Timur",
        "kota": "Kab. Ende",
        "prov": "Nusa Tenggara Timur",
    },
    "balai taman nasional kepulauan seribu": {
        "kantor": "BTN Kepulauan Seribu",
        "alamat": "Pulau Pramuka, Kel. Pulau Panggang, Kec. Kepulauan Seribu Utara, Kab. Adm. Kepulauan Seribu, DKI Jakarta",
        "kota": "Kepulauan Seribu",
        "prov": "DKI Jakarta",
    },
    "balai taman nasional kepulauan togean": {
        "kantor": "BTN Kepulauan Togean",
        "alamat": "Kel. Uentanaga Atas, Kec. Ratolindo, Kab. Tojo Una-Una, Sulawesi Tengah 94683",
        "kota": "Kab. Tojo Una-Una",
        "prov": "Sulawesi Tengah",
    },
    "balai taman nasional komodo": {
        "kantor": "BTN Komodo",
        "alamat": "Jl. Kasimo, Labuan Bajo, Kec. Komodo, Kab. Manggarai Barat, Nusa Tenggara Timur 86754",
        "kota": "Kab. Manggarai Barat",
        "prov": "Nusa Tenggara Timur",
    },
    "balai taman nasional kutai": {
        "kantor": "BTN Kutai",
        "alamat": "Jl. Awang Long No. 33, Kel. Bontang Baru, Kec. Bontang Utara, Kota Bontang, Kalimantan Timur 75313",
        "kota": "Kota Bontang",
        "prov": "Kalimantan Timur",
    },
    "balai taman nasional lorentz": {
        "kantor": "BTN Lorentz",
        "alamat": "Jl. SD Percobaan, Kel. Hom-Hom, Distrik Hubikiak, Wamena, Kab. Jayawijaya, Papua Pegunungan",
        "kota": "Kab. Jayawijaya",
        "prov": "Papua Pegunungan",
    },
    "balai taman nasional manupeu tanah daru dan laiwangi wanggameti": {
        "kantor": "BTN Matalawa (Manupeu Tanah Daru & Laiwangi Wanggameti)",
        "alamat": "Jl. Adam Malik Km. 5, Kel. Kambajawa, Kec. Kota Waingapu, Kab. Sumba Timur, Nusa Tenggara Timur 87112",
        "kota": "Kab. Sumba Timur",
        "prov": "Nusa Tenggara Timur",
    },
    "balai taman nasional manusela": {
        "kantor": "BTN Manusela",
        "alamat": "Jl. Imam Bonjol No. 27A, Masohi, Kab. Maluku Tengah, Maluku 97511",
        "kota": "Kab. Maluku Tengah",
        "prov": "Maluku",
    },
    "balai taman nasional meru betiri": {
        "kantor": "BTN Meru Betiri",
        "alamat": "Jl. Sriwijaya No. 53, Kab. Jember, Jawa Timur 68123",
        "kota": "Kab. Jember",
        "prov": "Jawa Timur",
    },
    "balai taman nasional rawa aopa watumohai": {
        "kantor": "BTN Rawa Aopa Watumohai",
        "alamat": "Desa Tatangge, Kec. Tinanggea, Kab. Konawe Selatan, Sulawesi Tenggara 93885",
        "kota": "Kab. Konawe Selatan",
        "prov": "Sulawesi Tenggara",
    },
    "balai taman nasional sebangau": {
        "kantor": "BTN Sebangau",
        "alamat": "Jl. Mahir Mahar Km. 1,2, Kota Palangka Raya, Kalimantan Tengah 73111",
        "kota": "Kota Palangka Raya",
        "prov": "Kalimantan Tengah",
    },
    "balai taman nasional siberut": {
        "kantor": "BTN Siberut",
        "alamat": "Gedung Eks Kanwil Kehutanan Sumbar Lt. 3, Jl. Khatib Sulaiman No. 46, Kota Padang, Sumatera Barat 25137",
        "kota": "Kota Padang",
        "prov": "Sumatera Barat",
    },
    "balai taman nasional taka bone rate": {
        "kantor": "BTN Taka Bonerate",
        "alamat": "Jl. S. Parman, Benteng Selatan, Kec. Benteng, Kab. Kepulauan Selayar, Sulawesi Selatan 92811",
        "kota": "Kab. Kepulauan Selayar",
        "prov": "Sulawesi Selatan",
    },
    "balai taman nasional tambora": {
        "kantor": "BTN Tambora",
        "alamat": "Jl. Syech Muhammad No. 5, Kel. Dorotangga, Kec. Dompu, Kab. Dompu, Nusa Tenggara Barat 84212",
        "kota": "Kab. Dompu",
        "prov": "Nusa Tenggara Barat",
    },
    "balai taman nasional tanjung puting": {
        "kantor": "BTN Tanjung Puting",
        "alamat": "Jl. H.M. Rafi'i Km. 2 No. 90, Pangkalan Bun, Kab. Kotawaringin Barat, Kalimantan Tengah 74151",
        "kota": "Kab. Kotawaringin Barat",
        "prov": "Kalimantan Tengah",
    },
    "balai taman nasional tesso nilo": {
        "kantor": "BTN Tesso Nilo",
        "alamat": "Jl. Langgam Km. 4, Pangkalan Kerinci Barat, Kab. Pelalawan, Riau 28300",
        "kota": "Kab. Pelalawan",
        "prov": "Riau",
    },
    "balai taman nasional ujung kulon": {
        "kantor": "BTN Ujung Kulon",
        "alamat": "Jl. Raya Perintis Kemerdekaan No. 51, Kalanganyar, Kec. Labuan, Kab. Pandeglang, Banten 42264",
        "kota": "Kab. Pandeglang",
        "prov": "Banten",
    },
    "balai taman nasional wakatobi": {
        "kantor": "BTN Wakatobi",
        "alamat": "Jl. Murhum No. 47, Nganganaumala, Kec. Murhum, Kota Baubau, Sulawesi Tenggara 93717",
        "kota": "Kota Baubau",
        "prov": "Sulawesi Tenggara",
    },
    "balai taman nasional wasur": {
        "kantor": "BTN Wasur",
        "alamat": "Jl. Garuda Leproseri No. 3, Rimba Jaya, Kec. Merauke, Kab. Merauke, Papua Selatan 99611",
        "kota": "Kab. Merauke",
        "prov": "Papua Selatan",
    },
    "balai taman nasional way kambas": {
        "kantor": "BTN Way Kambas",
        "alamat": "Jl. Lintas Timur, Labuhan Ratu, Kec. Labuhan Ratu, Kab. Lampung Timur, Lampung 34196",
        "kota": "Kab. Lampung Timur",
        "prov": "Lampung",
    },
}

KEMENSOS_WILAYAH: dict[str, dict[str, str]] = {
    "wilayah i": {
        "kantor": "Pusdiklatbangprof Kesos Kemensos — Penempatan Wilayah I (Sumatera)",
        "alamat": "Koordinasi Pusat: Jl. Salemba Raya No. 28, Senen, Jakarta Pusat 10430 (Penempatan Sekolah Rakyat Wilayah I: Regional Sumatera)",
        "kota": "Regional Sumatera",
        "prov": "Regional Sumatera (Kemensos)",
    },
    "wilayah ii": {
        "kantor": "Pusdiklatbangprof Kesos Kemensos — Penempatan Wilayah II (Jawa, Bali, NTB)",
        "alamat": "Koordinasi Pusat: Jl. Salemba Raya No. 28, Senen, Jakarta Pusat 10430 (Penempatan Sekolah Rakyat Wilayah II: Jawa, Bali, NTB, DIY, DKI Jakarta)",
        "kota": "Regional Jawa–Bali–NTB",
        "prov": "Regional Jawa–Bali–NTB (Kemensos)",
    },
    "wilayah iii": {
        "kantor": "Pusdiklatbangprof Kesos Kemensos — Penempatan Wilayah III (Kalimantan & Sulawesi)",
        "alamat": "Koordinasi Pusat: Jl. Salemba Raya No. 28, Senen, Jakarta Pusat 10430 (Penempatan Sekolah Rakyat Wilayah III: Kalimantan & Sulawesi)",
        "kota": "Regional Kalimantan–Sulawesi",
        "prov": "Regional Kalimantan–Sulawesi (Kemensos)",
    },
    "wilayah iv": {
        "kantor": "Pusdiklatbangprof Kesos Kemensos — Penempatan Wilayah IV (Maluku, NTT, Papua)",
        "alamat": "Koordinasi Pusat: Jl. Salemba Raya No. 28, Senen, Jakarta Pusat 10430 (Penempatan Sekolah Rakyat Wilayah IV: Maluku, NTT, Papua)",
        "kota": "Regional Maluku–NTT–Papua",
        "prov": "Regional Maluku–NTT–Papua (Kemensos)",
    },
}

BOGOR_PUSAT_KEYWORDS = (
    "pusat pengembangan hutan berkelanjutan",
    "pusat pengembangan mitigasi dan adaptasi bencana hidrometeorologi kehutanan",
    "pusat pengembangan sosial ekonomi masyarakat hutan",
)


def classify_jabatan(jabatan_kode: str | None) -> str:
    """Classify Jabatan Fungsional vs Jabatan Pelaksana from BKN jabatan_kode."""
    code = (jabatan_kode or "").strip().upper()
    if code.startswith("JF"):
        return "Jabatan Fungsional"
    if code.startswith("JP"):
        return "Jabatan Pelaksana"
    return "Lainnya"


def resolve_office_info(instansi: str | None, lokasi_formasi: str | None) -> dict[str, Any]:
    """
    Resolve office address, city, province, and whether placement is at a sub-unit
    (e.g., Seksi Wilayah / Bidang Wilayah) under a Balai induk.
    """
    ins = (instansi or "").strip()
    lok = (lokasi_formasi or "").strip()
    parts = [p.strip() for p in lok.split("|") if p.strip()]
    lok_lower = lok.lower()

    if ins.lower() == "kementerian pertanian":
        from kementan_addresses import resolve_kementan_office

        unit_name = parts[-1] if parts else ""
        induk_name = parts[1] if len(parts) >= 2 else ""
        info = resolve_kementan_office(unit_name, induk_name)
        if info.get("alamat"):
            return {**info, "sub_note": ""}

    from extra_agency_addresses import resolve_extra_agency_office

    extra_info = resolve_extra_agency_office(ins, lok)
    if extra_info:
        return extra_info

    if ins.lower() == "badan gizi nasional":
        return {**BADAN_GIZI_NASIONAL, "sub_note": ""}

    if ins.lower() == "kementerian sosial":
        for p in reversed(parts):
            key = p.lower()
            if key in KEMENSOS_WILAYAH:
                return {
                    **KEMENSOS_WILAYAH[key],
                    "sub_note": "Penempatan lapangan Sekolah Rakyat tersebar di wilayah regional sesuai SK penempatan Kemensos.",
                }

    # Check exact Satker/UPT match across all hierarchy segments
    for idx, p in enumerate(parts):
        key = p.lower()
        if key in SATKER_DIRECTORY:
            info = dict(SATKER_DIRECTORY[key])
            # Check if there is a deeper Seksi Wilayah / Bidang Wilayah under this Balai
            deeper = " | ".join(parts[idx + 1 :])
            deeper_l = deeper.lower()
            if any(k in deeper_l for k in ("seksi ", "bidang konservasi", "bidang pengelolaan", "wilayah ")):
                info["sub_note"] = (
                    "Alamat yang ditampilkan adalah Kantor Induk Balai. Lokasi kantor Seksi/Bidang Wilayah dapat berada di kabupaten/kota lain dalam wilayah kerja balai."
                )
            else:
                info["sub_note"] = ""
            return info

    # Check Bogor Pusdiklat SDM Kemenhut (Gunung Batu)
    if ins.lower() == "kementerian kehutanan" and "pusat pendidikan dan pelatihan sumber daya manusia" in lok_lower:
        return {
            "kantor": "Pusat Pendidikan dan Pelatihan SDM Kementerian Kehutanan (Gunung Batu)",
            "alamat": "Jl. Mayjen Ishak Juarsa No. 141, Gunungbatu, Kec. Bogor Barat, Kota Bogor, Jawa Barat 16118",
            "kota": "Kota Bogor",
            "prov": "Jawa Barat",
            "sub_note": "",
        }

    # Check Bogor Pusat Pengembangan (Kampus Gunung Batu)
    if any(kw in lok_lower for kw in BOGOR_PUSAT_KEYWORDS):
        return {**KAMPUS_GUNUNG_BATU_BOGOR, "sub_note": ""}

    # Remaining Kementerian Kehutanan central office units (Direktorat, Biro, Inspektorat, Sekretariat, Pusat Data/Kebijakan/Penyuluhan)
    if ins.lower() == "kementerian kehutanan":
        return {**KANTOR_PUSAT_KEMENHUT, "sub_note": ""}

    return {
        "kantor": ins or "-",
        "alamat": "Lihat pengumuman resmi instansi terkait",
        "kota": "-",
        "prov": "-",
        "sub_note": "",
    }
