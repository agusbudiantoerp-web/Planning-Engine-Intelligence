import html, content as C, planning_engine as pe
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

# ---------------- HTML
e = html.escape
mods = ""
for m in C.MODULES:
    mods += f"""<section class="card" id="{m['id']}"><h3><span class="tag">{m['id']}</span> {e(m['judul'])} <small>Minggu {m['minggu']}</small></h3>
<p class="mut">Brosur: {e(m['brosur'])}</p><p><b>Tujuan:</b> {e(m['tujuan'])}</p>
<div class="cols"><div><h4>Teori</h4><ul>{''.join(f'<li>{e(x)}</li>' for x in m['teori'])}</ul></div>
<div><h4>Rumus</h4>{''.join(f'<code>{e(x)}</code>' for x in m['rumus']) or '<p class=mut>-</p>'}<h4>Tutorial</h4><ol>{''.join(f'<li>{e(x)}</li>' for x in m['tutorial'])}</ol>
<p class="mut">Engine: <code>{e(m['engine'])}</code></p></div></div></section>"""
road = "".join(f"<tr><td>{m['id']}</td><td>{e(m['judul'])}</td><td>{m['minggu']}</td><td>{e(m['brosur'])}</td></tr>" for m in C.MODULES)
bars = "".join(f"<div class='bar'><span>{m['id']}</span><i style='margin-left:{(int(m['minggu'].split('-')[0])-1)*6.25}%;width:{(int(m['minggu'].split('-')[-1])-int(m['minggu'].split('-')[0])+1)*6.25}%'></i></div>" for m in C.MODULES)
bon = "".join(f"<li><b>{e(a)}:</b> {e(b)} - <span class=mut>{e(c)}</span></li>" for a, b, c in C.BROCHURE["bonus"])
ai = "".join(f"<li><b>{e(a)}</b> - {e(b)}</li>" for a, b in C.BROCHURE["ai_topik"])
note = "".join(f"<li>{e(n)}</li>" for n in C.BROCHURE["catatan"])
prm = "".join(f"<details><summary>{e(k)}</summary><pre>{e(v)}</pre></details>" for k, v in C.PROMPTS.items())
page = f"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Planning AI Roadmap - Batch 220</title>
<style>:root{{--bg:#f5f7fb;--fg:#0f1b33;--card:#fff;--navy:#0b2a5b;--gold:#f5b301;--mut:#5b6784}}
@media(prefers-color-scheme:dark){{:root{{--bg:#0b1326;--fg:#e8edf8;--card:#14203d;--navy:#9db8f0;--mut:#9aa7c4}}}}
body{{margin:0;font-family:Arial,sans-serif;background:var(--bg);color:var(--fg);line-height:1.55}}
header{{background:linear-gradient(135deg,#0b2a5b,#1e56c8);color:#fff;padding:28px 5vw}}header h1{{margin:0;font-size:1.7rem}}
nav{{position:sticky;top:0;background:var(--card);padding:8px 5vw;display:flex;gap:14px;flex-wrap:wrap;border-bottom:3px solid var(--gold);z-index:5}}nav a{{color:var(--navy);text-decoration:none;font-weight:bold;font-size:.9rem}}
main{{padding:10px 5vw 40px;max-width:1150px;margin:auto}}.card{{background:var(--card);border-radius:10px;padding:14px 20px;margin:16px 0;box-shadow:0 1px 6px #0002}}
h2{{color:var(--navy);border-left:5px solid var(--gold);padding-left:10px}}h3 small{{color:var(--mut);font-weight:normal}}.tag{{background:var(--gold);color:#000;border-radius:5px;padding:1px 8px}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}@media(max-width:800px){{.cols{{grid-template-columns:1fr}}}}
code{{display:block;background:#0b2a5b18;padding:3px 8px;margin:3px 0;border-radius:4px;overflow-wrap:anywhere}}.mut{{color:var(--mut)}}
table{{width:100%;border-collapse:collapse}}td,th{{border-bottom:1px solid #8884;padding:6px;text-align:left}}th{{background:var(--navy);color:#fff}}
.bar{{display:flex;align-items:center;gap:8px;margin:3px 0}}.bar span{{width:32px;font-weight:bold}}.bar{{position:relative}}.bar i{{height:14px;background:var(--navy);border-radius:4px;display:block}}
.bar{{display:block;height:20px}}.bar span{{position:absolute;left:0}}.bar i{{position:relative;top:3px}}.bars{{padding-left:40px;position:relative}}
pre{{white-space:pre-wrap;background:#0b2a5b18;padding:10px;border-radius:6px}}.calc input{{width:90px;padding:4px}}.calc div{{margin:6px 0}}</style></head><body>
<header><h1>📐 Planning AI Roadmap - dari Brosur Batch 220 Section B</h1><div>Disusun untuk {e(C.AUTHOR)}</div></header>
<nav><a href="#brosur">Brosur</a><a href="#roadmap">Roadmap</a><a href="#materi">Materi &amp; Tutorial</a><a href="#kalk">Kalkulator EVM</a><a href="#prompt">Prompt</a><a href="#engine">Engine &amp; App</a></nav><main>
<h2 id="brosur">1. Isi Brosur</h2><div class="card"><p><b>{e(C.BROCHURE['judul'])}</b><br>Core: {e(C.BROCHURE['core'])}</p>
<div class="cols"><div><h4>Value stack</h4><ul>{bon}</ul></div><div><h4>Smart AI-based training</h4><ul>{ai}</ul></div></div><h4>Catatan penting</h4><ul>{note}</ul></div>
<h2 id="roadmap">2. Roadmap 16 Minggu</h2><div class="card"><div class="bars">{bars}</div><table><tr><th>Modul</th><th>Judul</th><th>Minggu</th><th>Asal di brosur</th></tr>{road}</table></div>
<h2 id="materi">3. Materi, Teori &amp; Tutorial</h2>{mods}
<h2 id="kalk">4. Kalkulator EVM</h2><div class="card calc"><div>BAC <input id="bac" type="number" value="4350"> PV <input id="pv" type="number" value="1500"> EV <input id="ev" type="number" value="1400"> AC <input id="ac" type="number" value="1450"></div><pre id="out"></pre></div>
<h2 id="prompt">5. Prompt Library</h2><div class="card">{prm}</div>
<h2 id="engine">6. Engine &amp; Aplikasi Streamlit</h2><div class="card"><p>Jalankan: <code>pip install -r requirements.txt</code><code>streamlit run app.py</code></p>
<ul><li><b>planning_engine.py</b>: CPM (FS/SS/FF/SF+lag), DCMA, EVM, Earned Schedule, S-curve, BOQ→WBS, parser XER, lookahead, crashing/fast-track, RAG kontrak TF-IDF, verifikasi angka.</li><li><b>app.py</b>: 12 halaman (brosur, roadmap, materi, CPM, EVM, BOQ, RAG, XER, recovery, tracker, prompt, verifikasi).</li><li><b>content.py</b>: sumber tunggal konten.</li></ul>
<p class="mut">{e(C.SOURCES_NOTE)} Keluaran AI untuk dokumen resmi wajib diverifikasi manusia.</p></div></main>
<script>function f(n){{return isFinite(n)?n.toFixed(2):'-'}}function calc(){{const g=i=>+document.getElementById(i).value,b=g('bac'),p=g('pv'),e=g('ev'),a=g('ac'),c=e/a,s=e/p;
document.getElementById('out').textContent=`SV=${{f(e-p)}}  CV=${{f(e-a)}}\\nSPI=${{f(s)}}  CPI=${{f(c)}}\\nEAC (BAC/CPI)=${{f(b/c)}}\\nETC=${{f(b/c-a)}}  VAC=${{f(b-b/c)}}\\nTCPI=${{f((b-e)/(b-a))}}`}}
document.querySelectorAll('.calc input').forEach(i=>i.oninput=calc);calc();</script></body></html>"""
open("Planning_AI_Roadmap_Materi.html", "w", encoding="utf-8").write(page)

# ---------------- Excel
wb = Workbook(); H = PatternFill("solid", fgColor="0B2A5B"); hf = Font(bold=True, color="FFFFFF", name="Arial"); IN = Font(color="0000FF", name="Arial")
def hdr(ws, row, vals):
    for j, v in enumerate(vals, 1):
        c = ws.cell(row, j, v); c.fill = H; c.font = hf; c.alignment = Alignment(wrap_text=True, vertical="center")
ws = wb.active; ws.title = "Roadmap"; ws["A1"] = f"Roadmap Planning AI - {C.AUTHOR}"; ws["A1"].font = Font(bold=True, size=13, name="Arial")
hdr(ws, 3, ["Modul", "Judul", "Minggu", "Asal brosur", "Tujuan"])
for i, m in enumerate(C.MODULES, 4):
    for j, v in enumerate([m["id"], m["judul"], m["minggu"], m["brosur"], m["tujuan"]], 1): ws.cell(i, j, v).alignment = Alignment(wrap_text=True, vertical="top")
for c, w in zip("ABCDE", [8, 36, 9, 45, 70]): ws.column_dimensions[c].width = w
# EVM
ws = wb.create_sheet("EVM_Kalkulator"); ws["A1"] = "Kalkulator EVM (sel biru = input)"; ws["A1"].font = Font(bold=True, name="Arial")
for r, (k, v) in enumerate([("BAC", 4350), ("PV", 1500), ("EV", 1400), ("AC", 1450)], 3): ws.cell(r, 1, k); ws.cell(r, 2, v).font = IN
f = [("SV", "=B5-B4"), ("CV", "=B5-B6"), ("SPI", "=B5/B4"), ("CPI", "=B5/B6"), ("EAC (BAC/CPI)", "=B3/B10"), ("EAC (AC+(BAC-EV)/(CPI*SPI))", "=B6+(B3-B5)/(B10*B9)"),
     ("ETC", "=B11-B6"), ("VAC", "=B3-B11"), ("TCPI", "=(B3-B5)/(B3-B6)"), ("Status RAG", '=IF(MIN(B9,B10)>=0.95,"HIJAU",IF(MIN(B9,B10)>=0.85,"KUNING","MERAH"))')]
for r, (k, v) in enumerate(f, 7): ws.cell(r, 1, k); ws.cell(r, 2, v)
ws.column_dimensions["A"].width = 34; ws.column_dimensions["B"].width = 16
# Tracker & S-curve
ws = wb.create_sheet("Tracker"); hdr(ws, 1, ["Minggu", "Plan %", "Actual %", "AC %", "Deviasi", "SPI", "CPI", "RAG"])
d = [(5, 4, 5), (12, 10, 11), (20, 18, 20), (30, 26, 29), (41, 36, 40), (52, 45, 50)]
for i, (p, a, c) in enumerate(d, 2):
    ws.cell(i, 1, i - 1); ws.cell(i, 2, p).font = IN; ws.cell(i, 3, a).font = IN; ws.cell(i, 4, c).font = IN
    ws.cell(i, 5, f"=C{i}-B{i}"); ws.cell(i, 6, f"=C{i}/B{i}"); ws.cell(i, 7, f"=C{i}/D{i}")
    ws.cell(i, 8, f'=IF(MIN(F{i},G{i})>=0.95,"HIJAU",IF(MIN(F{i},G{i})>=0.85,"KUNING","MERAH"))')
from openpyxl.chart import LineChart, Reference
ch = LineChart(); ch.title = "Kurva S: Plan vs Actual"; ch.add_data(Reference(ws, min_col=2, max_col=3, min_row=1, max_row=7), titles_from_data=True); ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=7)); ws.add_chart(ch, "J2")
# BOQ-WBS
ws = wb.create_sheet("BOQ_WBS"); res, summ = pe.map_boq_to_wbs(pe.SAMPLE_BOQ, amount_col="harga")
hdr(ws, 1, ["Uraian", "Volume", "Harga", "WBS", "Nama WBS", "Confidence", "Status"])
for i, r in enumerate(res.itertuples(), 2):
    for j, v in enumerate([r.uraian, r.volume, r.harga, r.wbs_code, r.wbs_name, r.confidence, r.status], 1): ws.cell(i, j, v)
n = len(res) + 1; ws.cell(n + 2, 1, "Total harga"); ws.cell(n + 2, 3, f"=SUM(C2:C{n})")
ws.cell(n + 4, 1, "Rekap per WBS"); 
for k, code in enumerate(["1", "2", "3", "4", "5", "6", "?"], n + 5):
    ws.cell(k, 1, f"WBS {code}"); ws.cell(k, 3, f'=SUMIF(D2:D{n},"{code}",C2:C{n})'); ws.cell(k, 4, f"=C{k}/C{n+2}")
    ws.cell(k, 4).number_format = "0.0%"
ws.cell(n + 12, 1, "Cek rekonsiliasi"); ws.cell(n + 12, 3, f"=SUM(C{n+5}:C{n+11})-C{n+2}")
ws.column_dimensions["A"].width = 38; ws.column_dimensions["E"].width = 26
for r in ws.iter_rows(min_row=2, min_col=3, max_col=3):
    for c in r: c.number_format = "#,##0"
# DCMA
ws = wb.create_sheet("DCMA_Checklist"); hdr(ws, 1, ["No", "Check", "Ambang", "Nilai (isi)", "Lulus?"])
chk = [(1, "Logic (tanpa pred/succ)", 5, "<="), (2, "Leads", 0, "<="), (3, "Lags", 5, "<="), (4, "Relasi FS", 90, ">="), (5, "Hard constraint", 5, "<="), (6, "High float >44h", 5, "<="), (7, "Negative float", 0, "<="), (8, "High duration >44h", 5, "<="), (13, "CPLI x100", 95, ">="), (14, "BEI x100", 95, ">=")]
for i, (no, nm, th, op) in enumerate(chk, 2):
    ws.cell(i, 1, no); ws.cell(i, 2, nm); ws.cell(i, 3, th); ws.cell(i, 4, None).font = IN
    ws.cell(i, 5, f'=IF(D{i}="","-",IF(D{i}{op}C{i},"LULUS","GAGAL"))')
ws.cell(13, 1, "Catatan: isi kolom D dari hasil app Streamlit (halaman Jadwal CPM & DCMA). Persen = 0-100."); ws.column_dimensions["B"].width = 30
wb.save("Planning_AI_Workbook.xlsx")