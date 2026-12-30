"""Makes the files for Amazon KDP.

  python3 tools/kdp.py            the paperback, its cover, and the Kindle book, in build/kdp/

Needs the same programs as build.py, and also: pip install fonttools brotli pillow pikepdf
Sizes and margins follow the KDP help pages of December 2026.
"""
import base64, glob, html, io, os, re, shutil, subprocess, sys, zipfile
import build, art, figs
from lib import *
from PIL import Image

ROOT, OUT = build.ROOT, build.ROOT + "/build/kdp"
TMP = OUT + "/parts"
IN = 25.4
TRIM_W, TRIM_H, BLEED = 6.69 * IN, 9.61 * IN, .125 * IN   # 170 x 244 mm, a KDP size
PAGE_W, PAGE_H = TRIM_W + BLEED, TRIM_H + 2 * BLEED        # KDP: no bleed at the fold
SPINE = .002347 * IN                                       # per page, premium color paper
INSIDE, OUTSIDE = 20, 20                                   # mm, from the trim
LEAST = 7.1                                                # points; KDP wants 7 or more
TITLE, SUB, AUTHOR = "Core Banking", "Zero-Cost Credit & Debit", "Sourav Sahu"
REPO = "https://github.com/sksSourav/core-banking-book"
OPEN = re.compile(r'#[0-9A-Fa-f]{8}"|opacity')             # see-through colours


def fonts():
    """The two fonts with fixed weights, so the PDF holds normal fonts."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont as fix
    css = ""
    for fam, sty, data in re.findall(r"@font-face\{font-family:(\w+);font-style:(\w+);.*?base64,([^)]+)\)", open(build.HERE + "/fonts.css").read(), re.S):
        for w in ((400, 500, 600, 700, 800) if fam == "Bri" else (400, 700)):
            f = fix(TTFont(io.BytesIO(base64.b64decode(data))), {"wght": w})
            for n in f["name"].names:  # every weight gets its own name
                if n.nameID in (1, 4, 6, 16):
                    n.string = f"{fam}{w}{sty}"
            f.flavor = None; b = io.BytesIO(); f.save(b)
            css += f"@font-face{{font-family:{fam};font-style:{sty};font-weight:{w};src:url(data:font/ttf;base64,{base64.b64encode(b.getvalue()).decode()})}}\n"
    return css


def paint(name, svg, w, h, dpi, css, grow=0):
    """Draws one picture as pixels. w and h in mm. The page is a little larger and then cut, so no edge stays white."""
    page, pdf, out = f"{TMP}/{name}.html", f"{TMP}/{name}.pdf", f"{TMP}/{name}"
    open(page, "w", encoding="utf-8").write(f'<meta charset="utf-8"><style>{css}@page{{size:{w + 2}mm {h + 2}mm;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:Bri}}svg{{display:block;font-family:Bri}}.one{{width:{w + grow}mm;height:{h + grow}mm;overflow:hidden;position:relative}}.one>svg:not([style]){{width:{w + grow}mm;height:{h + grow}mm}}</style><div class="one">{svg}</div>')
    build.chrome(page, pdf)
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile", pdf, out], check=True)
    with Image.open(out + ".png") as im:
        im.crop((0, 0, round(w * dpi / IN), round(h * dpi / IN))).save(out + ".png")
    return out + ".png"


def wide(key):
    """Width of a drawing in percent of the text, so its smallest letters stay readable."""
    size = min(float(x) for x in re.findall(r'font-size="([\d.]+)"', figs.F[key][0]))
    full = size * (TRIM_W - INSIDE - OUTSIDE) / 566 * 72 / IN
    return min(100, max(80, LEAST / full * 100))


def sources():
    text = open(ROOT + "/appendices/still-open-and-sources.md", encoding="utf-8").read()
    return {u: i for i, u in enumerate(re.findall(r"^- .*<(https?://[^>]+)>$", text, re.M), 1)}


def paper_links(h):
    """Nobody can click on paper: a link becomes a number in the list of sources."""
    src = sources()
    def one(m):
        u, t = html.unescape(m.group(1)), m.group(2)
        if re.sub(r"^https?://", "", u) == re.sub(r"^https?://|<[^>]+>", "", t):
            return f'<span class="url">{re.sub(r"^https?://", "", t)}</span>'
        if u.endswith("layers.sql"):
            return f"<b>{t}</b>, in the book’s repository"
        if u not in src:
            sys.exit("a link without a source: " + u)
        return f'{t}&nbsp;<span class="ref">[{src[u]}]</span>'
    return re.sub(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', one, h, flags=re.S)


def plain(pdf):
    """Takes out the color profiles, because KDP does not want them."""
    import pikepdf
    with pikepdf.open(pdf, allow_overwriting_input=True) as d:
        for o in d.objects:
            if isinstance(o, pikepdf.Stream) and o.get("/Subtype") == "/Image" and isinstance(o.get("/ColorSpace"), pikepdf.Array):
                if o.ColorSpace[0] == "/ICCBased":
                    o.ColorSpace = {3: pikepdf.Name.DeviceRGB, 1: pikepdf.Name.DeviceGray}[int(o.ColorSpace[1].N)]
        for p in d.pages:  # cut the extra mm on the right and at the bottom
            top = float(p.MediaBox[3])
            p.MediaBox = [0, top - PAGE_H / IN * 72, PAGE_W / IN * 72, top]
            for k in ("/CropBox", "/TrimBox", "/BleedBox", "/ArtBox"):
                if k in p:
                    del p[k]
        if len(d.pages) % 2:  # every sheet has two sides
            d.add_blank_page(page_size=(PAGE_W / IN * 72, PAGE_H / IN * 72))
        d.docinfo["/Title"], d.docinfo["/Author"] = f"{TITLE}: {SUB}", AUTHOR
        d.save(pdf)


def paperback():
    css = fonts()
    figure = {}
    for k, (s, *_) in figs.F.items():
        if k == "bytes":
            s = s.replace('font-size="10.5"', 'font-size="11"')
        if OPEN.search(s):
            w, h = map(float, re.search(r'viewBox="-3 -3 (\d+) (\d+)"', s).groups())
            s = f'<img src="{paint(k, s, 130, 130 * h / w, 600, css)}" alt="">'
        figure[k] = s
    icon = f'<img src="{paint("icon", build.ICON, 54, 50, 600, css)}" alt="">'
    pref = art.pref()
    pref_img = f'<img src="{paint("pref", pref, 130, 130 * 196 / 560, 600, css)}" alt="">'
    opening = {}
    for k, s in art.A_.items():
        if k != "cover":
            png = paint(k, s, PAGE_W + 1, PAGE_H + 1, 400, css, 1)
            Image.open(png).convert("RGB").save(png[:-3] + "jpg", quality=94, subsampling=0)
            opening[k] = png[:-3] + "jpg"
    extra = f"""
@page{{size:{PAGE_W + 1:.3f}mm {PAGE_H + 1:.3f}mm}}
@page:right{{margin:{17 + BLEED:.3f}mm {OUTSIDE + BLEED + 1:.3f}mm {20 + BLEED:.3f}mm {INSIDE}mm}}
@page:left{{margin:{17 + BLEED:.3f}mm {INSIDE + 1}mm {20 + BLEED:.3f}mm {OUTSIDE + BLEED:.3f}mm}}
@page full:right{{margin:0}}@page full:left{{margin:0}}
body{{color:#000}}
.full,.full img{{width:{PAGE_W + 1:.3f}mm;height:{PAGE_H + 1:.3f}mm;display:block}}
.ot{{top:{20 + BLEED:.3f}mm}}.even .ot{{left:{20 + BLEED:.3f}mm;right:20mm}}
figure img{{display:block;width:100%}}
td{{border-bottom-width:.75pt!important}}pre{{font-size:7.1pt}}
.old img{{position:absolute;left:3.5mm;top:2.4mm;width:13.5mm}}
p:has(+table){{break-after:avoid}}.ot p{{max-width:122mm}}
.url{{overflow-wrap:anywhere}}.ref{{font:600 7.6pt Bri;color:#4C6070}}
.last ul.src{{list-style:none;padding:0;counter-reset:s}}.last ul.src li{{counter-increment:s;padding-left:8mm;position:relative}}.last ul.src li::before{{content:'['counter(s)']';position:absolute;left:0;font:600 8pt/1.45 Bri;color:#4C6070}}
.title h1{{margin-top:52mm}}.imprint{{font:400 9.4pt/1.5 Ser;padding-top:70mm}}.imprint b{{font-family:Bri}}.imprint p{{max-width:118mm}}
.c3,.c13,.c19{{font-size:9.2pt;line-height:1.31}}.c3 p,.c13 p,.c19 p{{margin-bottom:1.9mm}}.c3 h4,.c13 h4,.c19 h4{{margin:2.4mm 0 .8mm}}.c3 figure,.c13 figure,.c19 figure{{margin:2mm 0 2.4mm}}.c3 .old,.c13 .old,.c19 .old{{margin:2.6mm 0 2mm}}.c13 p,.c13 ul{{margin-bottom:1.4mm}}.c13{{font-size:9pt;line-height:1.25}}.c13 h3{{margin-top:3.4mm}}.c13 td{{padding-block:.2mm}}.c13 th{{padding-block:.4mm}}.c13 table{{font-size:8.5pt;line-height:1.25}}.c13 figcaption{{margin-top:1.2mm}}.c13 table{{margin:1.4mm 0 2mm}}.c13 li{{margin-bottom:.4mm}}.cA pre{{line-height:1.27}}
.last{{font-size:8.6pt;line-height:1.3}}.last li{{margin-bottom:.6mm}}
.mapp svg,.mapp img{{width:122mm!important;margin:auto}}
"""
    for k in figs.F:
        extra += f"figure.{k}.{k}.{k}>svg,figure.{k}.{k}.{k}>img{{width:{wide(k):.0f}%!important;margin:auto}}\n"
    front = f"""<section class="front title"><h1>{TITLE}</h1><h2>{SUB.replace('&', '&amp;')}<br>Almost zero. At scale. Immutable.</h2><p class="au">{AUTHOR}</p></section>
<section class="front imprint"><p><b>{TITLE}: {SUB.replace('&', '&amp;')}</b><br>{build.VERSION}</p><p>© 2026 {AUTHOR}</p>
<p>This book has the license Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). You may share and change it, if you name the author, say what you changed, and give your version the same license. The full license is at creativecommons.org/licenses/by-sa/4.0</p>
<p>Many numbers in this book are targets, estimates or examples. They must still be tested. The page “Still Open” lists what only a lawyer or a prototype can answer. The software is for testing, not for real money. Nothing here is legal or financial advice.</p>
<p>A number such as [3] points to the list of sources on the last pages.</p>
<p>Corrections and ideas are welcome at<br>github.com/sksSourav/core-banking-book</p></section>"""
    page, pdf, pages = TMP + "/paperback.html", OUT + "/paperback-interior.pdf", {}
    for mark in (True, False):
        h = build.book(pages, mark)
        for k, s in figs.F.items():
            h = h.replace(s[0], figure[k])
        h = h.replace(build.ICON, icon).replace(pref, pref_img)
        h = re.sub(r'<section class="ch ([^"]*)">((?:<span class="mk">\w+</span>)?<header><div class="num">(\w+)</div>)', r'<section class="ch \1 c\3">\2', h)
        n = [0]
        def full(m):
            n[0] += 1; key = f"P{n[0]}"
            side = " even" if pages.get(key, 1) % 2 == 0 else ""
            flag = f'<span class="mk">QZ{key}QZ</span>' if mark else ""
            return f'<section class="full op{side}" style="{m.group(1)}"><img src="{opening[build.PARTS[n[0] - 1][3]]}" alt="">{flag}<div class="ot">'
        h = re.sub(r'<section class="full op" style="([^"]+)"><svg.*?</svg><div class="ot">', full, h, flags=re.S)
        h = re.sub(r'<section class="full"><svg.*?</svg></section>\s*<section class="front title">.*?</section>', lambda m: front, h, flags=re.S)
        h = re.sub(r"@bottom-(center|left)\{content:(?!none)", r"@bottom-\1{vertical-align:top;padding-top:4mm;content:", h)
        h = re.sub(r"@font-face\{[^}]*\}", "", h).replace("<style>", "<style>" + css, 1).replace("</style>", extra + "</style>", 1)
        a, b = h.rsplit("<h3", 1)  # the list of sources
        h = paper_links(a + "<h3" + b.replace("<ul>", '<ul class="src">', 1))
        open(page, "w", encoding="utf-8").write(h)
        build.chrome(page, pdf)
        if mark:
            t = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
            for i, p in enumerate(t.split("\f"), 1):
                for m in re.findall(r"QZ(\w+?)QZ", p):
                    pages.setdefault(m, i)
    plain(pdf)
    count = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    print("paperback:", count, "pages")
    return count, css


BACK = """<h1>A payment is two lines in a book.</h1>
<p>One line takes money out of an account. The other line puts it into another account. Writing two lines costs almost nothing. So paying should cost almost nothing.</p>
<p>This book shows a design for that. It is called <b>Twolines</b>. It is written in simple English, with colourful drawings, for everyone who wants to know how money moves and how it could move better.</p>
<ul><li>Ten flaws in the current financial system</li><li>A ledger that can only grow, so nobody can quietly change the past</li><li>Fees at cost, with a public maximum</li><li>Accounts for everyone: a person, a couple, a child, an animal, a river</li><li>Limits on the people in power, and proof that anyone can check</li><li>Database tables, codes and speeds measured with the first software</li></ul>
<p class="end">Each layer in three steps: the idea, the benefits, and how it is built.</p>"""


def front_art():
    """The front, with the title written exactly as on Amazon."""
    return art.A_["cover"].replace("Zero-cost credit", "Zero-Cost Credit").replace("&amp; debit", "&amp; Debit")


def cover(count, css):
    """Back, spine and front as one picture at 600 dpi, in a PDF of the exact size."""
    spine = count * SPINE
    w, h = 2 * (TRIM_W + BLEED) + spine, PAGE_H
    x = BLEED + TRIM_W + spine                       # where the front begins
    front = front_art().replace("<svg", f'<svg style="position:absolute;left:{x:.3f}mm;top:0;width:{PAGE_W:.3f}mm;height:{h:.3f}mm"', 1)
    dots = G(0, 540, 1, art.stars(34, 11, 420))
    inner = f"""<style>.back{{position:absolute;left:{BLEED + 15:.3f}mm;top:{BLEED + 17:.3f}mm;width:{TRIM_W - 30:.3f}mm;color:#fff;font:400 11.6pt/1.5 Ser}}
.back h1{{font:800 25pt/1.12 Bri;color:#F6A821;margin:0 0 6mm;letter-spacing:-.01em}}.back p{{margin:0 0 3.6mm}}.back ul{{margin:5mm 0;padding:0;list-style:none;font:500 11pt/1.4 Bri}}.back li{{margin:0 0 2.1mm;padding-left:7mm;position:relative}}.back li::before{{content:'';position:absolute;left:0;top:1.5mm;width:3mm;height:3mm;border-radius:50%;background:#F6A821}}.back li:nth-child(2n)::before{{background:#EE5D4A}}.back li:nth-child(3n)::before{{background:#2FA36B}}.back .end{{font:600 11pt/1.4 Bri;color:#FEEFCF}}
</style>
<div style="position:absolute;inset:0;background:{INK}"></div><svg viewBox="0 0 680 960" preserveAspectRatio="xMidYMid slice" style="position:absolute;left:0;top:0;width:{x:.3f}mm;height:{h:.3f}mm;opacity:.5">{dots}</svg>{front}
<div class="back">{BACK}</div>
<svg style="position:absolute;left:{BLEED + 13:.3f}mm;bottom:{BLEED + 12:.3f}mm;width:80mm" viewBox="0 0 312 112">{person(30, 108, 1.15, COR, "#8A5638", kind=1)}{person(72, 108, .75, SAF, "#8A5638")}{elephant(140, 108, 1.1)}{person(228, 108, 1.15, PLUM)}{person(272, 108, 1.15, LEAF, "#E0A878", kind=2)}{coin(51, 12, 9)}{coin(250, 12, 9)}</svg>"""
    png = paint("cover", inner, w, h, 600, css, 1)
    im = Image.open(png).convert("RGB")
    im.save(TMP + "/cover.jpg", quality=95, subsampling=0)
    import pikepdf
    d = pikepdf.new()
    size = [0, 0, w / IN * 72, h / IN * 72]
    page = d.add_blank_page(page_size=size[2:])
    pic = pikepdf.Stream(d, open(TMP + "/cover.jpg", "rb").read(), Type=pikepdf.Name.XObject, Subtype=pikepdf.Name.Image, Width=im.width, Height=im.height,
                         ColorSpace=pikepdf.Name.DeviceRGB, BitsPerComponent=8, Filter=pikepdf.Name.DCTDecode)
    page.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(I=pic))
    page.Contents = d.make_stream(f"q {size[2]:.4f} 0 0 {size[3]:.4f} 0 0 cm /I Do Q".encode())
    d.docinfo["/Title"], d.docinfo["/Author"] = f"{TITLE}: {SUB}", AUTHOR
    d.save(OUT + "/paperback-cover.pdf")
    print(f"cover: {w / IN:.3f} x {h / IN:.3f} inches, spine {spine / IN:.3f} inches, {im.width / (w / IN):.0f} dpi")


STYLE = """body{margin:0;line-height:1.5}
h1{font-size:1.7em;line-height:1.2;margin:1em 0 .8em;text-align:left}h2{font-size:1.3em;margin:1.5em 0 .5em;text-align:left}h3{font-size:1.1em;margin:1.2em 0 .4em;text-align:left}h4{font-size:1em;margin:1em 0 .3em}
h1,h2,h3,h4{font-family:sans-serif;page-break-after:avoid;break-after:avoid}
p{margin:0 0 .8em}ul,ol{margin:0 0 .9em;padding-left:1.5em}li{margin-bottom:.4em}li p{margin:0}
figure{margin:1.2em 0;page-break-inside:avoid;break-inside:avoid}figure img{display:block;width:100%}figcaption{font-size:.85em;margin-top:.5em}
table{border-collapse:collapse;width:100%;margin:.8em 0 1.2em;font-size:.88em}th{text-align:left;border-bottom:2px solid #16324A;padding:.35em .6em .35em 0}td{border-bottom:1px solid #999;padding:.35em .6em .35em 0;vertical-align:top}
.old{border:2px solid #B9A67C;padding:.7em .9em;margin:1.2em 0;page-break-inside:avoid;break-inside:avoid}.old p{margin:0}.old p.ol{font-weight:bold;font-family:sans-serif;margin:0 0 .3em}
pre{font-family:monospace;font-size:.72em;line-height:1.35;white-space:pre-wrap}
.part{text-align:center;page-break-before:always}.part img{display:block;width:100%}.num{font-family:sans-serif;font-size:.9em;margin:1.2em 0 0}.title{text-align:center;margin-top:3em}.title p{text-align:center}
nav ol{list-style:none;padding-left:0}nav ol ol{padding-left:1.2em}.map img{width:100%}
"""


def page(title, body, kind=""):
    return f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">
<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>
<body{f' epub:type="{kind}"' if kind else ""}>{body}</body></html>"""


def small(png, to, width, colors=0):
    im = Image.open(png).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if colors:
        im.quantize(colors, dither=Image.Dither.NONE).save(to, optimize=True)
    else:
        im.save(to, quality=85)


def kindle(css):
    """A book with text that fits every screen (EPUB 3), and its cover picture."""
    put = {}                                         # name in the book: bytes
    def image(name, path):
        put[name] = open(path, "rb").read()
    chapters = {int(os.path.basename(f)[:2]): f for f in glob.glob(ROOT + "/chapters/*.md")}
    apps = sorted(glob.glob(ROOT + "/appendices/?-*.md"))
    file_of = {str(n): f"c{n:02d}.xhtml" for n in chapters if n} | {os.path.basename(f)[0].upper(): f"app-{os.path.basename(f)[0]}.xhtml" for f in apps}
    number = [0]

    def text(source, own=""):
        h = build.md(source).replace("<colgroup>", "").replace("</colgroup>", "")
        h = re.sub(r'<col style="[^"]*"\s*/>\s*', "", h)
        h = re.sub(r' style="text-align: (left|right|center);"', "", h)
        def picture(m):
            key = m.group(1); number[0] += 1
            w, hh = map(float, re.search(r'viewBox="-3 -3 (\d+) (\d+)"', figs.F[key][0]).groups())
            small(paint("k-" + key, figs.F[key][0], 150, 150 * hh / w, 300, css), f"{TMP}/k-{key}-s.png", 1500, 128)
            image(f"{key}.png", f"{TMP}/k-{key}-s.png")
            return f'<figure><img src="{key}.png" alt="{m.group(2)}"/><figcaption><b>Figure {number[0]}.</b> {m.group(2)}</figcaption></figure>'
        h = re.sub(r'<p><img\s+src="../figures/(\w+)\.png"\s+alt="(.*?)"\s*/></p>', picture, h, flags=re.S)
        h = re.sub(r"<blockquote>\s*<p><strong>Old systems get this wrong</strong></p>(.*?)</blockquote>", r'<div class="old"><p class="ol">Old systems get this wrong</p>\1</div>', h, flags=re.S)
        h = re.sub(r' id="[^"]*"', "", h).replace('href="layers.sql"', f'href="{REPO}/blob/main/appendices/layers.sql"')
        def jump(m):
            to = file_of.get(m.group(2))
            return m.group(0) if not to or m.group(2) == own else f'<a href="{to}">{m.group(0)}</a>'
        parts = re.split(r"(<a\s.*?</a>|<pre.*?</pre>|<h\d.*?</h\d>|<[^>]+>)", h, flags=re.S)
        return "".join(re.sub(r"\b([Cc]hapter|[Aa]ppendix) (\d+|[A-F])\b", jump, p) if i % 2 == 0 else p for i, p in enumerate(parts))

    pages, nav = [], []                              # (file, xhtml)
    esub = SUB.replace("&", "&amp;")
    pages.append(("title.xhtml", page(TITLE, f'<div class="title"><h1 style="text-align:center">{TITLE}</h1><p><b>{esub}</b></p><p>Almost zero. At scale. Immutable.</p><p>{AUTHOR}</p></div>', "titlepage")))
    pages.append(("imprint.xhtml", page("About this edition", f"""<p><b>{TITLE}: {esub}</b><br/>{build.VERSION}</p><p>© 2026 {AUTHOR}</p>
<p>This book has the license <a href="https://creativecommons.org/licenses/by-sa/4.0/">Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)</a>. You may share and change it, if you name the author, say what you changed, and give your version the same license.</p>
<p>Many numbers in this book are targets, estimates or examples. They must still be tested. The page “Still Open” lists what only a lawyer or a prototype can answer. The software is for testing, not for real money. Nothing here is legal or financial advice.</p>
<p>Corrections and ideas are welcome in <a href="{REPO}">the book’s repository</a>.</p>""", "copyright-page")))
    why, pre = build.read(chapters[0])
    small(paint("k-pref", art.pref(), 150, 150 * 196 / 560, 300, css), TMP + "/k-pref-s.png", 1500, 128); image("pref.png", TMP + "/k-pref-s.png")
    pages.append(("why.xhtml", page(why, f'<h1>{why}</h1><figure><img src="pref.png" alt="People, an elephant and a shop send coins to each other"/></figure>{text(pre)}')))
    s = figs.F["map"][0]
    small(paint("k-map", s, 150, 150 * 890 / 566, 300, css), TMP + "/k-map-s.png", 1500, 128); image("map.png", TMP + "/k-map-s.png")
    pages.append(("map.xhtml", page("The Whole System on One Page", '<h1>The Whole System on One Page</h1><div class="map"><img src="map.png" alt="The five layers from the apps to the core, with fee servers, witnesses, auditors, open servers and the AI layer around them"/></div>')))
    nav += [("why.xhtml", why, []), ("map.xhtml", "The Whole System on One Page", [])]
    for i, (label, title, col, pic, tc, sc, chs, line) in enumerate(build.PARTS, 1):
        small(paint("k-" + pic, art.A_[pic], 150, 150 * 960 / 680, 220, css, 1), f"{TMP}/k-{pic}.jpg", 1000)
        im = Image.open(f"{TMP}/k-{pic}.jpg"); im.crop((0, round(im.height * .27), im.width, im.height)).save(f"{TMP}/k-{pic}.jpg", quality=85)
        image(f"{pic}.jpg", f"{TMP}/k-{pic}.jpg")
        pages.append((f"part{i}.xhtml", page(f"{label}: {title}", f'<div class="part"><p class="num">{label}</p><h1 style="text-align:center">{title}</h1><p>{line}</p><img src="{pic}.jpg" alt=""/></div>', "part")))
        kids = []
        for n in chs:
            t, src = build.read(chapters[n])
            pages.append((file_of[str(n)], page(t, f'<p class="num">Chapter {n}</p><h1>{t}</h1>{text(src, str(n))}', "chapter")))
            kids.append((file_of[str(n)], f"{n}. {t}", []))
        nav.append((f"part{i}.xhtml", f"{label}: {title}", kids))
    kids = []
    for f in apps:
        t, src = build.read(f); k = os.path.basename(f)[0].upper()
        pages.append((file_of[k], page(t, f'<p class="num">Appendix {k}</p><h1>{t}</h1>{text(src, k)}', "appendix")))
        kids.append((file_of[k], f"{k}. {t}", []))
    t, src = build.read(ROOT + "/appendices/still-open-and-sources.md")
    pages.append(("open.xhtml", page(t, f"<h1>{t}</h1>{text(src)}")))
    kids.append(("open.xhtml", "Still Open, and Sources", []))
    nav.append((kids[0][0], "Appendices", kids))
    if number[0] != 36:
        sys.exit(f"{number[0]} pictures in the Kindle book")
    tree = lambda L: "<ol>" + "".join(f'<li><a href="{f}">{html.escape(t)}</a>{tree(k) if k else ""}</li>' for f, t, k in L) + "</ol>"
    toc = page("Contents", f'<nav epub:type="toc" id="toc"><h1>Contents</h1>{tree(nav)}</nav><nav epub:type="landmarks" hidden="hidden"><ol><li><a epub:type="toc" href="nav.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="why.xhtml">Start</a></li></ol></nav>')
    pages.insert(2, ("nav.xhtml", toc))
    n, order = [0], {}
    def ncx(L):
        o = ""
        for f, t, k in L:
            n[0] += 1; o += f'<navPoint id="n{n[0]}" playOrder="{order.setdefault(f, len(order) + 1)}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{f}"/>{ncx(k)}</navPoint>'
        return o
    # the cover: 1600 x 2560, the size that Amazon asks for
    tall = front_art().replace('viewBox="0 0 680 960"', 'viewBox="0 -56 680 1088"').replace("><", f'><rect x="-20" y="-80" width="720" height="1140" fill="{INK}"/><', 1)
    img = Image.open(paint("k-cover", tall, 160, 256, 300, css, 1)).convert("RGB").resize((1600, 2560), Image.LANCZOS)
    img.save(OUT + "/kindle-cover.jpg", quality=93, subsampling=0, dpi=(300, 300)); image("cover.jpg", OUT + "/kindle-cover.jpg")
    uid = "urn:uuid:5b0c6a52-6f0e-4d0a-9d0b-2c0a7c1e2026"
    kinds = {"png": "image/png", "jpg": "image/jpeg"}
    man = "".join(f'<item id="{f[:-6]}" href="{f}" media-type="application/xhtml+xml"{" properties=" + chr(34) + "nav" + chr(34) if f == "nav.xhtml" else ""}/>' for f, _ in pages)
    man += "".join(f'<item id="i-{f.replace(".", "-")}" href="{f}" media-type="{kinds[f[-3:]]}"{" properties=" + chr(34) + "cover-image" + chr(34) if f == "cover.jpg" else ""}/>' for f in put)
    import datetime
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{TITLE}: {esub}</dc:title><dc:creator>{AUTHOR}</dc:creator><dc:language>en</dc:language><dc:rights>© 2026 {AUTHOR}, CC BY-SA 4.0</dc:rights>
<meta property="dcterms:modified">{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%M:%SZ}</meta><meta name="cover" content="i-cover-jpg"/></metadata>
<manifest><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="style.css" media-type="text/css"/>{man}</manifest>
<spine toc="ncx">{"".join(f'<itemref idref="{f[:-6]}"/>' for f, _ in pages)}</spine></package>"""
    with zipfile.ZipFile(OUT + "/kindle-book.epub", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="book/book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        z.writestr("book/book.opf", opf); z.writestr("book/style.css", STYLE)
        z.writestr("book/toc.ncx", f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{TITLE}</text></docTitle><navMap>{ncx(nav)}</navMap></ncx>')
        for f, x in pages:
            z.writestr("book/" + f, x)
        for f, b in put.items():
            z.writestr("book/" + f, b)
    print(f"kindle: {len(pages)} files, {os.path.getsize(OUT + '/kindle-book.epub') / 1e6:.1f} MB")


if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True)
    count, css = paperback()
    cover(count, css)
    kindle(css)
