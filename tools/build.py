"""Builds the book.

  python3 tools/build.py            makes book.html and "Core Banking.pdf"
  python3 tools/build.py figures    draws the pictures in figures/ again

Needs: pandoc, pdftotext (poppler) and Google Chrome or Chromium.
"""
import glob, html, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import art, figs
from lib import *

VERSION = "Version 3, December 2026"
PDF = os.path.join(ROOT, "Core Banking.pdf")
OUT = os.path.join(ROOT, "build")

# label, title, colour, picture, title colour, small text colour, chapters, one line
PARTS = [
 ("Opening", "The Problem and the Design", COR, "p1", WHITE, INK, [1, 2], "What is wrong today, and what a better system looks like."),
 ("Layer 1", "Core", "#D98200", "p2", INK, INK, [3, 4, 5, 6, 7], "The small center that holds the facts and never forgets one."),
 ("Layer 2", "Customers", LEAF, "p3", INK, INK, [8, 9, 10], "Who can have an account, and how it stays yours."),
 ("Layer 3", "Products", "#1E86B5", "p4", INK, INK, [11, 12, 13], "Fees, loans, invoices and taxes, outside the core."),
 ("Layer 4", "Connections", "#8A5BB5", "p7", INK, INK, [14, 15], "Open servers, other banks and other currencies."),
 ("Layer 5", "Apps", PLUM, "p5", WHITE, WHITE, [16], "The doors that people use every day."),
 ("Checking", "Proof beside All Layers", INK, "p6", WHITE, WHITE, [17, 18, 19], "Audit, logs and AI. They read, and never write."),
 ("Closing", "The Beginning", "#D4483A", "p8", INK, INK, [20], "How to start, how to test, and who may change the rules."),
]
TIGHT = {2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20}
DENSE = {2, 3, 7, 11, 13, 15, 19}  # a little smaller, so no page ends almost empty


def chrome(page, pdf):
    exe = next((e for e in ("google-chrome", "chromium", "chromium-browser", "chrome") if shutil.which(e)), None)
    if not exe:
        sys.exit("Google Chrome or Chromium is missing")
    subprocess.run([exe, "--headless", "--no-sandbox", "--no-pdf-header-footer", "--print-to-pdf=" + pdf, page],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read(path):
    """Title and text of one file."""
    first, rest = open(path, encoding="utf-8").read().split("\n", 1)
    return re.sub(r"^# (?:[0-9A-Z]+\. )?", "", first), rest


def md(text):
    return subprocess.run(["pandoc", "-f", "markdown-tex_math_dollars-implicit_figures+pipe_tables", "-t", "html",
                           "--no-highlight", "--shift-heading-level-by=1"],
                          input=text, capture_output=True, text=True, check=True).stdout


ICON = f'<svg viewBox="0 0 54 50">{oldpc(27, 47, 1)}</svg>'
used, number = set(), [0]


def body(text):
    def picture(m):
        key = m.group(1)
        if key not in figs.F or key in used:
            sys.exit(f"picture {key}: unknown, or used twice")
        used.add(key); number[0] += 1
        return f'<figure class="{key}">{figs.F[key][0]}<figcaption><b>Figure {number[0]}.</b> {m.group(2)}</figcaption></figure>'
    h = md(text)
    h = re.sub(r'<p><img\s+src="../figures/(\w+)\.png"\s+alt="(.*?)"\s*/></p>', picture, h, flags=re.S)
    if "<img" in h:
        sys.exit("a picture was not placed")
    return re.sub(r"<blockquote>\s*<p><strong>Old systems get this wrong</strong></p>(.*?)</blockquote>",
                  lambda m: f'<div class="old">{ICON}<b class="ol">Old systems get this wrong</b>{m.group(1)}</div>', h, flags=re.S)


def figures():
    """One page per picture, then one PNG per page."""
    os.makedirs(OUT, exist_ok=True)
    css, pages = open(HERE + "/fonts.css").read(), ""
    keys = sorted(figs.F)
    for k in keys:
        w, h = map(float, re.search(r'viewBox="-3 -3 (\d+) (\d+)"', figs.F[k][0]).groups())
        css += f"@page {k}{{size:{w}px {h}px;margin:0}}.{k}{{page:{k};width:{w}px;height:{h}px;overflow:hidden;break-after:page}}"
        pages += f'<div class="{k}">{figs.F[k][0]}</div>'
    page = OUT + "/figures.html"
    open(page, "w", encoding="utf-8").write(f'<meta charset="utf-8"><style>{css}body{{margin:0;font-family:Bri}}svg{{display:block;width:100%;font-family:Bri}}</style>{pages}')
    chrome(page, OUT + "/figures.pdf")
    for f in glob.glob(OUT + "/fig-*.png"):
        os.remove(f)
    subprocess.run(["pdftoppm", "-r", "190", "-png", OUT + "/figures.pdf", OUT + "/fig"], check=True)
    made = sorted(glob.glob(OUT + "/fig-*.png"))
    if len(made) != len(keys):
        sys.exit(f"{len(keys)} pictures but {len(made)} pages")
    os.makedirs(ROOT + "/figures", exist_ok=True)
    for k, f in zip(keys, made):
        shutil.move(f, f"{ROOT}/figures/{k}.png")
    print(len(keys), "pictures")


def book(pages, mark):
    used.clear(); number[0] = 0
    M = lambda i: f'<span class="mk">QZ{i}QZ</span>' if mark else ""
    chapters = {int(os.path.basename(f)[:2]): f for f in glob.glob(ROOT + "/chapters/*.md")}
    if sorted(chapters) != [0] + [c for p in PARTS for c in p[6]]:
        sys.exit("the chapters and PARTS in build.py do not match")
    toc, main, css2 = [], "", ""
    row = lambda n, t, key: f'<p><span class="n">{n}</span><span>{t}</span><i></i><span class="pg">{pages.get(key, "")}</span></p>'
    for i, (label, title, col, pic, tc, sc, chs, line) in enumerate(PARTS, 1):
        css2 += f"@page part{i}{{@bottom-center{{content:counter(page);color:{col};font:700 9.5pt Bri}}@bottom-left{{content:'{label}: {title}';color:#6A7F90;font:500 8pt Bri}}}}\n.part{i}{{page:part{i};--c:{col}}}\n"
        toc.append(f'<div class="tp" style="--c:{col}"><b>{label}: {title}</b>')
        main += f'<section class="full op" style="color:{sc}">{art.A_[pic]}<div class="ot"><div class="pn">{label}</div><h1>{title}</h1><p>{line}</p></div></section>'
        for n in chs:
            t, text = read(chapters[n])
            toc.append(row(n, t, str(n)))
            main += f'<section class="ch part{i}{" tight" if n in TIGHT else ""}{" dense" if n in DENSE else ""}">{M(n)}<header><div class="num">{n}</div><h2>{t}</h2></header>{body(text)}</section>'
        toc.append("</div>")
    if used != set(figs.F) - {"map"}:
        sys.exit(f"pictures without a place: {set(figs.F) - used - {'map'}}")
    toc.append('<div class="tp" style="--c:#16324A"><b>Appendices</b>')
    for f in sorted(glob.glob(ROOT + "/appendices/?-*.md")):
        t, text = read(f); k = os.path.basename(f)[0].upper()
        toc.append(row(k, t, "A" + k))
        main += f'<section class="ch appx">{M("A" + k)}<header><div class="num">{k}</div><h2>{t}</h2></header>{md(text)}</section>'
    t, text = read(ROOT + "/appendices/still-open-and-sources.md")
    toc.append(row("", "Still open, and sources", "S") + "</div>")
    main += f'<section class="ch appx last">{M("S")}<h2>{t}</h2>{md(text)}</section>'
    why, pre = read(chapters[0])
    css=open(HERE+'/fonts.css').read()+css2+"""
@page{size:170mm 240mm;margin:17mm 20mm 19mm 20mm}
@page full{margin:0;@bottom-center{content:none}@bottom-left{content:none}}
@page front{@bottom-center{content:none}}
@page app{@bottom-center{content:counter(page);color:#16324A;font:700 9.5pt Bri}@bottom-left{content:'Appendices';color:#6A7F90;font:500 8pt Bri}}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:400 10.4pt/1.46 Ser;color:#1D2B36}
svg{display:block;width:100%;font-family:Bri}
.full{page:full;width:170mm;height:240mm;position:relative;overflow:hidden;break-after:page}
.full svg{width:170mm;height:240mm}
.ot{position:absolute;left:20mm;right:20mm;top:20mm;font-family:Bri}
.pn{font-size:15pt;font-weight:600}.ot h1{font-size:43pt;line-height:1;margin:2mm 0 4mm;font-weight:800;letter-spacing:-.02em}.ot p{font-size:13pt;line-height:1.35;margin:0;max-width:104mm;font-weight:500}
.ch{break-before:page;position:relative}.appx{page:app;--c:#16324A}
.mk{position:absolute;font-size:2pt;top:0;right:0;color:#fff}
header{display:flex;gap:5mm;align-items:flex-start;margin:0 0 5mm;break-after:avoid;break-inside:avoid}
.num{font:800 30pt/1 Bri;color:#fff;background:var(--c);min-width:17mm;height:17mm;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:21pt;flex:none}
h2{font:800 22pt/1.12 Bri;margin:0;color:#16324A;letter-spacing:-.01em;padding-top:2.2mm;text-wrap:balance}
h3{font:800 15pt/1.2 Bri;color:var(--c);margin:6mm 0 1.8mm;break-after:avoid}h4{font:700 11.4pt/1.25 Bri;color:#16324A;margin:4.4mm 0 1.2mm;break-after:avoid}h3+h4{margin-top:2mm}
p{margin:0 0 2.8mm;orphans:3;widows:3}ul,ol{margin:0 0 3mm;padding-left:5.5mm}li{margin:0 0 1.3mm;break-inside:avoid}li::marker{color:var(--c);font-family:Bri;font-weight:700}li p{margin:0}
header+p{font-size:12pt;line-height:1.45}
a{color:#1E6F98;text-decoration:underline;text-decoration-thickness:.6px;text-underline-offset:2px;overflow-wrap:anywhere}
figure{margin:3.8mm 0 4.2mm;break-inside:avoid}figcaption{font:500 8.8pt/1.38 Bri;color:#4C6070;margin-top:2.4mm}figcaption b{color:var(--c)}
.rings svg{width:92%;margin:auto}.doors svg{width:86%;margin:auto}.link svg,.owners svg{width:90%;margin:auto}.rules svg{width:78%;margin:auto}.freeze svg{width:86%;margin:auto}.cost svg{width:88%;margin:auto}
table{border-collapse:collapse;width:100%!important;font:500 8.9pt/1.35 Bri;margin:3mm 0 4.5mm;break-inside:avoid}col{width:auto!important}
th{text-align:left;font-weight:700;border-bottom:1.6pt solid var(--c);padding:1.4mm 2.2mm 1.4mm 0;color:#16324A}td{border-bottom:.5pt solid #D5DEE5;padding:1.5mm 2.2mm 1.5mm 0;vertical-align:top}td:first-child{font-weight:700;color:#16324A}
.appx table{break-inside:auto;font-size:8.5pt}.appx tr{break-inside:avoid}.appx thead{display:table-header-group}.appx td{overflow-wrap:anywhere;padding-block:.25mm}.appx tr{line-height:1.25}.appx td:first-child{white-space:nowrap;padding-right:5mm}
pre{font:400 6.7pt/1.4 'JetBrains Mono','DejaVu Sans Mono',monospace;font-variant-ligatures:none;font-feature-settings:'liga' 0,'calt' 0;background:#F2F5F8;border-radius:2mm;padding:3.5mm 4mm;margin:3mm 0;white-space:pre-wrap;box-decoration-break:clone}
pre code{font:inherit}
.front{page:front;break-before:page}
.title h1{font:800 40pt/1 Bri;margin:38mm 0 4mm;color:#16324A;letter-spacing:-.02em}.title h2{font-size:18pt;color:#D98200;font-weight:600;padding:0}.title .au{font:700 16pt/1.2 Bri;margin:9mm 0 0;color:#16324A}.title .v{font:500 10pt/1.5 Bri;margin-top:76mm;color:#4C6070;max-width:104mm}
.toc>h2{margin-bottom:3mm;padding:0}.tp{border-left:2.6mm solid var(--c);padding:0 0 0 4mm;margin:0 0 1.7mm;break-inside:avoid;font-family:Bri}.tp b{font-size:10pt;line-height:1.3;display:block;color:#16324A}
.tp p{display:flex;gap:2mm;margin:0;font-size:8.6pt;line-height:1.24;font-weight:500}.tp .n{width:5.5mm;color:#6A7F90;font-weight:700;flex:none}.tp i{flex:1;border-bottom:1px dotted #A9B8C4;margin-bottom:1.1mm}.pg{font-weight:700}
.tight{font-size:9.8pt;line-height:1.39}.tight header{margin-bottom:3.5mm}.tight figure{margin:2.8mm 0 3.2mm}.tight figure svg{width:80%;margin:auto}.tight h3{margin-top:4.6mm;font-size:14pt}.tight h4{margin-top:3.6mm}.tight table{margin:2mm 0 3mm}.tight td{padding-block:1mm}.tight li{margin-bottom:.9mm}.tight .old{margin:3.5mm 0 3mm}
.doors svg{width:68%!important}.cost svg{width:70%!important}.engine svg,.merkle svg{width:78%!important}.link svg,.fee svg,.t1 svg{width:80%!important}.rules svg,.owners svg,.hash svg,.invoice svg,.profit svg{width:92%!important}.bytes svg,.exchange svg{width:88%!important}
.old{background:#F6F1E6;border:1.2pt solid #CDBF9F;border-radius:3mm;padding:2.6mm 4mm 2.6mm 21mm;margin:5mm 0 4mm;position:relative;min-height:17mm;break-inside:avoid;font:500 9.2pt/1.4 Bri;color:#4A4232}.old svg{position:absolute;left:3.5mm;top:2.4mm;width:13.5mm}.old .ol{display:block;font-weight:800;font-size:10pt;color:#8A4B12;margin-bottom:.6mm}.old p{margin:0}
.pref{--c:#D98200}.pref h2{font-size:26pt;padding:0;margin-bottom:5mm}.pref figure{margin-top:0}
.mapp{--c:#D98200}.mapp h2{font-size:20pt;padding:0;margin-bottom:4mm}.mapp svg{width:117mm;margin:auto}
.dense{font-size:9.4pt;line-height:1.36}.dense p{margin-bottom:2.2mm}.dense li{margin-bottom:.6mm}.dense h3{margin-top:4mm}.dense h4{margin-top:3mm}.dense figure svg{width:72%!important}.dense .bytes svg{width:78%!important}.dense .profit svg{width:56%!important}.dense td{padding-block:.75mm}.savefirst svg,.corestore svg{width:92%!important}.last{--c:#16324A}.last h2{margin:0 0 4mm}.last ul+h2{margin-top:6mm}.last{font-size:8.8pt;line-height:1.33}.last li{margin-bottom:.8mm}
"""
    note = VERSION + ". Many numbers are targets, estimates or examples. They must still be tested. The page “Still Open” lists what only a lawyer or a prototype can answer.<br><br>© 2026 Sourav Sahu. License: CC BY-SA 4.0. You may share and change this book if you name the author and keep the same license.<br>github.com/sksSourav/core-banking-book"
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="Sourav Sahu"><title>Core Banking: Zero-Cost Credit &amp; Debit</title><style>{css}</style></head><body>
<section class="full">{art.A_['cover']}</section>
<section class="front title"><h1>Core Banking</h1><h2>Zero-Cost Credit &amp; Debit<br>Almost zero. At scale. Immutable.</h2><p class="au">Sourav Sahu</p><p class="v">{note}</p></section>
<section class="front pref"><h2>{why}</h2><figure>{art.pref()}</figure>{md(pre)}</section>
<section class="front toc"><h2>Contents</h2>{''.join(toc)}</section>
<section class="front mapp"><h2>The Whole System on One Page</h2>{figs.F['map'][0]}</section>
{main}</body></html>"""


def build():
    os.makedirs(OUT, exist_ok=True)
    page, pages = OUT + "/book.html", {}
    for mark in (True, False):  # the first run finds the page numbers
        open(page, "w", encoding="utf-8").write(book(pages, mark))
        chrome(page, PDF)
        if mark:
            text = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
            for i, p in enumerate(text.split("\f"), 1):
                for m in re.findall(r"QZ(\w+?)QZ", p):
                    pages.setdefault(m, i)
    print("made", PDF)


if __name__ == "__main__":
    figures() if sys.argv[1:] == ["figures"] else build()
