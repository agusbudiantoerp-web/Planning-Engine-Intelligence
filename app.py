# -*- coding: utf-8 -*-
"""Planning AI Studio - aplikasi Streamlit (roadmap, materi, tutorial, engine planning)."""
import io, numpy as np, pandas as pd, streamlit as st, plotly.express as px, plotly.graph_objects as go
import planning_engine as pe, content as C

st.set_page_config(
    page_title="Planning Engine Intelligence",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Global visual system: clean institutional navy, restrained teal and warm accent.
st.markdown("""
<style>
:root {
  --pei-navy: #10243a;
  --pei-blue: #183b5b;
  --pei-teal: #168b88;
  --pei-gold: #d9a441;
  --pei-ink: #243447;
  --pei-muted: #6b7b8d;
  --pei-line: #e4eaf0;
  --pei-surface: #ffffff;
  --pei-canvas: #f4f7fa;
}
.stApp { background: var(--pei-canvas); color: var(--pei-ink); }
[data-testid="stHeader"] { background: rgba(244,247,250,.92); }
.block-container { max-width: 1480px; padding-top: 1.7rem; padding-bottom: 3rem; }
h1, h2, h3 { color: var(--pei-navy); letter-spacing: -.025em; }
h1 { font-weight: 760; font-size: clamp(1.8rem, 3vw, 2.45rem); margin-bottom: .35rem; }
h2 { font-weight: 700; margin-top: 1.25rem; }
h3 { font-weight: 680; }
p, label, .stMarkdown { color: var(--pei-ink); }
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #10243a 0%, #173650 100%);
  border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] * { color: #edf4fa; }
[data-testid="stSidebar"] [data-testid="stRadio"] label {
  padding: .52rem .68rem; border-radius: 8px; margin: .12rem 0;
  transition: background .15s ease;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: rgba(255,255,255,.10); }
[data-testid="stSidebar"] [data-testid="stRadio"] [aria-checked="true"] {
  background: rgba(39,174,165,.20); border-left: 3px solid #43c6bd;
}
.pei-brand {
  padding: 1.15rem 1.25rem; margin: 0 0 1.4rem 0;
  border-radius: 14px; color: white;
  background: linear-gradient(110deg, #10243a 0%, #1b4966 72%, #167c7a 100%);
  box-shadow: 0 8px 24px rgba(16,36,58,.12);
}
.pei-brand .eyebrow { color: #b8d8df; font-size: .72rem; font-weight: 750; letter-spacing: .16em; }
.pei-brand .name { color: #fff; font-size: 1.23rem; font-weight: 800; letter-spacing: .025em; margin-top: .22rem; }
.pei-brand .sub { color: #d5e4ec; font-size: .86rem; margin-top: .2rem; }
.pei-rule { height: 3px; width: 54px; background: var(--pei-gold); border-radius: 9px; margin-top: .85rem; }
.stMetric {
  background: var(--pei-surface); border: 1px solid var(--pei-line);
  border-top: 3px solid var(--pei-teal); padding: 1rem 1.05rem;
  border-radius: 12px; box-shadow: 0 3px 12px rgba(24,49,72,.045);
}
[data-testid="stMetricLabel"] { color: var(--pei-muted); font-weight: 650; }
[data-testid="stMetricValue"] { color: var(--pei-navy); font-weight: 780; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
  border: 1px solid var(--pei-line); border-radius: 10px; overflow: hidden;
  background: white;
}
[data-testid="stPlotlyChart"] {
  background: white; border: 1px solid var(--pei-line); border-radius: 12px;
  padding: .35rem; box-shadow: 0 3px 12px rgba(24,49,72,.035);
}
.stButton > button, .stDownloadButton > button {
  border-radius: 8px; border: 1px solid #cbd7e1; font-weight: 650;
  padding: .48rem .9rem; transition: all .15s ease;
}
.stButton > button[kind="primary"] {
  background: var(--pei-teal); border-color: var(--pei-teal); color: white;
}
.stButton > button:hover, .stDownloadButton > button:hover {
  border-color: var(--pei-teal); color: var(--pei-teal);
}
.stTextInput input, .stTextArea textarea, .stNumberInput input,
.stSelectbox [data-baseweb="select"], .stDateInput input {
  border-radius: 8px;
}
[data-baseweb="tab-list"] { gap: .35rem; border-bottom: 1px solid var(--pei-line); }
[data-baseweb="tab"] { padding: .65rem .95rem; font-weight: 650; }
[data-baseweb="tab"][aria-selected="true"] { color: var(--pei-teal); }
[data-testid="stExpander"] {
  border: 1px solid var(--pei-line); border-radius: 10px; background: white;
}
[data-testid="stAlert"] { border-radius: 10px; }
hr { border-color: var(--pei-line); }
@media (max-width: 768px) {
  .block-container { padding: 1rem .8rem 2rem .8rem; }
  .pei-brand { padding: 1rem; }
}
</style>
""", unsafe_allow_html=True)

def load_csv(label, key, sample):
    up = st.file_uploader(label, type=["csv"], key=key)
    return pd.read_csv(up) if up else sample

def get_schedule():
    """Jadwal aktif: dari XER, CSV, atau contoh (disimpan di session_state)."""
    if "tasks" not in st.session_state:
        st.session_state.tasks, st.session_state.links = pe.sample_project()
    return st.session_state.tasks.copy(), st.session_state.links.copy()

PAGES = ["Beranda & Brosur", "Roadmap", "Materi & Tutorial", "Jadwal CPM & DCMA", "EVM & S-Curve", "BOQ -> WBS",
         "Kontrak RAG", "XER & Lookahead", "Recovery Schedule", "Tracker (Plexxel-style)", "Prompt Library", "Verifikasi AI"]
st.sidebar.markdown(
    '<div style="padding:.35rem .2rem 1rem">'
    '<div style="font-size:.7rem;letter-spacing:.16em;font-weight:800;color:#8ec9cc">PLANNING SUITE</div>'
    '<div style="font-size:1.12rem;font-weight:800;color:#ffffff;margin-top:.15rem">ENGINE INTELLIGENCE</div>'
    '<div style="font-size:.76rem;color:#c5d5df;margin-top:.2rem">Project Controls · AI-assisted</div>'
    '</div>',
    unsafe_allow_html=True,
)
if "pei_page_jump" in st.session_state:
    st.session_state["pei_nav"] = st.session_state.pop("pei_page_jump")
page = st.sidebar.radio("NAVIGASI", PAGES, key="pei_nav")
st.sidebar.markdown("---")
st.sidebar.caption(f"Developed for {C.AUTHOR}")
st.sidebar.caption("Planning · Scheduling · Cost Control")
st.markdown(
    '<div class="pei-brand">'
    '<div class="eyebrow">PROJECT CONTROLS WORKSPACE</div>'
    '<div class="name">PLANNING ENGINE INTELLIGENCE</div>'
    '<div class="sub">Integrated planning, schedule analytics and project performance control</div>'
    '<div class="pei-rule"></div></div>',
    unsafe_allow_html=True,
)

# ------------------------------------------------------------ Beranda
if page == PAGES[0]:
    st.title("Executive Project Controls Dashboard")
    st.caption("Ringkasan kapabilitas Planning Engine Intelligence dan akses cepat ke seluruh workspace.")

    # Portfolio-level indicators are calculated from the bundled sample schedule.
    try:
        demo_tasks, demo_links = pe.sample_project()
        demo_cpm = pe.cpm(demo_tasks, demo_links)
        project_days = float(demo_cpm["EF"].max()) if not demo_cpm.empty else 0
        critical_count = int(demo_cpm["critical"].sum()) if not demo_cpm.empty else 0
        activity_count = len(demo_tasks)
        relationship_count = len(demo_links)
    except Exception:
        demo_tasks, demo_links = pe.sample_project()
        demo_cpm = pd.DataFrame()
        project_days, critical_count = 0, 0
        activity_count, relationship_count = len(demo_tasks), len(demo_links)

    k = st.columns(4)
    k[0].metric("Learning modules", f"{len(C.MODULES)}")
    k[1].metric("Program duration", "16 minggu")
    k[2].metric("Sample activities", f"{activity_count:,}")
    k[3].metric("Sample critical activities", f"{critical_count:,}")

    st.markdown("### Project controls at a glance")
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("**Integrated planning workflow**")
        stages = pd.DataFrame({
            "Tahap": ["Scope & WBS", "Schedule", "Cost & EVM", "Contract intelligence", "Recovery", "Progress reporting"],
            "Kapabilitas": ["BOQ → WBS", "CPM · DCMA · XER", "S-Curve · SPI · CPI", "Contract RAG", "Crashing · Fast-tracking", "Lookahead · Tracker"],
            "Workspace": ["BOQ -> WBS", "Jadwal CPM & DCMA", "EVM & S-Curve", "Kontrak RAG", "Recovery Schedule", "Tracker (Plexxel-style)"],
        })
        st.dataframe(stages, hide_index=True, use_container_width=True)
    with right:
        st.markdown("**Sample schedule diagnostics**")
        m1, m2 = st.columns(2)
        m1.metric("Relationships", f"{relationship_count:,}")
        m2.metric("Calculated duration", f"{project_days:.0f} hari kerja")
        if not demo_cpm.empty:
            st.progress(min(critical_count / max(activity_count, 1), 1.0), text=f"Proporsi aktivitas kritis pada data contoh: {critical_count}/{activity_count}")
        st.caption("Angka di atas berasal dari data demonstrasi bawaan, bukan data proyek pengguna.")

    st.markdown("### Workspace quick access")
    descriptions = {
        "Jadwal CPM & DCMA": "Hitung jalur kritis, float, tanggal dan pemeriksaan kualitas jadwal.",
        "EVM & S-Curve": "Pantau PV, EV, AC, SPI, CPI, estimasi biaya dan kurva-S.",
        "BOQ -> WBS": "Petakan item BOQ ke struktur WBS dan rekonsiliasi nilai.",
        "Kontrak RAG": "Cari klausul kontrak dan tampilkan potongan sumber yang relevan.",
        "XER & Lookahead": "Impor XER dan susun daftar kerja beberapa minggu ke depan.",
        "Recovery Schedule": "Evaluasi crashing dan usulan fast-tracking dengan persetujuan manusia.",
        "Tracker (Plexxel-style)": "Bandingkan progres rencana dan aktual serta ekspor data.",
        "Materi & Tutorial": "Pelajari teori, rumus, tutorial dan engine terkait.",
    }
    quick_pages = ["Jadwal CPM & DCMA", "EVM & S-Curve", "BOQ -> WBS", "Kontrak RAG",
                   "XER & Lookahead", "Recovery Schedule", "Tracker (Plexxel-style)", "Materi & Tutorial"]
    for offset in range(0, len(quick_pages), 4):
        cols = st.columns(4)
        for col, target_page in zip(cols, quick_pages[offset:offset + 4]):
            with col:
                st.markdown(f"**{target_page}**")
                st.caption(descriptions[target_page])
                if st.button("Buka workspace", key="jump_" + target_page, use_container_width=True):
                    st.session_state["pei_page_jump"] = target_page
                    st.rerun()

    st.markdown("### Learning roadmap · 16 weeks")
    roadmap_rows = []
    for module in C.MODULES:
        # Terima rentang seperti "1-4" maupun minggu tunggal seperti "16".
        # Normalisasi en dash/em dash agar format data tetap fleksibel.
        raw_week = str(module.get("minggu", "")).strip()
        normalized_week = raw_week.replace("–", "-").replace("—", "-")
        week_parts = [part.strip() for part in normalized_week.split("-") if part.strip()]
        if len(week_parts) == 1:
            first = last = int(week_parts[0])
        elif len(week_parts) == 2:
            first, last = (int(part) for part in week_parts)
        else:
            raise ValueError(
                f"Format minggu tidak valid untuk modul {module.get('id', '?')}: {raw_week!r}. "
                "Gunakan angka tunggal (contoh: '16') atau rentang (contoh: '1-4')."
            )
        if first < 1 or last < first:
            raise ValueError(
                f"Rentang minggu tidak valid untuk modul {module.get('id', '?')}: {raw_week!r}."
            )
        roadmap_rows.append({"Modul": module["id"], "Topik": module["judul"], "Mulai": first, "Selesai": last})
    roadmap = pd.DataFrame(roadmap_rows)
    fig = px.timeline(roadmap, x_start="Mulai", x_end=roadmap["Selesai"] + 1, y="Topik", color="Modul",
                      hover_data=["Modul", "Mulai", "Selesai"])
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(height=390, xaxis_title="Minggu program", yaxis_title="", showlegend=False,
                      margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig, use_container_width=True)

    with st.expander("Tentang program dan catatan penggunaan"):
        b = C.BROCHURE
        st.markdown(f"**{b['core']}**")
        st.write(b["judul"])
        st.dataframe(pd.DataFrame(b["bonus"], columns=["Item", "Isi", "Manfaat"]), hide_index=True, use_container_width=True)
        for note in b["catatan"]:
            st.info(note)

# ------------------------------------------------------------ Roadmap
elif page == PAGES[1]:
    st.title("🗺️ Roadmap 16 Minggu")
    df = pd.DataFrame([{"Modul": m["id"], "Judul": m["judul"], "Minggu": m["minggu"], "Dari brosur": m["brosur"], "Tujuan": m["tujuan"]} for m in C.MODULES])
    st.dataframe(df, hide_index=True, use_container_width=True)
    g = pd.DataFrame([{"Modul": m["id"] + " " + m["judul"], "Mulai": int(m["minggu"].split("-")[0]), "Selesai": int(m["minggu"].split("-")[-1]) + 1} for m in C.MODULES])
    fig = go.Figure()
    for _, r in g.iterrows(): fig.add_bar(y=[r["Modul"]], x=[r["Selesai"] - r["Mulai"]], base=[r["Mulai"]], orientation="h", showlegend=False, marker_color="#0b2a5b")
    fig.update_layout(height=420, xaxis_title="Minggu", yaxis_autorange="reversed"); st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------------------------ Materi
elif page == PAGES[2]:
    st.title("📚 Materi, Teori & Tutorial")
    m = st.selectbox("Pilih modul", C.MODULES, format_func=lambda x: f"{x['id']} - {x['judul']}")
    st.caption(f"Minggu {m['minggu']} · Brosur: {m['brosur']}"); st.success("Tujuan: " + m["tujuan"])
    t1, t2, t3 = st.tabs(["Teori", "Rumus", "Tutorial"])
    with t1:
        for x in m["teori"]: st.markdown("- " + x)
    with t2:
        for x in m["rumus"]: st.code(x, language=None)
        if not m["rumus"]: st.write("Tidak ada rumus khusus.")
    with t3:
        for i, x in enumerate(m["tutorial"], 1): st.markdown(f"**{i}.** {x}")
    st.caption("Engine terkait: " + m["engine"]); st.caption(C.SOURCES_NOTE)

# ------------------------------------------------------------ CPM
elif page == PAGES[3]:
    st.title("🧮 Jadwal CPM & DCMA")
    tasks, links = get_schedule()
    with st.expander("Ubah data (aktivitas & logika)", expanded=False):
        tasks = st.data_editor(tasks, num_rows="dynamic", key="te", use_container_width=True)
        links = st.data_editor(links, num_rows="dynamic", key="le", use_container_width=True)
        if st.button("Simpan perubahan"): st.session_state.tasks, st.session_state.links = tasks, links
    c1, c2 = st.columns(2); start = c1.date_input("Tanggal mulai", pd.Timestamp("2027-01-04")); days = c2.selectbox("Hari kerja/minggu", [5, 6, 7], 0)
    mask = {5: "1111100", 6: "1111110", 7: "1111111"}[days]
    try:
        res = pe.cpm(tasks, links)
    except ValueError as e:
        st.error(str(e)); st.stop()
    res["Mulai"] = pe.to_dates(res["ES"], start, mask); res["Selesai"] = pe.to_dates(np.maximum(res["EF"] - 1, 0), start, mask)
    k1, k2, k3 = st.columns(3); k1.metric("Durasi proyek (hari kerja)", f"{res['EF'].max():.0f}"); k2.metric("Aktivitas kritis", int(res["critical"].sum())); k3.metric("Selesai", res["Selesai"].max().strftime("%d %b %Y"))
    st.dataframe(res, hide_index=True, use_container_width=True)
    fig = px.timeline(res, x_start="Mulai", x_end=res["Selesai"] + pd.Timedelta(days=1), y="name", color="critical", color_discrete_map={True: "#d62828", False: "#0b2a5b"})
    fig.update_yaxes(autorange="reversed"); st.plotly_chart(fig, use_container_width=True)
    st.subheader("DCMA 14-point (yang dapat dihitung)"); st.dataframe(pe.dcma_check(tasks, links, res), hide_index=True, use_container_width=True)
    st.download_button("Unduh hasil CPM (CSV)", res.to_csv(index=False).encode(), "hasil_cpm.csv")

# ------------------------------------------------------------ EVM
elif page == PAGES[4]:
    st.title("📈 EVM & S-Curve")
    tasks, links = get_schedule(); res = pe.cpm(tasks, links)
    shape = st.selectbox("Bentuk distribusi biaya", ["linear", "bell", "front", "back"]); period = st.slider("Panjang periode (hari kerja)", 1, 10, 5)
    sc = pe.plan_scurve(tasks, res, period, shape); bac = float(tasks["budget"].sum())
    wk = st.slider("Minggu ke- (status)", 1, int(sc["periode"].max()), 8); row = sc.iloc[wk - 1]
    c = st.columns(3); pv = c[0].number_input("PV", value=float(round(row["plan_kum"], 1))); ev = c[1].number_input("EV (nilai hasil)", value=float(round(row["plan_kum"] * .93, 1))); ac = c[2].number_input("AC (biaya aktual)", value=float(round(row["plan_kum"] * .96, 1)))
    r = pe.evm(bac, pv, ev, ac); m = st.columns(5)
    for col, k in zip(m, ["SV", "CV", "SPI", "CPI", "EAC_cpi"]): col.metric(k, f"{r[k]:,.2f}")
    st.write("Status:", pe.rag_status(r["SPI"], r["CPI"]))
    esv = pe.earned_schedule(sc["plan_kum"], ev); st.write(f"**Earned Schedule** = {esv:.2f} periode · SPI(t) = {esv / wk:.2f} · Perkiraan durasi = {sc['periode'].max() / (esv / wk):.1f} periode")
    fig = px.line(sc, x="periode", y="plan_pct", title="Kurva S rencana (%)"); fig.add_scatter(x=[wk], y=[ev / bac * 100], mode="markers", name="EV saat ini", marker=dict(size=12, color="#f5b301")); st.plotly_chart(fig, use_container_width=True)
    st.dataframe(pd.DataFrame([r]).T.rename(columns={0: "Nilai"}), use_container_width=True)

# ------------------------------------------------------------ BOQ
elif page == PAGES[5]:
    st.title("🧱 Pemetaan BOQ → WBS")
    boq = load_csv("Unggah BOQ (kolom: uraian, volume, harga)", "boq", pe.SAMPLE_BOQ)
    thr = st.slider("Ambang confidence OK", 0.3, 0.9, 0.6)
    res, summ = pe.map_boq_to_wbs(boq, amount_col="harga", ok_threshold=thr)
    st.dataframe(res, hide_index=True, use_container_width=True); st.subheader("Rekap per WBS / bobot"); st.dataframe(summ, hide_index=True, use_container_width=True)
    chk = pe.reconcile_totals(res, "harga", float(boq["harga"].sum())); st.success(f"Rekonsiliasi total: selisih {chk['selisih']:,.0f}" if chk["ok"] else "Total tidak cocok!")
    st.warning(f"{(res['status']=='REVIEW').sum()} item perlu ditinjau manual (confidence rendah / tak terpetakan).")
    st.download_button("Unduh pemetaan (CSV)", res.to_csv(index=False).encode(), "boq_wbs.csv")

# ------------------------------------------------------------ RAG
elif page == PAGES[6]:
    st.title("📑 Kontrak RAG (TF-IDF, bersitasi pasal)")
    txt = st.text_area("Tempel teks kontrak (gunakan penomoran 'Pasal N')", pe.SAMPLE_CONTRACT, height=260)
    idx = pe.ContractIndex(txt); q = st.text_input("Pertanyaan", "Berapa denda keterlambatan?")
    hits = idx.search(q, k=3)
    for h in hits: st.markdown(f"**{h['ref']}** · skor {h['skor']}"); st.write(h["text"])
    if not hits: st.warning("Tidak ditemukan.")
    with st.expander("Ringkasan istilah kunci"):
        for k, v in pe.extract_key_terms(txt).items(): st.markdown(f"**{k}**: " + (" | ".join(v) if v else "-"))
    with st.expander("Prompt siap kirim ke LLM"): st.code(pe.build_rag_prompt(q, hits), language=None)
    key = st.sidebar.text_input("API key Claude (opsional)", type="password")
    if key and hits and st.button("Jawab dengan Claude"):
        try:
            import anthropic
            msg = anthropic.Anthropic(api_key=key).messages.create(model="claude-sonnet-4-6", max_tokens=600, messages=[{"role": "user", "content": pe.build_rag_prompt(q, hits)}])
            st.write(msg.content[0].text)
        except Exception as e: st.error(f"Gagal memanggil API: {e}")

# ------------------------------------------------------------ XER
elif page == PAGES[7]:
    st.title("🗂️ XER & Lookahead")
    up = st.file_uploader("Unggah file .xer", type=["xer"])
    if st.button("Buat XER contoh untuk latihan"):
        t, l = pe.sample_project(); st.download_button("Unduh contoh.xer", pe.make_xer(t, l), "contoh.xer")
    if up:
        tabs = pe.parse_xer(up.read().decode("latin-1")); t, l = pe.xer_to_schedule(tabs); st.session_state.tasks, st.session_state.links = t.assign(budget=1.0), l
        st.success(f"{len(t)} aktivitas, {len(l)} relasi dimuat. Menjadi jadwal aktif di semua halaman.")
    tasks, links = get_schedule(); res = pe.cpm(tasks, links)
    c1, c2, c3 = st.columns(3); start = c1.date_input("Tanggal mulai", pd.Timestamp("2027-01-04")); dd = c2.date_input("Data date", pd.Timestamp("2027-01-25")); wks = c3.slider("Minggu lookahead", 1, 6, 2)
    s = res[["id", "name", "TF"]].copy(); s["start"] = pe.to_dates(res["ES"], start); s["finish"] = pe.to_dates(np.maximum(res["EF"] - 1, 0), start)
    s["pct"] = tasks.set_index("id").get("pct", pd.Series(0, index=tasks["id"])).reindex(s["id"]).fillna(0).values
    st.dataframe(pe.lookahead(s, dd, wks), hide_index=True, use_container_width=True)

# ------------------------------------------------------------ Recovery
elif page == PAGES[8]:
    st.title("🚑 Recovery Schedule (crashing & fast-tracking)")
    tasks, links = get_schedule()
    if "min_duration" not in tasks: tasks["min_duration"] = tasks["duration"]; tasks["crash_cost_per_day"] = np.nan
    tasks = st.data_editor(tasks, key="rt", use_container_width=True); target = st.number_input("Target percepatan (hari kerja)", 1, 60, 6)
    t2, log, summ = pe.crash_analysis(tasks, links, target)
    st.metric("Finish: awal → akhir", f"{summ['finish_awal']:.0f} → {summ['finish_akhir']:.0f}"); st.metric("Biaya percepatan", f"{summ['biaya_total']:,.0f}")
    st.success("Target tercapai") if summ["tercapai"] else st.warning("Target belum tercapai dengan batas crash saat ini")
    st.dataframe(log, hide_index=True, use_container_width=True)
    st.subheader("Usulan fast-tracking"); st.dataframe(pe.fast_track_suggestions(tasks, links, pe.cpm(tasks, links)), hide_index=True, use_container_width=True)
    st.caption("Persetujuan manusia diperlukan sebelum mengubah jadwal baseline.")

# ------------------------------------------------------------ Tracker
elif page == PAGES[9]:
    st.title("📊 Tracker progres (Plexxel-style)")
    df0 = pd.DataFrame({"plan_pct": [5, 12, 20, 30, 41, 52], "actual_pct": [4, 10, 18, 26, 36, 45], "ac_pct": [5, 11, 20, 29, 40, 50]})
    ed = st.data_editor(df0, num_rows="dynamic", use_container_width=True)
    t = pe.weekly_tracker(ed["plan_pct"], ed["actual_pct"], ac=ed["ac_pct"]); last = t.iloc[-1]
    a, b, c, d = st.columns(4); a.metric("Plan %", f"{last.plan_pct:.1f}"); b.metric("Actual %", f"{last.actual_pct:.1f}", f"{last.deviasi:.1f}"); c.metric("SPI / CPI", f"{last.SPI:.2f} / {last.CPI:.2f}"); d.metric("Status", last.RAG)
    fig = go.Figure(); fig.add_scatter(x=t["minggu"], y=t["plan_pct"], name="Plan"); fig.add_scatter(x=t["minggu"], y=t["actual_pct"], name="Actual"); st.plotly_chart(fig, use_container_width=True)
    st.dataframe(t, hide_index=True, use_container_width=True); st.download_button("Unduh CSV (untuk Power BI)", t.to_csv(index=False).encode(), "tracker.csv")

# ------------------------------------------------------------ Prompts
elif page == PAGES[10]:
    st.title("💬 Prompt Library")
    for k, v in C.PROMPTS.items():
        with st.expander(k): st.code(v, language=None)

# ------------------------------------------------------------ Verifikasi
else:
    st.title("✅ Verifikasi keluaran AI")
    st.write("Masukkan angka yang diklaim AI, bandingkan dengan hitungan engine.")
    d = st.data_editor(pd.DataFrame({"item": ["SPI", "CPI", "EAC"], "klaim_AI": [0.93, 0.97, 4500.0], "hitung_engine": [0.9333, 0.9655, 4505.36]}), num_rows="dynamic", use_container_width=True)
    tol = st.slider("Toleransi (%)", 0.1, 5.0, 1.0) / 100
    st.dataframe(pe.verify_numbers(dict(zip(d["item"], d["klaim_AI"])), dict(zip(d["item"], d["hitung_engine"])), tol), hide_index=True, use_container_width=True)
    st.markdown("**Daftar periksa:** jumlah baris cocok · total cocok · tanggal logis · kode WBS valid · asumsi tertulis · sumber dokumen dikutip.")

# ------------------------------------------------------------ Footer global
st.markdown("""
<div style="margin-top:2.4rem;padding-top:1rem;border-top:1px solid #e1e8ef;
            display:flex;justify-content:space-between;gap:.7rem;flex-wrap:wrap;
            color:#718196;font-size:.76rem">
  <span><strong style="color:#29445e">PLANNING ENGINE INTELLIGENCE</strong> · Project Controls Workspace</span>
  <span>Planning · Scheduling · Cost Control · Decision Support</span>
</div>
""", unsafe_allow_html=True)
