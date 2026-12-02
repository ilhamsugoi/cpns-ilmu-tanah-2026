let xlsxExporterPromise = null;
function loadExporter() {
  if (!xlsxExporterPromise) {
    xlsxExporterPromise = import("./xlsx-export.js");
  }
  return xlsxExporterPromise;
}

const STORAGE_KEY = "cpns_ilmu_tanah_saved_v1";
const GUIDE_SEEN_KEY = "cpns_ilmu_tanah_guide_seen_v1";
const DOCS_KEY = "cpns_ilmu_tanah_docs_v1";
const THEME_KEY = "cpns_ilmu_tanah_theme_v1";
const DEFAULT_PAGE_SIZE = 20;

const CAT_META = {
  ilmu_tanah: {
    label: "S-1 Ilmu Tanah",
    shortLabel: "Langsung Cocok • S-1 Ilmu Tanah",
    badgeClass: "badge-green",
    bannerClass: "green",
    bannerText:
      "Formasi ini secara eksplisit mencantumkan S-1 ILMU TANAH pada daftar kualifikasi pendidikan resmi SSCASN.",
  },
  sdl: {
    label: "Sumber Daya Lahan",
    shortLabel: "Cek Linieritas • Sumber Daya Lahan",
    badgeClass: "badge-amber",
    bannerClass: "amber",
    bannerText:
      "Formasi ini mencantumkan S-1 Manajemen / Pengelolaan Sumber Daya Lahan (tanpa menulis S-1 Ilmu Tanah secara eksplisit). Pastikan cek pengumuman resmi instansi terkait linieritas ijazah Anda sebelum mendaftar.",
  },
  pertanian: {
    label: "Pertanian / Ilmu Pertanian",
    shortLabel: "Cek Linieritas • Pertanian",
    badgeClass: "badge-blue",
    bannerClass: "blue",
    bannerText:
      "Formasi ini mencantumkan S-1 Ilmu Pertanian / S-1 Pertanian. Pastikan cek pengumuman resmi instansi apakah prodi S-1 Ilmu Tanah diakui linier untuk formasi ini.",
  },
  s2: {
    label: "S-2 Ilmu Tanah & Pertanian",
    shortLabel: "Jenjang S-2 • Magister",
    badgeClass: "badge-teal",
    bannerClass: "teal",
    bannerText:
      "Formasi khusus lulusan S-2 (Magister) Ilmu Tanah, Sumber Daya Lahan Kering, atau S-2 Pertanian / Sains Pertanian. Cek daftar kualifikasi cocok di bawah untuk melihat apakah S-2 Ilmu Tanah tercantum eksplisit.",
  },
  pppk: {
    label: "PPPK • S-1 Semua Jurusan",
    shortLabel: "Bonus PPPK • S-1 Semua Jurusan",
    badgeClass: "badge-purple",
    bannerClass: "purple",
    bannerText:
      "Ini adalah formasi PPPK Teknis (bukan CPNS) yang terbuka untuk S-1 Semua Jurusan. Cek syarat khusus pengadaan PPPK di pengumuman instansi terkait.",
  },
};

const state = {
  meta: null,
  pools: null,
  items: [],
  filtered: [],
  cat: "all_cpns",
  query: "",
  provinsi: "",
  kelompok: "",
  instansi: "",
  jabatan: "",
  jenis: "",
  eselon: "",
  sort: "default",
  page: 1,
  pageSize: DEFAULT_PAGE_SIZE,
  selectedId: null,
  savedIds: new Set(),
  checkedDocs: new Set(),
  analysisTab: "jabatan",
  provSort: "count",
};

const $ = (id) => document.getElementById(id);

const fmtNum = (n) => new Intl.NumberFormat("id-ID").format(Number(n || 0));

const fmtRp = (min, max) => {
  if (!min && !max) return "-";
  const f = (v) => `Rp ${fmtNum(v)}`;
  if (min && max) return `${f(min)} – ${f(max)}`;
  return f(min || max);
};

const fmtAge = (min, max) => {
  if (min == null && max == null) return "-";
  if (min != null && max != null) return `${min} – ${max} tahun`;
  return `${min ?? max} tahun`;
};

const esc = (str) =>
  String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");

function getOffice(it) {
  return state.pools.office[it.oi] || { knt: "-", alm: "-", kot: "-", prv: "-" };
}

const JAWA_PROVS = new Set([
  "DKI Jakarta",
  "Banten",
  "Jawa Barat",
  "Jawa Tengah",
  "DI Yogyakarta",
  "Jawa Timur",
]);

function computeCompetition(it) {
  const eduAll = state.pools.edu[it.ei] || [];
  const isAllMajor = eduAll.some((e) => e.includes("SEMUA JURUSAN"));
  const eduCount = isAllMajor ? 999 : eduAll.length;
  const kuota = Math.max(1, Number(it.q || 1));
  const ratio = isAllMajor ? 999 : eduCount / kuota;

  let level = "medium";
  let label = "Menengah";
  let meterPct = 50;

  if (isAllMajor) {
    level = "very_high";
    label = "Sangat Ketat (Semua Jurusan)";
    meterPct = 96;
  } else if (ratio <= 5) {
    level = "very_low";
    label = "Sangat Longgar (Peluang Tinggi)";
    meterPct = Math.max(10, Math.min(22, Math.round((ratio / 5) * 22)));
  } else if (ratio <= 15) {
    level = "low";
    label = "Relatif Longgar";
    meterPct = 24 + Math.round(((ratio - 5) / 10) * 14);
  } else if (ratio <= 50) {
    level = "medium";
    label = "Menengah";
    meterPct = 40 + Math.round(((ratio - 15) / 35) * 24);
  } else if (ratio <= 120) {
    level = "high";
    label = "Ketat";
    meterPct = 66 + Math.round(((ratio - 50) / 70) * 20);
  } else {
    level = "very_high";
    label = "Sangat Ketat";
    meterPct = 94;
  }

  const ratioText = isAllMajor
    ? "Terbuka semua S-1/D-IV"
    : `${ratio < 10 ? ratio.toFixed(1).replace(".", ",") : Math.round(ratio)} jurusan / kursi`;

  const eduLabel = isAllMajor ? "Semua Jurusan (S-1/D-IV)" : `${fmtNum(eduCount)} jurusan`;

  return {
    isAllMajor,
    eduCount,
    eduLabel,
    ratio,
    ratioText,
    level,
    label,
    meterPct,
  };
}

function buildCompetitionTips(it, comp, off) {
  const tips = [];
  if (comp.isAllMajor) {
    tips.push(
      "Terbuka untuk seluruh lulusan S-1/D-IV dari semua prodi, sehingga jumlah pendaftar biasanya sangat besar meskipun kuota ratusan."
    );
  } else if (comp.eduCount >= 100) {
    tips.push(
      `Terdapat ${fmtNum(comp.eduCount)} prodi yang boleh melamar jabatan ini — persaingan lintas disiplin ilmu cenderung jauh lebih ketat.`
    );
  } else if (comp.eduCount <= 30) {
    tips.push(
      `Hanya ${fmtNum(comp.eduCount)} prodi yang eligible (termasuk paling sempit di dataset ini), sehingga kolam pesaing lebih terbatas.`
    );
  } else {
    tips.push(
      `${fmtNum(comp.eduCount)} prodi eligible memperebutkan ${fmtNum(it.q)} kursi (${comp.ratioText}).`
    );
  }

  if (it.jf && it.jf.toUpperCase() !== "UMUM") {
    tips.push(
      `Formasi khusus (${it.jf}) — hanya pelamar yang memenuhi kriteria khusus ini yang bisa mendaftar, sehingga rasio persaingan aktual biasanya lebih rendah daripada formasi UMUM.`
    );
  }

  if (off.prv && !JAWA_PROVS.has(off.prv) && !off.prv.startsWith("Regional")) {
    tips.push(
      `Penempatan di luar Pulau Jawa (${off.prv}) secara historis cenderung memiliki lebih sedikit pelamar dibanding kantor pusat Jakarta atau Pulau Jawa.`
    );
  } else if (off.prv === "DKI Jakarta") {
    tips.push(
      "Penempatan kantor pusat DKI Jakarta biasanya menjadi favorit pelamar dari seluruh Indonesia sehingga persaingan aktual bisa lebih tinggi."
    );
  }

  const reqs = state.pools.req[it.ri] || [];
  const hasOptCert = reqs.some((r) => !r.w && /sertifikat/i.test(r.n));
  if (hasOptCert) {
    tips.push(
      "Ada dokumen tambahan opsional berupa Sertifikat Kompetensi — jika memiliki sertifikat terkait, dapat menjadi nilai tambah."
    );
  }

  if (it.cat === "sdl" || it.cat === "pertanian") {
    tips.push(
      "Pastikan verifikasi linieritas ijazah S-1 Ilmu Tanah pada pengumuman resmi instansi sebelum mendaftar."
    );
  }

  return tips;
}

function getKjShort(kj) {
  if (kj === "Jabatan Fungsional") return "Fungsional";
  if (kj === "Jabatan Pelaksana") return "Pelaksana";
  return kj || "-";
}

function getKjBadgeClass(kj) {
  return kj === "Jabatan Fungsional" ? "badge-jf" : "badge-jp";
}

function getMapsUrl(it, office) {
  const q = `${office.knt} ${office.kot} ${office.prv}`.trim();
  return `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(q)}`;
}

function loadSaved() {
  try {
    const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
    if (Array.isArray(raw)) {
      state.savedIds = new Set(raw);
    }
  } catch {
    state.savedIds = new Set();
  }
}

function persistSaved() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...state.savedIds]));
  } catch {
    // ignore quota errors
  }
}

function docKeyOf(text) {
  return String(text || "")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim()
    .slice(0, 80);
}

function loadCheckedDocs() {
  try {
    const raw = JSON.parse(localStorage.getItem(DOCS_KEY) || "[]");
    if (Array.isArray(raw)) state.checkedDocs = new Set(raw);
  } catch {
    state.checkedDocs = new Set();
  }
}

function persistCheckedDocs() {
  try {
    localStorage.setItem(DOCS_KEY, JSON.stringify([...state.checkedDocs]));
  } catch {
    // ignore quota errors
  }
}

function applyTheme(theme) {
  const isDark = theme === "dark";
  document.documentElement.setAttribute("data-theme", isDark ? "dark" : "light");
  const moon = $("iconMoon");
  const sun = $("iconSun");
  if (moon && sun) {
    moon.toggleAttribute("hidden", isDark);
    sun.toggleAttribute("hidden", !isDark);
  }
}

function initTheme() {
  let saved = null;
  try {
    saved = localStorage.getItem(THEME_KEY);
  } catch {
    saved = null;
  }
  if (saved === "dark" || saved === "light") {
    applyTheme(saved);
  } else {
    applyTheme("dark");
  }
}

function toggleTheme() {
  const cur = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
  const next = cur === "dark" ? "light" : "dark";
  applyTheme(next);
  try {
    localStorage.setItem(THEME_KEY, next);
  } catch {
    // ignore
  }
}

function syncUrlWithSelected(id) {
  try {
    const url = new URL(window.location.href);
    if (id) {
      url.searchParams.set("id", id);
    } else {
      url.searchParams.delete("id");
    }
    window.history.replaceState(null, "", url.toString());
  } catch {
    // ignore
  }
}

let toastTimer = null;
function showToast(msg) {
  const el = $("toast");
  el.textContent = msg;
  el.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    el.hidden = true;
  }, 2600);
}

function getCategoryPool() {
  if (state.cat === "all_cpns") {
    return state.items.filter((it) => it.cat !== "pppk" && it.cat !== "s2");
  }
  if (state.cat === "saved") {
    return state.items.filter((it) => state.savedIds.has(it.id));
  }
  return state.items.filter((it) => it.cat === state.cat);
}

function populateDropdown(selectEl, values, placeholder, currentValue) {
  const unique = [...new Set(values.filter(Boolean))].sort((a, b) => a.localeCompare(b, "id"));
  const opts = [`<option value="">${esc(placeholder)}</option>`];
  for (const val of unique) {
    const sel = val === currentValue ? " selected" : "";
    opts.push(`<option value="${esc(val)}"${sel}>${esc(val)}</option>`);
  }
  selectEl.innerHTML = opts.join("");
  if (currentValue && !unique.includes(currentValue)) {
    selectEl.value = "";
    return "";
  }
  return currentValue;
}

function populateKelompokDropdown(selectEl, pool, currentValue) {
  const countJf = pool.filter((x) => x.kj === "Jabatan Fungsional").length;
  const countJp = pool.filter((x) => x.kj === "Jabatan Pelaksana").length;
  const items = [
    { val: "Jabatan Fungsional", count: countJf },
    { val: "Jabatan Pelaksana", count: countJp },
  ];
  const opts = [`<option value="">Semua Kelompok Jabatan</option>`];
  let validCurrent = "";
  for (const { val, count } of items) {
    const disabled = count === 0 ? " disabled" : "";
    const sel = val === currentValue && count > 0 ? " selected" : "";
    if (sel) validCurrent = val;
    opts.push(`<option value="${esc(val)}"${sel}${disabled}>${esc(val)} (${fmtNum(count)})</option>`);
  }
  selectEl.innerHTML = opts.join("");
  selectEl.value = validCurrent;
  return validCurrent;
}

function syncDropdownOptions() {
  const pool = getCategoryPool();
  state.provinsi = populateDropdown(
    $("filterProvinsi"),
    pool.map((x) => getOffice(x).prv),
    "Semua Provinsi",
    state.provinsi
  );
  state.kelompok = populateKelompokDropdown($("filterKelompok"), pool, state.kelompok);
  state.instansi = populateDropdown(
    $("filterInstansi"),
    pool.map((x) => x.ins),
    "Semua Instansi",
    state.instansi
  );
  const narrowed = pool.filter(
    (x) =>
      (!state.instansi || x.ins === state.instansi) &&
      (!state.kelompok || x.kj === state.kelompok)
  );
  state.jabatan = populateDropdown(
    $("filterJabatan"),
    narrowed.map((x) => x.jab),
    "Semua Jabatan",
    state.jabatan
  );
  state.jenis = populateDropdown(
    $("filterJenis"),
    narrowed.map((x) => x.jf),
    "Semua Jenis Formasi",
    state.jenis
  );
  state.eselon = populateDropdown(
    $("filterEselon"),
    narrowed.map((x) => x.e1),
    "Semua Unit Induk",
    state.eselon
  );
}

function applyFilters({ resetPage = true } = {}) {
  const pool = getCategoryPool();
  const q = state.query.trim().toLowerCase();
  const terms = q ? q.split(/\s+/).filter(Boolean) : [];

  let res = pool.filter((it) => {
    const off = getOffice(it);
    if (state.provinsi && off.prv !== state.provinsi) return false;
    if (state.kelompok && it.kj !== state.kelompok) return false;
    if (state.instansi && it.ins !== state.instansi) return false;
    if (state.jabatan && it.jab !== state.jabatan) return false;
    if (state.jenis && it.jf !== state.jenis) return false;
    if (state.eselon && it.e1 !== state.eselon) return false;
    if (terms.length > 0) {
      const hay = it._search;
      for (const t of terms) {
        if (!hay.includes(t)) return false;
      }
    }
    return true;
  });

  if (state.sort === "default") {
    const catRank = { ilmu_tanah: 1, sdl: 2, pertanian: 3, s2: 4, pppk: 5 };
    const jfRank = (jf) => ((jf || "").toUpperCase() === "UMUM" ? 0 : 1);
    const s2ExactRank = (it) =>
      it.cat === "s2" ? (it.m.some((m) => m.includes("ILMU TANAH")) ? 0 : 1) : 0;
    res = [...res].sort(
      (a, b) =>
        (catRank[a.cat] || 9) - (catRank[b.cat] || 9) ||
        s2ExactRank(a) - s2ExactRank(b) ||
        jfRank(a.jf) - jfRank(b.jf) ||
        a._comp.ratio - b._comp.ratio ||
        b.q - a.q ||
        a.jab.localeCompare(b.jab, "id")
    );
  } else if (state.sort === "peluang_best") {
    res = [...res].sort(
      (a, b) =>
        a._comp.ratio - b._comp.ratio ||
        a._comp.eduCount - b._comp.eduCount ||
        b.q - a.q
    );
  } else if (state.sort === "pesaing_asc") {
    res = [...res].sort(
      (a, b) => a._comp.eduCount - b._comp.eduCount || b.q - a.q
    );
  } else if (state.sort === "kuota_desc") {
    res = [...res].sort((a, b) => b.q - a.q || a.jab.localeCompare(b.jab, "id"));
  } else if (state.sort === "gaji_desc") {
    res = [...res].sort((a, b) => (b.gmax || 0) - (a.gmax || 0) || b.q - a.q);
  } else if (state.sort === "prov_asc") {
    res = [...res].sort(
      (a, b) =>
        getOffice(a).prv.localeCompare(getOffice(b).prv, "id") ||
        getOffice(a).kot.localeCompare(getOffice(b).kot, "id")
    );
  } else if (state.sort === "jabatan_asc") {
    res = [...res].sort((a, b) => a.jab.localeCompare(b.jab, "id") || a.lok.localeCompare(b.lok, "id"));
  } else if (state.sort === "lokasi_asc") {
    res = [...res].sort((a, b) => a.u.localeCompare(b.u, "id") || a.jab.localeCompare(b.jab, "id"));
  }

  state.filtered = res;
  const totalPages = Math.max(1, Math.ceil(res.length / state.pageSize));
  if (resetPage) {
    state.page = 1;
  } else if (state.page > totalPages) {
    state.page = totalPages;
  }

  if (state.selectedId && !res.some((x) => x.id === state.selectedId)) {
    state.selectedId = res[0]?.id ?? null;
  } else if (!state.selectedId && res.length > 0 && window.innerWidth > 1024) {
    state.selectedId = res[0].id;
  }

  renderStatus();
  renderList();
  renderDetail();
  syncChipsHighlight();
}

function renderStatsHeader() {
  const { meta } = state;
  const c = meta.counts;
  const q = meta.quotas;
  const cpnsCount = c.ilmu_tanah + c.sdl + c.pertanian;
  const cpnsQuota = q.ilmu_tanah + q.sdl + q.pertanian;
  const relatedCount = c.sdl + c.pertanian;
  const relatedQuota = q.sdl + q.pertanian;

  $("metaUpdated").textContent = meta.updated_at;
  $("footerUpdated").textContent = meta.updated_at;
  $("footerPortalCount").textContent = fmtNum(meta.total_portal);

  $("kpiTanah").textContent = fmtNum(c.ilmu_tanah);
  $("kpiTanahKuota").textContent = `${fmtNum(q.ilmu_tanah)} kuota kebutuhan`;

  $("kpiRelated").textContent = fmtNum(relatedCount);
  $("kpiRelatedKuota").textContent = `${fmtNum(relatedQuota)} kuota kebutuhan`;

  $("kpiTotalCpns").textContent = fmtNum(cpnsCount);
  $("kpiTotalCpnsKuota").textContent = `${fmtNum(cpnsQuota)} kuota kebutuhan`;

  $("kpiPppk").textContent = fmtNum(c.pppk);
  $("kpiPppkKuota").textContent = `${fmtNum(q.pppk)} kuota kebutuhan`;

  $("cntAllCpns").textContent = fmtNum(cpnsCount);
  $("cntTanah").textContent = fmtNum(c.ilmu_tanah);
  $("cntSdl").textContent = fmtNum(c.sdl);
  $("cntPertanian").textContent = fmtNum(c.pertanian);
  $("cntS2").textContent = fmtNum(c.s2 || 0);
  $("cntPppk").textContent = fmtNum(c.pppk);

  if ($("dlCntExact")) $("dlCntExact").textContent = fmtNum(c.ilmu_tanah);
  if ($("dlCntAllCpns")) $("dlCntAllCpns").textContent = fmtNum(cpnsCount);
  if ($("dlCntS2")) $("dlCntS2").textContent = fmtNum(c.s2 || 0);
  updateSavedBadges();
}

function updateSavedBadges() {
  const n = state.savedIds.size;
  $("cntSaved").textContent = fmtNum(n);
  $("compareCount").textContent = fmtNum(n);
  $("btnCompare").hidden = n < 2;
}

function renderStatus() {
  const count = state.filtered.length;
  const totalQuota = state.filtered.reduce((acc, it) => acc + (it.q || 0), 0);
  $("statusSummary").innerHTML = `Menampilkan <strong>${fmtNum(count)}</strong> formasi &bull; Total <strong>${fmtNum(totalQuota)}</strong> kuota kebutuhan`;
  $("btnExportXlsx").disabled = count === 0;
  $("btnExportCsv").disabled = count === 0;
}

function renderCardHtml(it) {
  const cm = CAT_META[it.cat];
  const off = getOffice(it);
  const comp = it._comp;
  const isSelected = it.id === state.selectedId;
  const isSaved = state.savedIds.has(it.id);
  const starFill = isSaved ? "currentColor" : "none";

  return `
    <article class="f-card ${isSelected ? "selected" : ""}" data-id="${esc(it.id)}" tabindex="0" role="button">
      <div class="f-card-top">
        <div class="badges-row">
          <span class="badge ${cm.badgeClass}">${esc(cm.label)}</span>
          <span class="badge ${getKjBadgeClass(it.kj)}">${esc(getKjShort(it.kj))}</span>
          <span class="badge badge-neutral">${esc(it.jf)}</span>
        </div>
        <button type="button" class="star-btn ${isSaved ? "saved" : ""}" data-save-id="${esc(it.id)}" aria-label="${isSaved ? "Hapus dari tersimpan" : "Simpan formasi"}" title="${isSaved ? "Tersimpan" : "Simpan untuk dibandingkan"}">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="${starFill}" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
        </button>
      </div>
      <h3 class="f-title">${esc(it.jab)}</h3>
      <div class="f-instansi">${esc(it.ins)}</div>
      <div class="f-addr">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
        <span>${esc(off.kot)} &bull; ${esc(off.prv)}</span>
      </div>
      <div class="f-loc">
        <span>${esc(it.u || it.lok)}</span>
      </div>
      <div class="comp-row">
        <span class="comp-pill comp-${comp.level}">Persaingan: ${esc(comp.label)}</span>
        <span class="comp-detail-text">${esc(comp.eduLabel)} &bull; ${esc(comp.ratioText)}</span>
      </div>
      <div class="f-meta">
        <span class="f-quota">${fmtNum(it.q)} kebutuhan</span>
        <span class="f-salary">${esc(fmtRp(it.gmin, it.gmax))}</span>
      </div>
    </article>
  `;
}

function buildPageNumbers(current, total) {
  if (total <= 7) {
    return Array.from({ length: total }, (_, i) => i + 1);
  }
  const pages = [1];
  const start = Math.max(2, current - 1);
  const end = Math.min(total - 1, current + 1);
  if (start > 2) pages.push("...");
  for (let p = start; p <= end; p++) pages.push(p);
  if (end < total - 1) pages.push("...");
  pages.push(total);
  return pages;
}

function renderList() {
  const listEl = $("formasiList");
  const wrapEl = $("paginationWrap");
  const controlsEl = $("paginationControls");
  const infoEl = $("paginationInfo");

  if (state.filtered.length === 0) {
    const isSavedTab = state.cat === "saved";
    listEl.innerHTML = `
      <div class="empty-state">
        <h3>${isSavedTab ? "Belum ada formasi tersimpan" : "Tidak ada formasi yang cocok"}</h3>
        <p>${
          isSavedTab
            ? "Klik ikon bintang (☆) pada kartu formasi untuk menyimpan dan membandingkan formasi incaran Anda."
            : "Coba ubah kata kunci pencarian atau reset filter untuk melihat formasi lainnya."
        }</p>
      </div>
    `;
    wrapEl.hidden = true;
    return;
  }

  const total = state.filtered.length;
  const totalPages = Math.max(1, Math.ceil(total / state.pageSize));
  if (state.page > totalPages) state.page = totalPages;
  if (state.page < 1) state.page = 1;

  const startIdx = (state.page - 1) * state.pageSize;
  const endIdx = Math.min(startIdx + state.pageSize, total);
  const slice = state.filtered.slice(startIdx, endIdx);
  listEl.innerHTML = slice.map(renderCardHtml).join("");

  wrapEl.hidden = false;
  infoEl.textContent = `Menampilkan ${fmtNum(startIdx + 1)}–${fmtNum(endIdx)} dari ${fmtNum(total)} formasi (Hal. ${fmtNum(state.page)}/${fmtNum(totalPages)})`;

  const nums = buildPageNumbers(state.page, totalPages);
  controlsEl.innerHTML = [
    `<button type="button" class="page-btn" data-page="${state.page - 1}" ${state.page <= 1 ? "disabled" : ""} aria-label="Halaman sebelumnya">‹ Prev</button>`,
    ...nums.map((p) =>
      p === "..."
        ? `<span class="page-ellipsis">…</span>`
        : `<button type="button" class="page-btn ${p === state.page ? "active" : ""}" data-page="${p}" ${p === state.page ? 'aria-current="page"' : ""}>${p}</button>`
    ),
    `<button type="button" class="page-btn" data-page="${state.page + 1}" ${state.page >= totalPages ? "disabled" : ""} aria-label="Halaman berikutnya">Next ›</button>`,
  ].join("");
}

function goToPage(newPage) {
  const totalPages = Math.max(1, Math.ceil(state.filtered.length / state.pageSize));
  const target = Math.max(1, Math.min(totalPages, Number(newPage)));
  if (target === state.page) return;
  state.page = target;
  renderList();
  const statusEl = document.querySelector(".status-bar");
  if (statusEl) {
    const top = statusEl.getBoundingClientRect().top + window.scrollY - 76;
    window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
  }
}

function buildDetailHtml(it) {
  if (!it) {
    return `
      <div class="empty-detail">
        <svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
        <h3>Pilih Formasi</h3>
        <p>Klik salah satu kartu formasi untuk melihat detail alamat kantor, status fungsional/pelaksana, kualifikasi pendidikan, estimasi gaji, dan persyaratan administrasi.</p>
      </div>
    `;
  }

  const cm = CAT_META[it.cat];
  const off = getOffice(it);
  const comp = it._comp;
  const tips = buildCompetitionTips(it, comp, off);
  const isSaved = state.savedIds.has(it.id);
  const eduAll = state.pools.edu[it.ei] || [];
  const jobdesc = state.pools.desc[it.di] || "-";
  const reqs = state.pools.req[it.ri] || [];
  const locParts = (it.lok || "").split("|").map((s) => s.trim()).filter(Boolean);

  return `
    <div class="detail-head">
      <div class="detail-head-top">
        <div class="badges-row">
          <span class="badge ${cm.badgeClass}">${esc(cm.shortLabel)}</span>
          <span class="badge ${getKjBadgeClass(it.kj)}">${esc(it.kj)}</span>
          <span class="badge badge-neutral">${esc(it.jp)}</span>
        </div>
      </div>
      <h2 class="detail-title">${esc(it.jab)}</h2>
      <p class="detail-instansi">${esc(it.ins)} &bull; Kode: <code>${esc(it.kd || "-")}</code></p>

      <div class="linier-banner ${cm.bannerClass}">${esc(cm.bannerText)}</div>

      <div class="detail-actions">
        <a href="https://daftar-sscasn.bkn.go.id/login" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
          Daftar di SSCASN
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        </a>
        <button type="button" class="btn ${isSaved ? "btn-amber" : "btn-outline"} btn-sm" data-detail-save="${esc(it.id)}">
          ${isSaved ? "★ Tersimpan" : "☆ Simpan Formasi"}
        </button>
        <button type="button" class="btn btn-outline btn-sm" data-detail-share="${esc(it.id)}">
          Salin Ringkasan (WA)
        </button>
      </div>
    </div>

    <div class="detail-body">
      <div class="stats-4">
        <div class="stat-box">
          <span>Jumlah Kebutuhan</span>
          <strong>${fmtNum(it.q)} orang</strong>
        </div>
        <div class="stat-box">
          <span>Kelompok Jabatan</span>
          <strong>${esc(it.kj)}</strong>
        </div>
        <div class="stat-box">
          <span>Jenis Formasi</span>
          <strong>${esc(it.jf)}</strong>
        </div>
        <div class="stat-box">
          <span>Rentang Usia</span>
          <strong>${esc(fmtAge(it.umin, it.umax))}</strong>
        </div>
      </div>

      <div class="stat-box">
        <span>Estimasi Penghasilan</span>
        <strong>${esc(fmtRp(it.gmin, it.gmax))}</strong>
      </div>

      <div class="detail-section">
        <h4>Analisis Persaingan Formasi Ini</h4>
        <div class="analysis-card">
          <div class="office-head">
            <span class="comp-pill comp-${comp.level}">Estimasi Persaingan: ${esc(comp.label)}</span>
            <span class="comp-detail-text">Berbasis jumlah jurusan &amp; kuota</span>
          </div>
          <div class="meter-track" aria-hidden="true">
            <div class="meter-fill meter-${comp.level}" style="width: ${comp.meterPct}%"></div>
          </div>
          <div class="analysis-metrics">
            <div class="analysis-metric">
              <span>Jurusan Pesaing</span>
              <strong>${esc(comp.eduLabel)}</strong>
            </div>
            <div class="analysis-metric">
              <span>Kuota Kursi</span>
              <strong>${fmtNum(it.q)} orang</strong>
            </div>
            <div class="analysis-metric">
              <span>Rasio Beban</span>
              <strong>${esc(comp.ratioText)}</strong>
            </div>
          </div>
          <ul class="analysis-tips">
            ${tips.map((t) => `<li>${esc(t)}</li>`).join("")}
          </ul>
        </div>
      </div>

      <div class="detail-section">
        <h4>Alamat Kantor</h4>
        <div class="office-box">
          <div class="office-head">
            <span class="office-name">${esc(off.knt)}</span>
            <span class="office-region">${esc(off.kot)}, ${esc(off.prv)}</span>
          </div>
          <p class="office-addr">${esc(off.alm)}</p>
          ${it.sn ? `<p class="office-note">${esc(it.sn)}</p>` : ""}
          <a href="${esc(getMapsUrl(it, off))}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm office-maps-link">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
            Buka di Google Maps
          </a>
        </div>
      </div>

      <div class="detail-section">
        <h4>Struktur Unit Penempatan</h4>
        <div class="loc-crumbs">
          ${locParts
            .map(
              (part, idx) =>
                `<div><span class="loc-step">${idx === 0 ? "Tingkat 1" : idx === 1 ? "Tingkat 2" : `Unit ${idx - 1}`}</span><span>${esc(part)}</span></div>`
            )
            .join("")}
        </div>
      </div>

      <div class="detail-section">
        <h4>Jurusan Cocok (${it.m.length})</h4>
        <div class="majors-wrap">
          ${it.m.map((m) => `<span class="major-tag">${esc(m)}</span>`).join("")}
        </div>
        ${
          eduAll.length > it.m.length
            ? `
          <button type="button" class="all-edu-toggle" data-toggle-edu data-count="${eduAll.length}">
            Lihat semua ${fmtNum(eduAll.length)} kualifikasi pendidikan di formasi ini ▾
          </button>
          <div class="all-edu-list" data-edu-box hidden>${esc(eduAll.join(" | "))}</div>
        `
            : ""
        }
      </div>

      <div class="detail-section">
        <h4>Deskripsi Pekerjaan</h4>
        <p class="jobdesc-text">${esc(jobdesc)}</p>
      </div>

      <div class="detail-section">
        <div class="req-header-row">
          <h4>Checklist Persyaratan Administrasi (${reqs.length} dokumen)</h4>
          <span class="req-progress">Siap ${reqs.filter((r) => state.checkedDocs.has(docKeyOf(r.n))).length}/${reqs.length}</span>
        </div>
        <ol class="req-list">
          ${reqs
            .map((r, idx) => {
              const dk = docKeyOf(r.n);
              const isDone = state.checkedDocs.has(dk);
              return `
            <li class="req-item ${isDone ? "checked" : ""}">
              <span class="req-num">${idx + 1}</span>
              <label class="req-check-label">
                <input type="checkbox" class="req-check" data-doc-key="${esc(dk)}" ${isDone ? "checked" : ""} />
                <div class="req-content">
                  <p>${esc(r.n)}</p>
                  <span class="req-tag ${r.w ? "wajib" : "opsional"}">
                    ${r.jf ? `Wajib (${esc(r.jf)})` : r.w ? "Wajib" : "Tambahan / Opsional"}
                  </span>
                </div>
              </label>
            </li>
          `;
            })
            .join("")}
        </ol>
      </div>

      <div class="detail-report-wrap">
        <button type="button" class="btn btn-ghost btn-sm" data-report-id="${esc(it.id)}">
          Ada kesalahan alamat/data? Laporkan formasi ini
        </button>
      </div>
    </div>
  `;
}

function renderDetail({ openMobile = false } = {}) {
  const item = state.items.find((x) => x.id === state.selectedId) || null;
  const html = buildDetailHtml(item);
  $("detailContainer").innerHTML = html;

  if (openMobile && item && window.innerWidth <= 1024) {
    $("mobileDetailContainer").innerHTML = html;
    $("mobileSheet").hidden = false;
    document.body.style.overflow = "hidden";
  } else if (!$("mobileSheet").hidden && item) {
    $("mobileDetailContainer").innerHTML = html;
  }
}

function closeMobileSheet() {
  $("mobileSheet").hidden = true;
  document.body.style.overflow = "";
}

function toggleSave(id) {
  if (state.savedIds.has(id)) {
    state.savedIds.delete(id);
    showToast("Dihapus dari daftar tersimpan");
  } else {
    state.savedIds.add(id);
    showToast("Disimpan! Simpan 2+ formasi untuk membandingkan.");
  }
  persistSaved();
  updateSavedBadges();
  if (state.cat === "saved") {
    syncDropdownOptions();
    applyFilters({ resetPage: false });
  } else {
    renderList();
    renderDetail();
  }
}

async function copyShareText(id) {
  const it = state.items.find((x) => x.id === id);
  if (!it) return;
  const cm = CAT_META[it.cat];
  const off = getOffice(it);
  const comp = it._comp;
  const directUrl = `${window.location.origin}${window.location.pathname}?id=${encodeURIComponent(it.id)}`;
  const text = [
    `*Formasi CASN 2026 (${cm.shortLabel})*`,
    `Jabatan: ${it.jab} (${it.kj})`,
    `Instansi: ${it.ins}`,
    `Unit: ${it.lok}`,
    `Kantor: ${off.knt}`,
    `Alamat: ${off.alm}`,
    `Jenis Formasi: ${it.jf} (${fmtNum(it.q)} kebutuhan)`,
    `Analisis Persaingan: ${comp.label} (${comp.eduLabel}, ${comp.ratioText})`,
    `Estimasi Gaji: ${fmtRp(it.gmin, it.gmax)}`,
    `Usia: ${fmtAge(it.umin, it.umax)}`,
    `Jurusan Cocok: ${it.m.join(", ")}`,
    `Lihat Detail Langsung: ${directUrl}`,
    `Portal Resmi SSCASN: https://sscasn.bkn.go.id/daftar-formasi`,
  ].join("\n");

  try {
    await navigator.clipboard.writeText(text);
    showToast("Ringkasan formasi disalin — siap tempel ke WhatsApp!");
  } catch {
    showToast("Gagal menyalin otomatis. Salin manual dari detail.");
  }
}

function buildExportRows(itemsList) {
  const headers = [
    "No",
    "Kategori_Linieritas",
    "Jurusan_Cocok",
    "Jenis_Pengadaan",
    "Instansi",
    "Kode_Jabatan",
    "Kelompok_Jabatan",
    "Nama_Jabatan",
    "Jenis_Formasi",
    "Jumlah_Kebutuhan",
    "Jumlah_Jurusan_Pesaing",
    "Rasio_Jurusan_Per_Kursi",
    "Estimasi_Persaingan",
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
    "Kualifikasi_Pendidikan_Lengkap",
    "Deskripsi_Pekerjaan",
    "Persyaratan_Administrasi",
  ];

  const colWidths = [
    6, 26, 32, 15, 24, 14, 20, 34, 20, 14, 20, 22, 22, 34, 40, 32, 46, 20, 20, 48, 10, 10, 15, 15, 48, 42, 50,
  ];

  const rows = itemsList.map((it, idx) => {
    const off = getOffice(it);
    const comp = it._comp;
    const eduAll = state.pools.edu[it.ei] || [];
    const jobdesc = state.pools.desc[it.di] || "";
    const reqs = (state.pools.req[it.ri] || [])
      .map((r, i) => `${i + 1}. [${r.jf ? `Wajib - ${r.jf}` : r.w ? "Wajib" : "Opsional"}] ${r.n}`)
      .join("\n");

    return [
      idx + 1,
      CAT_META[it.cat]?.label || it.cat,
      it.m.join(" | "),
      it.jp,
      it.ins,
      it.kd,
      it.kj,
      it.jab,
      it.jf,
      Number(it.q || 0),
      comp.isAllMajor ? "Semua Jurusan" : comp.eduCount,
      comp.isAllMajor ? "Semua Jurusan" : Number(comp.ratio.toFixed(1)),
      comp.label,
      it.e1,
      it.u,
      off.knt,
      off.alm,
      off.kot,
      off.prv,
      it.lok,
      it.umin ?? "",
      it.umax ?? "",
      it.gmin ?? "",
      it.gmax ?? "",
      eduAll.join(" | "),
      jobdesc,
      reqs,
    ];
  });

  return { headers, rows, colWidths };
}

function trackEvent(name, params = {}) {
  try {
    if (typeof window.gtag === "function") {
      window.gtag("event", name, params);
    }
  } catch {
    // ignore analytics errors
  }
}

function buildFilteredExportPayload() {
  const { headers, rows, colWidths } = buildExportRows(state.filtered);
  const slugParts = ["formasi_cpns_tanah"];
  if (state.cat !== "all_cpns") slugParts.push(state.cat);
  if (state.provinsi) slugParts.push(state.provinsi.toLowerCase().replace(/[^a-z0-9]+/g, "_"));
  if (state.query.trim()) slugParts.push(state.query.trim().toLowerCase().replace(/[^a-z0-9]+/g, "_").slice(0, 24));
  slugParts.push(`${rows.length}_baris`);

  return {
    baseName: slugParts.join("_"),
    headers,
    rows,
    colWidths,
  };
}

async function handleExport(format) {
  if (state.filtered.length === 0) return;
  const { downloadFilteredCsv, downloadFilteredXlsx } = await loadExporter();
  const { baseName, headers, rows, colWidths } = buildFilteredExportPayload();
  if (format === "xlsx") {
    downloadFilteredXlsx(`${baseName}.xlsx`, "Formasi_Terfilter", headers, rows, colWidths);
    showToast(`Berhasil mengunduh ${fmtNum(rows.length)} formasi terfilter (.xlsx)`);
  } else {
    downloadFilteredCsv(`${baseName}.csv`, headers, rows);
    showToast(`Berhasil mengunduh ${fmtNum(rows.length)} formasi terfilter (.csv)`);
  }
  trackEvent("download_filtered", { format, rows: rows.length, cat: state.cat });
}

async function handlePresetDownload(preset) {
  const { downloadFilteredCsv, downloadFilteredXlsx, downloadMultiSheetXlsx } = await loadExporter();
  const exactItems = state.items.filter((x) => x.cat === "ilmu_tanah");
  const sdlItems = state.items.filter((x) => x.cat === "sdl");
  const pertItems = state.items.filter((x) => x.cat === "pertanian");
  const allS1Cpns = [...exactItems, ...sdlItems, ...pertItems];
  const s2Items = state.items.filter((x) => x.cat === "s2");
  const pppkItems = state.items.filter((x) => x.cat === "pppk");

  if (preset === "full_xlsx") {
    const sExact = buildExportRows(exactItems);
    const sSdl = buildExportRows(sdlItems);
    const sPert = buildExportRows(pertItems);
    const sAll = buildExportRows(allS1Cpns);
    const sS2 = buildExportRows(s2Items);
    const sPppk = buildExportRows(pppkItems);
    downloadMultiSheetXlsx("formasi_cpns_ilmu_tanah_lengkap_2026.xlsx", [
      { name: "S1_Ilmu_Tanah", ...sExact },
      { name: "Sumber_Daya_Lahan", ...sSdl },
      { name: "Pertanian_Terkait", ...sPert },
      { name: "Gabungan_CPNS_S1", ...sAll },
      { name: "S2_Ilmu_Tanah_Pertanian", ...sS2 },
      { name: "Bonus_PPPK", ...sPppk },
    ]);
    showToast(`Excel lengkap 6 sheet (${fmtNum(state.items.length)} formasi) berhasil dibuat!`);
  } else if (preset === "exact_csv") {
    const { headers, rows } = buildExportRows(exactItems);
    downloadFilteredCsv("formasi_cpns_s1_ilmu_tanah_2026.csv", headers, rows);
    showToast(`CSV S-1 Ilmu Tanah (${fmtNum(rows.length)} formasi) berhasil diunduh!`);
  } else if (preset === "combined_csv") {
    const { headers, rows } = buildExportRows(allS1Cpns);
    downloadFilteredCsv("formasi_cpns_s1_ilmu_tanah_sdl_pertanian_2026.csv", headers, rows);
    showToast(`CSV Gabungan CPNS S-1 (${fmtNum(rows.length)} formasi) berhasil diunduh!`);
  } else if (preset === "s2_xlsx") {
    const { headers, rows, colWidths } = buildExportRows(s2Items);
    downloadFilteredXlsx("formasi_cpns_s2_ilmu_tanah_pertanian_2026.xlsx", "S2_Ilmu_Tanah_Pertanian", headers, rows, colWidths);
    showToast(`Excel Khusus S-2 (${fmtNum(rows.length)} formasi) berhasil diunduh!`);
  }
  trackEvent("download_preset", { preset });
}

function openCompareModal() {
  const savedItems = state.items.filter((x) => state.savedIds.has(x.id));
  if (savedItems.length === 0) return;

  const rows = [
    ["Status Linieritas", (x) => `<span class="badge ${CAT_META[x.cat].badgeClass}">${esc(CAT_META[x.cat].shortLabel)}</span>`],
    ["Kelompok Jabatan", (x) => `<span class="badge ${getKjBadgeClass(x.kj)}">${esc(x.kj)}</span>`],
    ["Instansi", (x) => esc(x.ins)],
    ["Jenis Pengadaan", (x) => esc(x.jp)],
    ["Jenis Formasi", (x) => esc(x.jf)],
    ["Kuota Kebutuhan", (x) => `<strong>${fmtNum(x.q)} orang</strong>`],
    [
      "Analisis Persaingan",
      (x) =>
        `<span class="comp-pill comp-${x._comp.level}">${esc(x._comp.label)}</span><div style="margin-top:4px;font-size:0.76rem;color:#526158">${esc(x._comp.eduLabel)} &bull; ${esc(x._comp.ratioText)}</div>`,
    ],
    ["Estimasi Gaji", (x) => esc(fmtRp(x.gmin, x.gmax))],
    ["Rentang Usia", (x) => esc(fmtAge(x.umin, x.umax))],
    ["Provinsi / Kota", (x) => `${esc(getOffice(x).kot)}, ${esc(getOffice(x).prv)}`],
    ["Alamat Kantor", (x) => esc(getOffice(x).alm)],
    ["Unit Penempatan", (x) => esc(x.u || x.lok)],
    ["Jurusan Cocok", (x) => esc(x.m.join(" | "))],
    [
      "Jumlah Syarat Wajib",
      (x) => {
        const reqs = state.pools.req[x.ri] || [];
        const wajib = reqs.filter((r) => r.w).length;
        return `${wajib} wajib / ${reqs.length} total dokumen`;
      },
    ],
  ];

  const html = `
    <table class="compare-table">
      <thead>
        <tr>
          <th>Aspek</th>
          ${savedItems
            .map(
              (x) => `
            <th>
              <div>${esc(x.jab)}</div>
              <button type="button" class="all-edu-toggle" data-remove-compare="${esc(x.id)}">Hapus</button>
            </th>
          `
            )
            .join("")}
        </tr>
      </thead>
      <tbody>
        ${rows
          .map(
            ([label, fn]) => `
          <tr>
            <td>${esc(label)}</td>
            ${savedItems.map((x) => `<td>${fn(x)}</td>`).join("")}
          </tr>
        `
          )
          .join("")}
      </tbody>
    </table>
  `;

  $("compareBody").innerHTML = html;
  $("compareModal").hidden = false;
  document.body.style.overflow = "hidden";
}

function closeCompareModal() {
  $("compareModal").hidden = true;
  document.body.style.overflow = "";
}

function renderAnalysisBody() {
  const tabsHtml = `
    <div class="an-tabs" role="tablist">
      <button type="button" class="an-tab-btn ${state.analysisTab === "jabatan" ? "active" : ""}" data-an-tab="jabatan">
        Peta Persaingan &amp; Top 10 Peluang
      </button>
      <button type="button" class="an-tab-btn ${state.analysisTab === "provinsi" ? "active" : ""}" data-an-tab="provinsi">
        Sebaran per Provinsi (CPNS)
      </button>
    </div>
  `;

  if (state.analysisTab === "provinsi") {
    const pmap = new Map();
    for (const it of state.items) {
      if (it.cat === "pppk" || it.cat === "s2") continue;
      const prv = getOffice(it).prv || "Lainnya";
      let e = pmap.get(prv);
      if (!e) {
        e = { prv, rows: 0, quota: 0, tanahRows: 0, tanahQuota: 0 };
        pmap.set(prv, e);
      }
      e.rows += 1;
      e.quota += it.q || 0;
      if (it.cat === "ilmu_tanah") {
        e.tanahRows += 1;
        e.tanahQuota += it.q || 0;
      }
    }
    const provStats = [...pmap.values()].sort((a, b) =>
      state.provSort === "quota"
        ? b.quota - a.quota || b.rows - a.rows
        : b.rows - a.rows || b.quota - a.quota
    );
    const maxVal = Math.max(
      ...provStats.map((p) => (state.provSort === "quota" ? p.quota : p.rows)),
      1
    );

    $("analysisBody").innerHTML = `
      ${tabsHtml}
      <div class="an-section">
        <div class="an-subbar">
          <div>
            <h4>Sebaran Formasi CPNS di ${provStats.length} Provinsi (Klik untuk Filter)</h4>
            <p class="an-desc" style="margin-bottom:0">Klik salah satu provinsi untuk langsung menyaring daftar formasi berdasarkan kantor di provinsi tersebut.</p>
          </div>
          <div style="display:flex;gap:6px">
            <button type="button" class="chip ${state.provSort === "count" ? "active" : ""}" data-prov-sort="count">Urut: Formasi Terbanyak</button>
            <button type="button" class="chip ${state.provSort === "quota" ? "active" : ""}" data-prov-sort="quota">Urut: Kuota Terbanyak</button>
          </div>
        </div>
        <div class="bar-chart">
          ${provStats
            .map((p) => {
              const val = state.provSort === "quota" ? p.quota : p.rows;
              const pct = Math.max(4, Math.round((val / maxVal) * 100));
              return `
                <div class="bar-row" data-an-prov="${esc(p.prv)}">
                  <div class="bar-label">
                    <strong>${esc(p.prv)}</strong>
                    <small>S-1 Ilmu Tanah: ${fmtNum(p.tanahRows)} formasi (${fmtNum(p.tanahQuota)} kuota)</small>
                  </div>
                  <div class="bar-track">
                    <div class="bar-fill meter-low" style="width: ${pct}%"></div>
                  </div>
                  <div class="bar-val">${fmtNum(p.rows)} unit • ${fmtNum(p.quota)} kursi</div>
                </div>
              `;
            })
            .join("")}
        </div>
      </div>
    `;
    return;
  }

  // Aggregate by (instansi, jabatan)
  const map = new Map();
  for (const it of state.items) {
    const key = `${it.ins}|||${it.jab}`;
    let entry = map.get(key);
    if (!entry) {
      entry = {
        ins: it.ins,
        jab: it.jab,
        cat: it.cat,
        rows: 0,
        quota: 0,
        eduCount: it._comp.eduCount,
        isAllMajor: it._comp.isAllMajor,
        eduLabel: it._comp.eduLabel,
        bestRatio: it._comp.ratio,
      };
      map.set(key, entry);
    }
    entry.rows += 1;
    entry.quota += it.q || 0;
    if (it._comp.ratio < entry.bestRatio) entry.bestRatio = it._comp.ratio;
  }

  const jabStats = [...map.values()].sort(
    (a, b) => a.eduCount - b.eduCount || b.quota - a.quota
  );
  const maxEdu = Math.max(...jabStats.filter((x) => !x.isAllMajor).map((x) => x.eduCount), 100);

  const barColor = (s) => {
    if (s.isAllMajor || s.eduCount >= 100) return "meter-very_high";
    if (s.eduCount >= 65) return "meter-high";
    if (s.eduCount >= 40) return "meter-medium";
    if (s.eduCount <= 15) return "meter-very_low";
    return "meter-low";
  };

  // Top 10 best ratio specifically for explicit S-1 Ilmu Tanah
  const topTanah = state.items
    .filter((it) => it.cat === "ilmu_tanah")
    .sort((a, b) => a._comp.ratio - b._comp.ratio || b.q - a.q)
    .slice(0, 10);

  $("analysisBody").innerHTML = `
    ${tabsHtml}
    <div class="an-section">
      <h4>1. Peta Jumlah Jurusan Pesaing per Jabatan (Klik untuk Filter)</h4>
      <p class="an-desc">Semakin sedikit jumlah prodi yang bisa melamar pada suatu jabatan, semakin sempit kolam pesaingnya. Klik salah satu baris di bawah untuk langsung memfilter daftar formasi.</p>
      <div class="bar-chart">
        ${jabStats
          .map((s) => {
            const pct = s.isAllMajor ? 100 : Math.max(5, Math.round((s.eduCount / maxEdu) * 100));
            const cm = CAT_META[s.cat];
            return `
              <div class="bar-row" data-an-jab="${esc(s.jab)}" data-an-ins="${esc(s.ins)}" data-an-cat="${esc(s.cat)}">
                <div class="bar-label">
                  <strong>${esc(s.jab)}</strong>
                  <small>${esc(s.ins)} &bull; ${esc(cm.label)} (${fmtNum(s.rows)} unit, ${fmtNum(s.quota)} kuota)</small>
                </div>
                <div class="bar-track">
                  <div class="bar-fill ${barColor(s)}" style="width: ${pct}%"></div>
                </div>
                <div class="bar-val">${esc(s.eduLabel)}</div>
              </div>
            `;
          })
          .join("")}
      </div>
    </div>

    <div class="an-section">
      <h4>2. Top 10 Unit dengan Rasio Peluang Terbaik — Khusus S-1 Ilmu Tanah (Eksplisit)</h4>
      <p class="an-desc">Diurutkan dari rasio <em>jurusan pesaing per kursi</em> paling rendah (kuota besar dengan jurusan paling sempit di kategori S-1 Ilmu Tanah). Klik untuk langsung buka detailnya.</p>
      <div class="top-grid">
        ${topTanah
          .map((it) => {
            const off = getOffice(it);
            return `
              <button type="button" class="top-item" data-an-open-id="${esc(it.id)}">
                <div class="top-item-head">
                  <span class="comp-pill comp-${it._comp.level}">${esc(it._comp.ratioText)}</span>
                  <span class="f-quota">${fmtNum(it.q)} kursi</span>
                </div>
                <strong>${esc(it.jab)}</strong>
                <small>${esc(off.knt)} (${esc(off.kot)}, ${esc(off.prv)})</small>
                <small>${esc(it.u)}</small>
              </button>
            `;
          })
          .join("")}
      </div>
    </div>

    <div class="an-disclaimer">
      <strong>Catatan Metodologi:</strong> Indikator persaingan dihitung secara objektif dari <strong>jumlah prodi eligible</strong> dibagi <strong>jumlah kuota kursi</strong> pada data resmi SSCASN. Analisis ini menggambarkan <em>tingkat kompetisi struktural</em>, bukan jumlah pendaftar real-time. Faktor lain seperti lokasi favorit (Jakarta/Pulau Jawa vs luar Jawa), formasi khusus (Putra/Putri Papua, Lulusan Terbaik, Disabilitas), dan linieritas prodi juga sangat memengaruhi peluang lolos.
    </div>
  `;
}

function openAnalysisModal() {
  renderAnalysisBody();
  $("analysisModal").hidden = false;
  document.body.style.overflow = "hidden";
}

function openFeedbackModal(prefillItem = null) {
  const form = $("feedbackForm");
  const statusEl = $("fbStatus");
  statusEl.hidden = true;
  statusEl.className = "fb-status";
  if (prefillItem) {
    const off = getOffice(prefillItem);
    $("fbKategori").value = "Koreksi Data / Alamat Kantor";
    $("fbFormasi").value = `${prefillItem.jab} — ${prefillItem.ins} — ${off.knt} (${off.kot}, ${off.prv})`;
  } else if (form) {
    $("fbFormasi").value = "";
  }
  $("feedbackModal").hidden = false;
  document.body.style.overflow = "hidden";
}

function closeFeedbackModal() {
  $("feedbackModal").hidden = true;
  document.body.style.overflow = "";
}

function closeAnalysisModal() {
  $("analysisModal").hidden = true;
  document.body.style.overflow = "";
}

function openGuideModal() {
  $("guideModal").hidden = false;
  document.body.style.overflow = "hidden";
}

function closeGuideModal() {
  if ($("guideDontShow")?.checked) {
    try {
      localStorage.setItem(GUIDE_SEEN_KEY, "1");
    } catch {
      // ignore storage errors
    }
  }
  $("guideModal").hidden = true;
  document.body.style.overflow = "";
}

function maybeShowFirstVisitGuide() {
  try {
    if (!localStorage.getItem(GUIDE_SEEN_KEY)) {
      openGuideModal();
    }
  } catch {
    openGuideModal();
  }
}

function syncChipsHighlight() {
  const cur = state.query.trim().toLowerCase();
  document.querySelectorAll(".chip[data-q]").forEach((btn) => {
    btn.classList.toggle("active", cur === btn.dataset.q.toLowerCase());
  });
  document.querySelectorAll(".chip[data-instansi]").forEach((btn) => {
    btn.classList.toggle("active", state.instansi === btn.dataset.instansi);
  });
}

function bindEvents() {
  // Download dropdown (100% client-side generation — 0 KB server bandwidth)
  const dlBtn = $("btnDownloadToggle");
  const dlMenu = $("downloadDropdown");
  dlBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    const isHidden = dlMenu.hidden;
    dlMenu.hidden = !isHidden;
    dlBtn.setAttribute("aria-expanded", String(isHidden));
  });
  dlMenu.addEventListener("click", (e) => {
    const item = e.target.closest("[data-dl]");
    if (!item) return;
    dlMenu.hidden = true;
    dlBtn.setAttribute("aria-expanded", "false");
    handlePresetDownload(item.dataset.dl);
  });
  document.addEventListener("click", () => {
    dlMenu.hidden = true;
    dlBtn.setAttribute("aria-expanded", "false");
  });

  // Theme toggle
  $("btnThemeToggle").addEventListener("click", toggleTheme);

  // Feedback modal (Netlify Forms AJAX submission)
  $("btnFeedbackTop").addEventListener("click", () => openFeedbackModal(null));
  $("btnFeedbackFooter").addEventListener("click", () => openFeedbackModal(null));
  $("feedbackClose").addEventListener("click", closeFeedbackModal);
  $("feedbackBackdrop").addEventListener("click", closeFeedbackModal);
  $("fbCancelBtn").addEventListener("click", closeFeedbackModal);
  $("feedbackForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const form = e.target;
    const submitBtn = $("fbSubmitBtn");
    const statusEl = $("fbStatus");
    submitBtn.disabled = true;
    submitBtn.textContent = "Mengirim...";
    statusEl.hidden = true;

    try {
      const body = new URLSearchParams(new FormData(form)).toString();
      const res = await fetch("/", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      form.reset();
      statusEl.textContent = "Terima kasih! Masukan Anda berhasil dikirim ke pengelola (ilhamsugoi).";
      statusEl.className = "fb-status success";
      statusEl.hidden = false;
      showToast("Masukan berhasil dikirim!");
    } catch {
      statusEl.textContent = "Gagal mengirim masukan. Periksa koneksi internet Anda lalu coba lagi.";
      statusEl.className = "fb-status error";
      statusEl.hidden = false;
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Kirim Masukan";
    }
  });

  // Guide modal
  $("btnGuide").addEventListener("click", openGuideModal);
  $("guideClose").addEventListener("click", closeGuideModal);
  $("guideBackdrop").addEventListener("click", closeGuideModal);
  $("guideStartBtn").addEventListener("click", closeGuideModal);
  $("guideOpenAnalysis").addEventListener("click", () => {
    closeGuideModal();
    openAnalysisModal();
  });

  // Filtered export & analysis buttons
  $("btnAnalysis").addEventListener("click", openAnalysisModal);
  $("analysisClose").addEventListener("click", closeAnalysisModal);
  $("analysisBackdrop").addEventListener("click", closeAnalysisModal);
  $("analysisBody").addEventListener("click", (e) => {
    const tabBtn = e.target.closest("[data-an-tab]");
    if (tabBtn) {
      state.analysisTab = tabBtn.dataset.anTab;
      renderAnalysisBody();
      return;
    }

    const sortBtn = e.target.closest("[data-prov-sort]");
    if (sortBtn) {
      state.provSort = sortBtn.dataset.provSort;
      renderAnalysisBody();
      return;
    }

    const provRow = e.target.closest("[data-an-prov]");
    if (provRow) {
      const prv = provRow.dataset.anProv;
      closeAnalysisModal();
      state.cat = "all_cpns";
      state.query = "";
      state.provinsi = prv;
      state.kelompok = "";
      state.instansi = "";
      state.jabatan = "";
      state.jenis = "";
      state.eselon = "";
      $("searchInput").value = "";
      $("clearSearchBtn").hidden = true;
      document.querySelectorAll(".tab-btn").forEach((b) => {
        const active = b.dataset.cat === "all_cpns";
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
      });
      syncDropdownOptions();
      applyFilters({ resetPage: true });
      showToast(`Difilter ke Provinsi ${prv}`);
      return;
    }

    const openBtn = e.target.closest("[data-an-open-id]");
    if (openBtn) {
      const id = openBtn.dataset.anOpenId;
      closeAnalysisModal();
      state.cat = "ilmu_tanah";
      state.query = "";
      state.provinsi = "";
      state.kelompok = "";
      state.instansi = "";
      state.jabatan = "";
      state.jenis = "";
      state.eselon = "";
      state.sort = "peluang_best";
      $("searchInput").value = "";
      $("clearSearchBtn").hidden = true;
      $("sortSelect").value = "peluang_best";
      document.querySelectorAll(".tab-btn").forEach((b) => {
        const active = b.dataset.cat === "ilmu_tanah";
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
      });
      syncDropdownOptions();
      state.selectedId = id;
      applyFilters({ resetPage: true });
      renderDetail({ openMobile: true });
      return;
    }

    const row = e.target.closest("[data-an-jab]");
    if (row) {
      const targetCat =
        row.dataset.anCat === "pppk"
          ? "pppk"
          : row.dataset.anCat === "s2"
          ? "s2"
          : "all_cpns";
      const jab = row.dataset.anJab;
      const ins = row.dataset.anIns;
      closeAnalysisModal();
      state.cat = targetCat;
      state.query = "";
      state.provinsi = "";
      state.kelompok = "";
      state.instansi = ins;
      state.jabatan = jab;
      state.jenis = "";
      state.eselon = "";
      state.sort = "peluang_best";
      $("searchInput").value = "";
      $("clearSearchBtn").hidden = true;
      $("sortSelect").value = "peluang_best";
      document.querySelectorAll(".tab-btn").forEach((b) => {
        const active = b.dataset.cat === targetCat;
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
      });
      syncDropdownOptions();
      applyFilters({ resetPage: true });
      showToast(`Difilter ke ${jab} (${ins})`);
    }
  });

  $("btnExportXlsx").addEventListener("click", () => handleExport("xlsx"));
  $("btnExportCsv").addEventListener("click", () => handleExport("csv"));

  // Category tabs
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const cat = btn.dataset.cat;
      if (cat === state.cat) return;
      state.cat = cat;
      document.querySelectorAll(".tab-btn").forEach((b) => {
        const active = b.dataset.cat === cat;
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
      });
      syncDropdownOptions();
      applyFilters({ resetPage: true });
    });
  });

  // Search
  let searchTimer = null;
  const searchInput = $("searchInput");
  const clearBtn = $("clearSearchBtn");
  searchInput.addEventListener("input", () => {
    clearBtn.hidden = !searchInput.value;
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      state.query = searchInput.value;
      applyFilters({ resetPage: true });
    }, 120);
  });

  clearBtn.addEventListener("click", () => {
    searchInput.value = "";
    clearBtn.hidden = true;
    state.query = "";
    applyFilters({ resetPage: true });
    searchInput.focus();
  });

  // Quick chips
  document.querySelectorAll(".chip[data-q]").forEach((chip) => {
    chip.addEventListener("click", () => {
      const val = chip.dataset.q;
      if (state.query.trim().toLowerCase() === val.toLowerCase()) {
        state.query = "";
        searchInput.value = "";
        clearBtn.hidden = true;
      } else {
        state.query = val;
        searchInput.value = val;
        clearBtn.hidden = false;
      }
      applyFilters({ resetPage: true });
    });
  });

  document.querySelectorAll(".chip[data-instansi]").forEach((chip) => {
    chip.addEventListener("click", () => {
      const val = chip.dataset.instansi;
      state.instansi = state.instansi === val ? "" : val;
      syncDropdownOptions();
      applyFilters({ resetPage: true });
    });
  });

  // Dropdowns & sort
  $("filterProvinsi").addEventListener("change", (e) => {
    state.provinsi = e.target.value;
    applyFilters({ resetPage: true });
  });
  $("filterKelompok").addEventListener("change", (e) => {
    state.kelompok = e.target.value;
    syncDropdownOptions();
    applyFilters({ resetPage: true });
  });
  $("filterInstansi").addEventListener("change", (e) => {
    state.instansi = e.target.value;
    syncDropdownOptions();
    applyFilters({ resetPage: true });
  });
  $("filterJabatan").addEventListener("change", (e) => {
    state.jabatan = e.target.value;
    applyFilters({ resetPage: true });
  });
  $("filterJenis").addEventListener("change", (e) => {
    state.jenis = e.target.value;
    applyFilters({ resetPage: true });
  });
  $("filterEselon").addEventListener("change", (e) => {
    state.eselon = e.target.value;
    applyFilters({ resetPage: true });
  });
  $("sortSelect").addEventListener("change", (e) => {
    state.sort = e.target.value;
    applyFilters({ resetPage: true });
  });

  // Reset
  $("btnReset").addEventListener("click", () => {
    state.query = "";
    state.provinsi = "";
    state.kelompok = "";
    state.instansi = "";
    state.jabatan = "";
    state.jenis = "";
    state.eselon = "";
    state.sort = "default";
    searchInput.value = "";
    clearBtn.hidden = true;
    $("sortSelect").value = "default";
    syncDropdownOptions();
    applyFilters({ resetPage: true });
  });

  // Pagination
  $("paginationControls").addEventListener("click", (e) => {
    const btn = e.target.closest("[data-page]");
    if (!btn || btn.disabled) return;
    goToPage(Number(btn.dataset.page));
  });

  $("perPageSelect").addEventListener("change", (e) => {
    state.pageSize = Number(e.target.value) || DEFAULT_PAGE_SIZE;
    state.page = 1;
    renderList();
  });

  // Card click & save
  $("formasiList").addEventListener("click", (e) => {
    const saveBtn = e.target.closest("[data-save-id]");
    if (saveBtn) {
      e.stopPropagation();
      toggleSave(saveBtn.dataset.saveId);
      return;
    }
    const card = e.target.closest(".f-card");
    if (card) {
      state.selectedId = card.dataset.id;
      syncUrlWithSelected(state.selectedId);
      renderList();
      renderDetail({ openMobile: true });
    }
  });

  $("formasiList").addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      const card = e.target.closest(".f-card");
      if (card && !e.target.closest("button")) {
        e.preventDefault();
        state.selectedId = card.dataset.id;
        syncUrlWithSelected(state.selectedId);
        renderList();
        renderDetail({ openMobile: true });
      }
    }
  });

  // Detail actions (both desktop & mobile)
  const handleDetailClick = (e) => {
    const reportBtn = e.target.closest("[data-report-id]");
    if (reportBtn) {
      const it = state.items.find((x) => x.id === reportBtn.dataset.reportId) || null;
      closeMobileSheet();
      openFeedbackModal(it);
      return;
    }
    const saveBtn = e.target.closest("[data-detail-save]");
    if (saveBtn) {
      toggleSave(saveBtn.dataset.detailSave);
      return;
    }
    const shareBtn = e.target.closest("[data-detail-share]");
    if (shareBtn) {
      copyShareText(shareBtn.dataset.detailShare);
      return;
    }
    const eduToggle = e.target.closest("[data-toggle-edu]");
    if (eduToggle) {
      const box = eduToggle.nextElementSibling;
      if (box) {
        const opening = box.hidden;
        box.hidden = !opening;
        const cnt = fmtNum(eduToggle.dataset.count || 0);
        eduToggle.textContent = opening
          ? "Sembunyikan daftar lengkap kualifikasi pendidikan ▴"
          : `Lihat semua ${cnt} kualifikasi pendidikan di formasi ini ▾`;
      }
    }
  };

  $("detailContainer").addEventListener("click", handleDetailClick);
  $("mobileDetailContainer").addEventListener("click", handleDetailClick);

  const handleDocChange = (e) => {
    const chk = e.target.closest("[data-doc-key]");
    if (!chk) return;
    const key = chk.dataset.docKey;
    if (chk.checked) {
      state.checkedDocs.add(key);
    } else {
      state.checkedDocs.delete(key);
    }
    persistCheckedDocs();
    renderDetail();
  };
  $("detailContainer").addEventListener("change", handleDocChange);
  $("mobileDetailContainer").addEventListener("change", handleDocChange);

  // Mobile sheet close
  $("mobileSheetClose").addEventListener("click", closeMobileSheet);
  $("mobileSheetBackdrop").addEventListener("click", closeMobileSheet);

  // Compare modal
  $("btnCompare").addEventListener("click", openCompareModal);
  $("compareClose").addEventListener("click", closeCompareModal);
  $("compareBackdrop").addEventListener("click", closeCompareModal);
  $("btnClearSaved").addEventListener("click", () => {
    state.savedIds.clear();
    persistSaved();
    updateSavedBadges();
    closeCompareModal();
    if (state.cat === "saved") {
      syncDropdownOptions();
      applyFilters({ resetPage: true });
    } else {
      renderList();
      renderDetail();
    }
    showToast("Semua formasi tersimpan dihapus");
  });

  $("compareBody").addEventListener("click", (e) => {
    const rm = e.target.closest("[data-remove-compare]");
    if (rm) {
      toggleSave(rm.dataset.removeCompare);
      if (state.savedIds.size === 0) {
        closeCompareModal();
      } else {
        openCompareModal();
      }
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      if (!$("feedbackModal").hidden) closeFeedbackModal();
      if (!$("guideModal").hidden) closeGuideModal();
      if (!$("analysisModal").hidden) closeAnalysisModal();
      if (!$("compareModal").hidden) closeCompareModal();
      if (!$("mobileSheet").hidden) closeMobileSheet();
    }
  });
}

function handleDeepLinkIfPresent() {
  const id = new URLSearchParams(window.location.search).get("id");
  if (!id) return false;
  const target = state.items.find((x) => x.id === id);
  if (!target) return false;

  const targetCat =
    target.cat === "pppk" ? "pppk" : target.cat === "s2" ? "s2" : "all_cpns";
  state.cat = targetCat;
  document.querySelectorAll(".tab-btn").forEach((b) => {
    const active = b.dataset.cat === targetCat;
    b.classList.toggle("active", active);
    b.setAttribute("aria-selected", String(active));
  });
  syncDropdownOptions();
  state.selectedId = target.id;
  applyFilters({ resetPage: true });

  const idx = state.filtered.findIndex((x) => x.id === target.id);
  if (idx >= 0) {
    state.page = Math.floor(idx / state.pageSize) + 1;
    renderList();
  }
  renderDetail({ openMobile: true });
  return true;
}

async function init() {
  initTheme();
  loadSaved();
  loadCheckedDocs();
  bindEvents();
  try {
    const res = await fetch("./data/formasi.json");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    state.meta = data.meta;
    state.pools = data.pools;
    state.items = data.items.map((it) => {
      const off = data.pools.office[it.oi] || {};
      const comp = computeCompetition(it);
      return {
        ...it,
        _comp: comp,
        _search: `${it.jab} ${it.kj} ${it.ins} ${it.lok} ${it.jf} ${it.m.join(" ")} ${it.kd} ${off.knt || ""} ${off.alm || ""} ${off.kot || ""} ${off.prv || ""} ${comp.label}`.toLowerCase(),
      };
    });
    renderStatsHeader();
    syncDropdownOptions();
    applyFilters({ resetPage: true });
    const openedDeepLink = handleDeepLinkIfPresent();
    if (!openedDeepLink) {
      maybeShowFirstVisitGuide();
    }
  } catch (err) {
    $("statusSummary").textContent = "Gagal memuat data formasi.";
    $("formasiList").innerHTML = `
      <div class="empty-state">
        <h3>Gagal memuat data</h3>
        <p>${esc(err.message)}</p>
      </div>
    `;
  }
}

init();
