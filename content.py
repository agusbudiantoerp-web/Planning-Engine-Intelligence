# -*- coding: utf-8 -*-
"""Konten tunggal (roadmap, materi, tutorial, prompt) -> dipakai app Streamlit, HTML dan Excel."""

AUTHOR = "Ir. Agus Budianto Ulil Absyor, S.T., M.M., M.LSCM., M.AIB."

BROCHURE = {
    "judul": "Batch 220 Section B - 2 Hour Flash Offer (Jumat, 27 November)",
    "core": "Penerapan Primavera P6 berbasis industri nyata",
    "bonus": [
        ("Bonus 1", "Komunitas planning seumur hidup", "Jejaring, tanya-jawab kasus nyata, update praktik terbaru"),
        ("Bonus 2", "Modul job placement", "CV/portofolio planner, simulasi interview, jalur kerja"),
        ("Bonus 3", "Aplikasi Claude AI dengan semua fitur", "Dipakai di seluruh modul AI di bawah"),
        ("Bonus 4", "Plexxel - tracking progres proyek (otomasi Power BI)", "Dashboard progres otomatis dari data jadwal/lapangan"),
    ],
    "ai_topik": [
        ("LLM Prompts", "Instruksi AI yang terstruktur untuk tugas planning"),
        ("Agentic AI", "Membangun agen AI sendiri (mis. recovery schedule)"),
        ("RAG", "Retrieval-Augmented Generation: tanya dokumen kontrak/spesifikasi"),
        ("MCP", "Model Context Protocol: integrasi tool planning ke AI"),
        ("Claude in Excel", "Spreadsheet lebih cerdas: progres mingguan, S-curve"),
        ("Claude Artifacts", "Membuat mini tool AI sendiri"),
        ("Plexxel", "Tool tracking proyek pintar"),
        ("Advanced Tracking Tools & Power BI", "Dashboard manajemen proyek lanjutan"),
    ],
    "catatan": [
        "Penawaran flash 27 Nov sudah lewat (hari ini 16 Des 2026); brosur tetap berguna sebagai kurikulum belajar.",
        "Harga, durasi, dan detail Plexxel tidak tercantum di brosur - jangan diasumsikan; konfirmasi ke penyelenggara.",
        "Tanda * pada 'Smart AI Based Training includes*' berarti ada syarat/ketentuan: tanyakan rinciannya sebelum membeli.",
    ],
}

# Pemetaan brosur -> modul
MODULES = [
 {"id": "M1", "minggu": "1-4", "judul": "Fondasi Primavera P6 & CPM (Core)",
  "brosur": "Core: Real industry-based application of Primavera P6",
  "tujuan": "Mampu menyusun, menjadwalkan, membaseline dan meng-update jadwal proyek di P6 sesuai praktik industri.",
  "teori": [
   "WBS: pecah lingkup 100% sampai work package; aturan 100% (jumlah anak = induk). Activity = pekerjaan berdurasi dengan logika.",
   "Relasi logika: FS (paling umum), SS, FF, SF + lag. DCMA menyarankan FS >= 90% dan minim lag/lead.",
   "CPM: Forward pass ES=max(EF pred + lag), EF=ES+D. Backward pass LF=min(LS succ - lag), LS=LF-D. Total Float TF=LS-ES; jalur kritis TF<=0.",
   "Free Float = waktu yang bisa digeser tanpa menggeser ES successor. Negative float = jadwal tidak memenuhi tanggal target.",
   "Calendar & constraint: pakai calendar kerja nyata; hindari hard constraint (MSO/MFO) kecuali kontraktual.",
   "Baseline, status date, progress (physical % complete, actual start/finish, remaining duration) dan schedule check DCMA 14-point.",
   "Resource & cost loading: budget per activity -> dasar S-curve dan EVM.",
  ],
  "rumus": ["ES = max(EF_pred + lag)", "EF = ES + Durasi", "LF = min(LS_succ - lag)", "TF = LS - ES", "CPLI = (CPL + TF) / CPL", "BEI = tasks selesai / tasks seharusnya selesai"],
  "tutorial": [
   "Buat proyek, atur calendar (5/6 hari kerja), tentukan Data Date.",
   "Susun WBS 3-4 level dari BOQ (lihat M2/M3 untuk bantuan AI).",
   "Input activity + durasi, hubungkan logika FS dulu; tambahkan SS/FF hanya jika ada alasan fisik.",
   "Jalankan F9 (schedule), cek jalur kritis & float; jalankan schedule check.",
   "Load budget/resource, simpan Baseline (Project > Maintain Baselines).",
   "Update mingguan: Data Date baru, isi actual start/finish & remaining duration, schedule ulang, bandingkan terhadap baseline.",
   "Di app: halaman 'Jadwal CPM & DCMA' (upload CSV/XER atau pakai data contoh)."],
  "engine": "cpm(), dcma_check(), parse_xer(), xer_to_schedule()"},
 {"id": "M2", "minggu": "5-6", "judul": "LLM Prompts untuk Planner",
  "brosur": "LLM Prompts - AI Instructions",
  "tujuan": "Menulis prompt terstruktur yang menghasilkan keluaran planning yang bisa diverifikasi.",
  "teori": [
   "Rumus prompt: PERAN + KONTEKS PROYEK + TUGAS + DATA + FORMAT KELUARAN + BATASAN + CARA VERIFIKASI.",
   "LLM unggul di bahasa dan struktur; lemah di aritmetika panjang dan fakta yang tidak ada di konteks. Hitungan dikerjakan engine/Excel, bukan 'ditebak' LLM.",
   "Berikan contoh (few-shot) format keluaran: tabel, JSON, CSV agar mudah diimpor ke P6/Excel.",
   "Selalu minta asumsi ditulis eksplisit dan 'tandai yang tidak ada di dokumen'.",
   "Disiplin verifikasi: cek jumlah baris, total, tanggal dan kode WBS terhadap sumber."],
  "rumus": ["Kualitas keluaran ~ kualitas konteks x kejelasan format x verifikasi"],
  "tutorial": [
   "Ambil 1 tugas nyata (mis. susun WBS dari BOQ).",
   "Tulis prompt memakai rumus 7 bagian (lihat Prompt Library).",
   "Jalankan, minta keluaran CSV, impor ke Excel.",
   "Verifikasi: total biaya per WBS = total BOQ (halaman 'BOQ -> WBS').",
   "Perbaiki prompt, simpan versi terbaik ke library."],
  "engine": "PROMPTS (content.py), verify_numbers(), reconcile_totals()"},
 {"id": "M3", "minggu": "7-8", "judul": "Claude in Excel & Claude Artifacts",
  "brosur": "Claude in Excel; Claude Artifacts - Create Your Own Mini AI Tools",
  "tujuan": "Membuat progres mingguan, S-curve, dan mini tool (kalkulator/dashboard) dengan bantuan Claude.",
  "teori": [
   "Progres mingguan: Plan% (dari jadwal ter-load biaya) vs Actual% (dari laporan lapangan). Deviasi = Actual - Plan.",
   "S-curve: kumulatif progres terhadap waktu; bentuk S karena aktivitas awal/akhir sedikit, tengah padat. Bisa didekati dengan distribusi logistik/beta.",
   "EVM: PV, EV, AC; SV=EV-PV, CV=EV-AC, SPI=EV/PV, CPI=EV/AC, EAC=BAC/CPI, ETC=EAC-AC, VAC=BAC-EAC, TCPI=(BAC-EV)/(BAC-AC).",
   "Earned Schedule (ES): waktu di mana PV rencana sama dengan EV saat ini; SPI(t)=ES/AT; perkiraan durasi = PD/SPI(t). Lebih andal di akhir proyek dibanding SPI biasa.",
   "Artifacts: mini aplikasi (HTML/React) yang dibuat dari percakapan; cocok untuk kalkulator EVM, form progres, checklist."],
  "rumus": ["SPI = EV/PV", "CPI = EV/AC", "EAC = BAC/CPI", "TCPI = (BAC-EV)/(BAC-AC)", "SPI(t) = ES/AT"],
  "tutorial": [
   "Siapkan Excel: kolom WBS, Bobot/Budget, Plan mingguan, Actual mingguan.",
   "Minta Claude in Excel: 'buat S-curve kumulatif dan hitung SPI/CPI per minggu'.",
   "Periksa formula yang dibuat (jangan percaya buta): cek 2-3 sel manual.",
   "Buat Artifact kalkulator EVM; tes dengan angka contoh.",
   "Di app: halaman 'EVM & S-Curve' atau gunakan Planning_AI_Workbook.xlsx."],
  "engine": "evm(), plan_scurve(), earned_schedule(), rag_status()"},
 {"id": "M4", "minggu": "9-10", "judul": "RAG: Tanya Kontrak & Spesifikasi",
  "brosur": "RAG - Retrieval-Augmented Generation",
  "tujuan": "Mengambil klausul kontrak (milestone, denda, uang muka, retensi) secara cepat dan bersitasi.",
  "teori": [
   "RAG = (1) pecah dokumen jadi potongan (chunk), (2) indeks (embedding atau TF-IDF), (3) ambil potongan paling relevan, (4) LLM menjawab hanya dari potongan itu + sitasi.",
   "Chunk per pasal/klausul menjaga konteks; sertakan nomor pasal sebagai metadata.",
   "TF-IDF cosine: skor = (q . d)/(|q||d|) dengan bobot tf*idf; cukup untuk dokumen teknis berbahasa baku.",
   "Mitigasi halusinasi: jawab 'tidak ditemukan' bila skor rendah; selalu kutip pasal; verifikasi manusia untuk angka denda/tanggal.",
   "Kegunaan planner: milestone kontrak, LD (liquidated damages), EOT (perpanjangan waktu), kondisi force majeure."],
  "rumus": ["cos(q,d) = (q.d)/(|q||d|)", "idf = ln((N+1)/(df+1)) + 1"],
  "tutorial": [
   "Salin teks kontrak (atau PDF -> teks) ke halaman 'Kontrak RAG'.",
   "Klik Indeks, ajukan pertanyaan: 'Berapa denda keterlambatan?'.",
   "Periksa potongan sumber & pasalnya; salin ke daftar milestone.",
   "Opsional: masukkan API key Claude di sidebar untuk jawaban naratif bersitasi."],
  "engine": "ContractIndex, extract_key_terms(), build_rag_prompt()"},
 {"id": "M5", "minggu": "11-12", "judul": "Agentic AI: Agen Recovery Schedule",
  "brosur": "Agentic AI - Build Your Own AI Agents",
  "tujuan": "Merancang agen yang membaca jadwal, mendeteksi keterlambatan, dan mengusulkan recovery.",
  "teori": [
   "Agen = LLM + tools + loop (amati -> rencanakan -> bertindak -> verifikasi). Tools di sini: CPM, DCMA, crash analysis.",
   "Pemulihan jadwal: crashing (tambah sumber daya; biaya naik) dan fast-tracking (paralelkan; risiko naik).",
   "Crashing optimal: pilih aktivitas kritis dengan crash cost slope termurah = (Crash cost - Normal cost)/(Normal dur - Crash dur); ulangi sampai target tercapai. Jalur kritis paralel harus dipercepat bersama.",
   "Guardrail agen: batas biaya, persetujuan manusia sebelum mengubah jadwal, log keputusan.",
   "Keluaran agen: tabel usulan + dampak finish + dampak biaya + risiko."],
  "rumus": ["Slope = (Cc - Cn)/(Dn - Dc)", "Biaya recovery = sum(slope x hari crash)"],
  "tutorial": [
   "Isi kolom min_duration & crash_cost_per_day pada aktivitas.",
   "Masukkan target percepatan (hari) di halaman 'Recovery Schedule'.",
   "Baca log langkah crash dan jalur kritis baru.",
   "Putuskan fast-tracking untuk relasi FS kritis (usulan SS + lag).",
   "Bungkus engine jadi 'tool' untuk agen (lihat M6)."],
  "engine": "crash_analysis(), fast_track_suggestions()"},
 {"id": "M6", "minggu": "13", "judul": "MCP: Integrasi Tool Planning",
  "brosur": "MCP - Model Context Protocol (integration of planning tools)",
  "tujuan": "Menghubungkan AI ke sumber data jadwal (XER/CSV/database) lewat server MCP buatan sendiri.",
  "teori": [
   "MCP adalah protokol terbuka agar aplikasi AI dapat memanggil 'tools' dan membaca 'resources' dari server terpisah secara standar.",
   "Server MCP mini untuk planner: tool get_lookahead(weeks), get_critical_path(), run_dcma(); resource: file XER/CSV terbaru.",
   "Keamanan: akses baca-saja dulu, batasi folder, log pemanggilan, jangan kirim data rahasia ke layanan tak berizin.",
   "Integrasi langsung ke P6 tergantung edisi/lisensi (EPPM API atau ekspor XER); jalur paling aman: ekspor XER terjadwal."],
  "rumus": ["Lookahead 2 minggu = aktivitas dengan start <= Data Date + 14 hari dan finish >= Data Date, belum 100%"],
  "tutorial": [
   "Ekspor XER dari P6 (File > Export > Primavera PM XER).",
   "Unggah di halaman 'XER & Lookahead'; lihat lookahead 2 minggu.",
   "Bungkus fungsi engine menjadi tools MCP (kerangka kode ada di README app).",
   "Hubungkan ke Claude dan tanya: 'apa yang harus dikerjakan 2 minggu ke depan?'."],
  "engine": "parse_xer(), lookahead()"},
 {"id": "M7", "minggu": "14-15", "judul": "Tracking Proyek: Plexxel-style & Power BI",
  "brosur": "Bonus 4 Plexxel; Advanced Tracking Tools & Power BI",
  "tujuan": "Membuat dashboard progres otomatis dari data jadwal dan lapangan.",
  "teori": [
   "Pipeline: sumber (XER/Excel) -> bersih (pandas/Power Query) -> model (tabel fakta progres, dimensi WBS/waktu) -> visual (Power BI/Streamlit).",
   "KPI inti: Plan vs Actual %, SPI, CPI, float kritis, aktivitas terlambat, lookahead, RAG status.",
   "RAG: Hijau SPI/CPI >= 0,95; Kuning 0,85-0,95; Merah < 0,85 (ambang bisa disesuaikan per kontrak).",
   "Otomasi: refresh terjadwal; satu sumber kebenaran; versi data (data date) selalu tampil.",
   "Detail produk Plexxel tidak ada di brosur; app ini menyediakan padanan fungsional yang bisa Anda kembangkan."],
  "rumus": ["Deviasi % = Actual% - Plan%", "RAG berdasarkan min(SPI, CPI)"],
  "tutorial": [
   "Isi tabel progres mingguan (Plan/Actual/AC) di halaman 'Tracker'.",
   "Lihat kartu KPI, kurva S, dan status RAG.",
   "Ekspor CSV -> impor ke Power BI (Get Data > Text/CSV) dan buat visual yang sama.",
   "Jadwalkan refresh (Power BI Service) atau jalankan app Streamlit di server."],
  "engine": "weekly_tracker(), rag_status()"},
 {"id": "M8", "minggu": "16", "judul": "Komunitas, Portofolio & Job Placement",
  "brosur": "Bonus 1 komunitas seumur hidup; Bonus 2 job placement",
  "tujuan": "Mengubah hasil belajar menjadi portofolio dan peluang kerja/proyek.",
  "teori": [
   "Portofolio: 3 proyek: (1) jadwal P6 + DCMA, (2) S-curve/EVM Excel, (3) app/agen AI sederhana.",
   "Sertifikasi pendukung: PMP/PMI-SP/AACE (opsional) menambah kredibilitas.",
   "Komunitas: bagikan kasus (tanpa data rahasia), minta ulasan, ikuti pembaruan.",
   "Disiplin verifikasi AI: setiap keluaran AI untuk dokumen resmi harus diperiksa manusia dan ditandatangani penanggung jawab."],
  "rumus": [],
  "tutorial": [
   "Rapikan 3 proyek portofolio di GitHub/Drive.",
   "Tulis ringkasan dampak (mis. 'mendeteksi 12 logika terbuka, memangkas waktu update 60%').",
   "Latih interview: jelaskan CPM, float, baseline, EVM.",
   "Ikuti komunitas dan minta ulasan portofolio."],
  "engine": "verify_numbers()"},
]

PROMPTS = {
 "WBS dari BOQ": "PERAN: Planning engineer senior proyek konstruksi.\nKONTEKS: {jenis proyek, lokasi, durasi kontrak}.\nTUGAS: Susun WBS 3 level dari BOQ di bawah.\nDATA: {tempel BOQ: uraian, satuan, volume, harga}.\nFORMAT: CSV kolom wbs_code,wbs_name,boq_item,jumlah_harga.\nBATASAN: Tiap item BOQ tepat satu WBS; total harus sama dengan total BOQ; tandai item ambigu 'REVIEW'.\nVERIFIKASI: tulis jumlah baris dan total per WBS.",
 "Lookahead 2 minggu": "PERAN: Site planner.\nTUGAS: Dari tabel aktivitas (id, nama, start, finish, %selesai, predecessor, float), buat lookahead 2 minggu mulai {data date}.\nFORMAT: tabel Hari/Minggu, aktivitas, penanggung jawab, kebutuhan, risiko/hambatan.\nBATASAN: tandai aktivitas kritis (float<=0) dan yang predecessor-nya belum selesai.",
 "Analisis kontrak (RAG)": "PERAN: Contract analyst.\nTUGAS: Jawab pertanyaan hanya dari potongan kontrak yang diberikan.\nFORMAT: jawaban singkat + kutipan pasal.\nBATASAN: jika tidak ada di potongan, jawab 'Tidak ditemukan'. Jangan menebak angka.",
 "Recovery schedule": "PERAN: Scheduler.\nDATA: hasil CPM (jalur kritis), min_duration, crash_cost_per_day.\nTUGAS: Usulkan rencana percepatan {X} hari dengan biaya termurah.\nFORMAT: tabel langkah, hari dipercepat, biaya, risiko; sertakan alternatif fast-tracking.\nBATASAN: Hitungan finish dikonfirmasi ulang dengan engine CPM.",
 "Progres mingguan & S-curve": "PERAN: Project controls.\nDATA: tabel Plan%, Actual%, AC per minggu.\nTUGAS: Hitung SV, CV, SPI, CPI, EAC, TCPI; beri status RAG dan 3 rekomendasi.\nBATASAN: tampilkan rumus yang dipakai; jika data kurang, sebut data apa yang hilang.",
}

SOURCES_NOTE = "Rumus & ambang mengacu praktik umum CPM/EVM (PMI) dan DCMA 14-Point Assessment; sesuaikan dengan kontrak dan kebijakan perusahaan."