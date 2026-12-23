# -*- coding: utf-8 -*-
"""
Translated copies of the site under /sq/ and /it/.

The English pages are the single source. After build.py has written them, this
module takes each page apart into text segments, looks every segment up in
build/i18n/<lang>/*.txt and writes the translated page to /<lang>/<same path>.
It also adds hreflang links and the language switcher to every page.

Translation files hold blocks separated by blank lines:

    = English segment
    Translated segment

Inline tags appear as numbered markers (<1>like this</1>); keep the numbers, the
order may change. A segment without a translation stays English and is listed at
the end of the build, so new English copy can never silently go missing.
"""

import glob
import html
import io
import json
import os
import re

import sitecfg as S

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

LANGS = ["sq", "it"]
LANG_NAMES = {"en": "English", "sq": "Shqip", "it": "Italiano"}
OG_LOCALE = {"sq": "sq_AL", "it": "it_IT"}

INLINE = {"a", "strong", "em", "b", "i", "code", "br", "abbr", "small", "sup", "u", "kbd"}
SKIP = {"script", "style", "svg"}
ATTRS = ("alt", "aria-label", "placeholder", "title", "data-name", "data-label")
META = {"description", "og:title", "og:description", "og:image:alt",
        "twitter:title", "twitter:description"}
LD_KEYS = {"name", "headline", "description", "text", "caption", "articleSection", "featureList"}

TOKEN = re.compile(r"(<!--.*?-->|<[^>]+>)", re.S)
TAG = re.compile(r"</?([a-zA-Z0-9]+)")
MARK = re.compile(r"<(/?)(\d+)(/?)>")

MONTHS = {
    "sq": ["janar", "shkurt", "mars", "prill", "maj", "qershor", "korrik", "gusht",
           "shtator", "tetor", "nëntor", "dhjetor"],
    "it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
           "agosto", "settembre", "ottobre", "novembre", "dicembre"],
}
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
             "September", "October", "November", "December"]

# Wording that build.py assembles around a name, a number or a date.
# {t} = the captured text translated, {r} = captured text as is, {d} = date.
_DATE = r"(?P<d>\d{1,2} (?:%s) \d{4})" % "|".join(EN_MONTHS)
RULES = [
    (r"Updated " + _DATE, {"sq": "Përditësuar më {d}", "it": "Aggiornato il {d}"}),
    (_DATE, {"sq": "{d}", "it": "{d}"}),
    (r"<1>" + _DATE + r"</1> · (?P<r>\d+) min read",
     {"sq": "<1>{d}</1> · {r} min lexim", "it": "<1>{d}</1> · {r} min di lettura"}),
    (r"· (?P<r>\d+) min read", {"sq": "· {r} min lexim", "it": "· {r} min di lettura"}),
    (r"(?P<r>\d+) min read", {"sq": "{r} min lexim", "it": "{r} min di lettura"}),
    (r"Full preview of the (?P<t>.+) resume template",
     {"sq": "Pamja e plotë e shabllonit {t}", "it": "Anteprima completa del modello di CV {t}"}),
    (r"(?P<t>.+) resume template preview",
     {"sq": "Pamje e shabllonit {t}", "it": "Anteprima del modello di CV {t}"}),
    (r"Start with (?P<t>.+)", {"sq": "Fillo me {t}", "it": "Inizia con {t}"}),
    (r"See all (?P<r>\d+) templates",
     {"sq": "Shiko të {r} shabllonet", "it": "Vedi tutti i {r} modelli"}),
    (r"(?P<r>\d+) templates →", {"sq": "{r} shabllone →", "it": "{r} modelli →"}),
    (r"(?P<t>.+) resume template",
     {"sq": "Shabllon CV – {t}", "it": "Modello di CV {t}"}),
]


def norm(text):
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def plain(seg):
    """A segment without its markers, for matching JSON-LD copies of page text."""
    return re.sub(r"\s+", " ", MARK.sub("", seg)).strip()


def translatable(seg):
    return bool(re.search(r"[A-Za-zÀ-ÿ]{2}", plain(seg)))


# ------------------------------------------------------------------- catalogue
class Catalogue:
    def __init__(self, lang):
        self.lang = lang
        self.map = {}
        for path in sorted(glob.glob(os.path.join(HERE, "i18n", lang, "*.txt"))):
            key = None
            for line in io.open(path, encoding="utf-8"):
                line = line.rstrip("\r\n")
                if line.startswith("= "):
                    key = line[2:].strip()
                elif line.strip() and key:
                    self.map[key] = line.strip()
                    key = None
        self.plain = {plain(k): plain(v) for k, v in self.map.items()}
        self.missing = {}
        self.page = ""

    def lookup(self, seg):
        if seg in self.map:
            return self.map[seg]
        if seg in self.plain:
            return self.plain[seg]
        for pattern, out in RULES:
            m = re.fullmatch(pattern, seg)
            if not m:
                continue
            g = m.groupdict()
            if "t" in g:
                t = self.map.get(g["t"]) or self.plain.get(g["t"])
                if t is None:
                    continue
                g["t"] = t
            if g.get("d"):
                day, month, year = g["d"].split()
                g["d"] = "%s %s %s" % (day, MONTHS[self.lang][EN_MONTHS.index(month)], year)
            return out[self.lang].format(**{k: v for k, v in g.items() if v})
        return None

    def get(self, seg):
        if not translatable(seg):
            return seg
        out = self.lookup(seg)
        if out is None:
            self.missing.setdefault(seg, self.page)
            return seg
        return out


# ---------------------------------------------------------------------- urls
def localise_url(url, lang, pages):
    """Point an internal page link at its translated copy; leave assets alone."""
    site = ""
    path = url
    if url.startswith(S.SITE):
        site, path = S.SITE, url[len(S.SITE):] or "/"
    if not path.startswith("/"):
        return url
    base = re.split(r"[?#]", path)[0]
    if base == "/index.html":
        path, base = "/" + path[len(base):], "/"
    if base not in pages or path.startswith(("/#organization", "/#website")):
        return url
    return site + "/" + lang + path


# -------------------------------------------------------------- page transform
def esc_text(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(t):
    return esc_text(t).replace('"', "&quot;")


def balanced(tokens):
    """Split a run at tags whose partner lies outside it (a link that also holds
    an icon or a block), so a segment never carries half a tag."""
    stack, cut = [], set()
    for i, t in enumerate(tokens):
        if not t.startswith("<") or t.endswith("/>") or TAG.match(t).group(1).lower() == "br":
            continue
        if t.startswith("</"):
            if stack:
                stack.pop()
            else:
                cut.add(i)
        else:
            stack.append(i)
    cut.update(stack)
    part, parts = [], []
    for i, t in enumerate(tokens):
        if i in cut:
            parts += [part, [t]]
            part = []
        else:
            part.append(t)
    return [p for p in parts + [part] if p]


def siblings(core):
    """Split "<a>One</a> <a>Two</a>" into its elements when no text sits between."""
    parts, i = [], 0
    while i < len(core):
        if core[i].startswith("<"):
            j = _match(core, i, len(core))
            if j < 0:
                return None
            parts.append(core[i:j + 1])
            i = j + 1
        elif core[i].strip():
            return None
        else:
            parts.append([core[i]])
            i += 1
    return parts if sum(p[0].startswith("<") for p in parts) > 1 else None


def render_run(tokens, cat):
    """Translate one run of text and inline tags."""
    groups = balanced(tokens)
    if len(groups) > 1:
        return "".join(render_run(g, cat) if len(g) > 1 or not g[0].startswith("<") else g[0]
                       for g in groups)
    start, end = 0, len(tokens)
    is_tag = lambda t: t.startswith("<")
    # Leave surrounding whitespace, and tags that wrap the whole run, outside.
    while start < end:
        if not is_tag(tokens[start]) and not tokens[start].strip():
            start += 1
        elif not is_tag(tokens[end - 1]) and not tokens[end - 1].strip():
            end -= 1
        elif is_tag(tokens[start]) and end - start > 1 and _match(tokens, start, end) == end - 1:
            start += 1
            end -= 1
        else:
            break
    core = tokens[start:end]
    if not any(not is_tag(t) and re.search(r"[A-Za-z]", t) for t in core):
        return "".join(tokens)
    parts = siblings(core)
    if parts:
        return ("".join(tokens[:start]) + "".join(render_run(p, cat) for p in parts)
                + "".join(tokens[end:]))

    seg, tags, stack, n = "", {}, [], 0
    for t in core:
        if not is_tag(t):
            seg += html.unescape(t)
            continue
        if t.startswith("</"):
            i = stack.pop() if stack else 0
            seg += "</%d>" % i
            tags["/%d" % i] = t
        else:
            n += 1
            if TAG.match(t).group(1).lower() == "br" or t.endswith("/>"):
                seg += "<%d/>" % n
                tags["%d/" % n] = t
            else:
                stack.append(n)
                seg += "<%d>" % n
                tags["%d" % n] = t
    seg = re.sub(r"\s+", " ", seg)
    lead = " " if seg.startswith(" ") else ""
    trail = " " if seg.endswith(" ") else ""
    seg = seg.strip()
    if not translatable(seg):
        return "".join(tokens)
    out = cat.get(seg)

    marks = sorted(m.group(0) for m in MARK.finditer(out))
    if marks != sorted(m.group(0) for m in MARK.finditer(seg)):
        raise SystemExit("i18n %s: markers differ\n  EN %s\n  -> %s" % (cat.lang, seg, out))
    pieces, pos = [], 0
    for m in MARK.finditer(out):
        pieces.append(esc_text(out[pos:m.start()]))
        pieces.append(tags[m.group(1) + m.group(2) + m.group(3)])
        pos = m.end()
    pieces.append(esc_text(out[pos:]))
    return "".join(tokens[:start]) + lead + "".join(pieces) + trail + "".join(tokens[end:])


def _match(tokens, start, end):
    """Index of the tag closing tokens[start], or -1."""
    if tokens[start].startswith("</") or tokens[start].endswith("/>"):
        return -1
    if TAG.match(tokens[start]).group(1).lower() == "br":
        return -1
    depth = 0
    for i in range(start, end):
        t = tokens[i]
        if not t.startswith("<") or t.endswith("/>") or TAG.match(t).group(1).lower() == "br":
            continue
        depth += -1 if t.startswith("</") else 1
        if depth == 0:
            return i
    return -1


def fix_tag(tag, cat, lang, pages):
    name = TAG.match(tag)
    if not name or tag.startswith("</"):
        return tag
    name = name.group(1).lower()

    def attr(m):
        key, val = m.group(1), m.group(2)
        if key in ATTRS or (name == "meta" and key == "content" and is_meta):
            return '%s="%s"' % (key, esc_attr(cat.get(norm(val))))
        if key in ("href", "src", "srcset", "content"):
            if key == "href" or (key == "content" and val.startswith(S.SITE)):
                val = absolute(val)
                val = localise_url(val, lang, pages)
            elif key == "src":
                val = absolute(val)
            return '%s="%s"' % (key, local_images(val, lang))
        return m.group(0)

    is_meta = bool(name == "meta" and re.search(r'(?:name|property)="([^"]+)"', tag)
                   and re.search(r'(?:name|property)="([^"]+)"', tag).group(1) in META)
    return re.sub(r'([a-zA-Z][\w:-]*)="([^"]*)"', attr, tag)


def absolute(val):
    """Root pages use relative links; one folder down those would break."""
    if not val or re.match(r"(?:[a-z][a-z0-9+.-]*:|/|#)", val):
        return val
    return "/" + val


def local_images(val, lang):
    def swap(m):
        rel = "/img/templates/%s/%s" % (lang, m.group(1))
        return rel if os.path.exists(os.path.join(ROOT, rel.strip("/"))) else m.group(0)
    return re.sub(r"/img/templates/([\w.-]+)", swap, val)


def fix_ld(raw, cat, lang, pages):
    def walk(node, key=None):
        if isinstance(node, dict):
            out = {}
            for k, v in node.items():
                if k in ("wordCount", "keywords"):
                    continue
                out[k] = lang if k == "inLanguage" else walk(v, k)
            return out
        if isinstance(node, list):
            return [walk(v, key) for v in node]
        if isinstance(node, str):
            if node.startswith(S.SITE):
                return local_images(localise_url(node, lang, pages), lang)
            if key in LD_KEYS:
                return cat.get(norm(node))
        return node
    return json.dumps(walk(json.loads(raw)), indent=2, ensure_ascii=False)


def translate_page(text, lang, cat, pages):
    out, run, skip = [], [], None

    def flush():
        if run:
            out.append(render_run(run, cat))
            del run[:]

    for tok in TOKEN.split(text):
        if not tok:
            continue
        if skip:
            if tok.lower().startswith("</" + skip[0]):
                body = "".join(skip[2])
                if skip[0] == "script" and "ld+json" in skip[1]:
                    body = "\n" + fix_ld(body, cat, lang, pages) + "\n  "
                elif skip[0] == "script" and "contact-form" in body:
                    body = re.sub(r"(?<=>)([^<>{}`]*[a-z]{3}[^<>{}`]*)(?=</(?:h3|p|a)>)",
                                  lambda m: esc_text(cat.get(norm(m.group(1)))), body)
                    body = body.replace('href="contact.html"', 'href="/%s/contact.html"' % lang)
                out.append(body + tok)
                skip = None
            else:
                skip[2].append(tok)
            continue
        if tok.startswith("<!"):
            flush()
            out.append(tok)
            continue
        if tok.startswith("<"):
            name = TAG.match(tok).group(1).lower()
            fixed = fix_tag(tok, cat, lang, pages)
            if name in SKIP and not tok.startswith("</"):
                flush()
                out.append(fixed)
                skip = (name, tok, [])
            elif name in INLINE:
                run.append(fixed)
            else:
                flush()
                out.append(fixed)
        else:
            run.append(tok)
    flush()
    page = "".join(out)
    page = page.replace('<html lang="en">', '<html lang="%s">' % lang, 1)
    page = page.replace('content="en_US"', 'content="%s"' % OG_LOCALE[lang])
    page = re.sub(r'\n[^\n]*rel="alternate" type="application/rss\+xml"[^\n]*', "", page)
    # The dictionary for app.js and consent.js has to run before both of them.
    page = re.sub(r'(\s*)(<script defer src="/consent\.js)',
                  r'\1<script defer src="/i18n/%s.js?%s"></script>\1\2' % (lang, S.ASSET_V), page, count=1)
    return page


# ---------------------------------------------------- hreflang and the switcher
def lang_href(path, lang):
    return path if lang == "en" else "/" + lang + path


def finish(text, path, lang):
    text = re.sub(r'\n[^\n]*rel="alternate" hreflang=[^\n]*', "", text)
    if path != "/editor.html":
        links = "".join('\n  <link rel="alternate" hreflang="%s" href="%s%s" />'
                        % (l, S.SITE, lang_href(path, l)) for l in ["en"] + LANGS)
        links += '\n  <link rel="alternate" hreflang="x-default" href="%s%s" />' % (S.SITE, path)
        text = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + links, text, count=1)

    def switch(m):
        items = ""
        for l in ["en"] + LANGS:
            label = LANG_NAMES[l] if "lang-full" in m.group(1) else l.upper()
            items += '<a href="%s" hreflang="%s" lang="%s"%s%s>%s</a>' % (
                lang_href(path, l), l, l,
                "" if "lang-full" in m.group(1) else ' title="%s"' % LANG_NAMES[l],
                ' aria-current="true"' if l == lang else "", label)
        return m.group(1) + items + "</div>"
    return re.sub(r'(<div class="lang-switch[^>]*>).*?</div>', switch, text, flags=re.S)


# ----------------------------------------------------------------------- run
def write_js(lang, cat):
    """/i18n/<lang>.js: the strings app.js and consent.js look up at runtime."""
    data = {}
    for line in io.open(os.path.join(HERE, "i18n", "app_strings.txt"), encoding="utf-8"):
        key = line.rstrip("\r\n")
        if not key or key.startswith("#"):
            continue
        core = key.strip()
        val = cat.get(core)
        if val != core:
            data[key] = key[:len(key) - len(key.lstrip())] + val + key[len(key.rstrip()):]
    path = os.path.join(ROOT, "i18n", lang + ".js")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, "w", encoding="utf-8", newline="\n").write(
        "/* Generated by build/i18n.py from build/i18n/%s. Do not edit. */\nwindow.RE_L10N = %s;\n"
        % (lang, json.dumps(data, ensure_ascii=False, indent=0)))


def build(paths, report=None):
    """paths: every English page as a site path ("/", "/about.html", "/blog/")."""
    pages = set(paths)
    files = {p: (p.strip("/") if p.endswith(".html") else (p.strip("/") + "/index.html").lstrip("/"))
             for p in paths}
    source = {p: io.open(os.path.join(ROOT, f), encoding="utf-8").read() for p, f in files.items()}
    cats = {}
    for lang in LANGS:
        cat = cats[lang] = Catalogue(lang)
        for p in paths:
            cat.page = p
            # The switcher keeps its own labels in every language.
            clean = re.sub(r'(<div class="lang-switch[^>]*>).*?</div>', r"\1</div>", source[p], flags=re.S)
            clean = re.sub(r'\n[^\n]*rel="alternate" hreflang=[^\n]*', "", clean)
            page = finish(translate_page(clean, lang, cat, pages), p, lang)
            dest = os.path.join(ROOT, lang, files[p])
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            io.open(dest, "w", encoding="utf-8", newline="\n").write(page)
        cat.page = "app.js"
        write_js(lang, cat)
        words = sum(len(k.split()) for k in cat.missing)
        print("%s pages        %d; untranslated: %d segments, %d words"
              % (lang, len(paths), len(cat.missing), words))
    for p, f in files.items():
        text = finish(source[p], p, "en")
        if text != source[p]:
            io.open(os.path.join(ROOT, f), "w", encoding="utf-8", newline="\n").write(text)
    return cats
