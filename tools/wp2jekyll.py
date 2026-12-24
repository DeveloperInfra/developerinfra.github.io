#!/usr/bin/env python3
"""Convert a WordPress.com site (public REST API) into Jekyll posts/pages.

WARNING: this overwrites posts and pages in <site-root>. Don't run it on this repo again:
they have been edited since the import.

Usage: python tools/wp2jekyll.py <site-root> [wordpress-site]
Needs: pip install markdownify beautifulsoup4
"""
import html
import json
import os
import re
import sys
import urllib.request
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
SITE = sys.argv[2] if len(sys.argv) > 2 else "developerinfra.wordpress.com"
API = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE}/posts/"
FIELDS = "ID,title,date,modified,slug,type,content,excerpt,categories,tags,URL,featured_image"
WP_HOST_RE = re.compile(r"https?://" + re.escape(SITE), re.I)
UPLOAD_RE = re.compile(r"https?://" + re.escape(SITE) + r"/wp-content/uploads/([^\s\"'?)#]+)", re.I)

# Section pages: the WordPress menu pages that list their child pages and a category.
SECTIONS = {"blog": "Blogger", "code": "Coder", "organize": "Organizer", "speak": "Speaker"}


def fetch_all():
    items, page = [], 1
    while True:
        url = f"{API}?number=100&page={page}&type=any&status=publish&fields={FIELDS}"
        with urllib.request.urlopen(url) as r:
            data = json.load(r)
        items += data["posts"]
        if len(items) >= data["found"] or not data["posts"]:
            return items
        page += 1


downloaded = {}


def local_image(path):
    """Download wp-content/uploads/<path> once; return the site-relative URL."""
    path = path.split("?")[0]
    if path not in downloaded:
        dest = os.path.join(ROOT, "assets", "images", path)
        if not os.path.exists(dest):
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            try:
                urllib.request.urlretrieve(f"https://{SITE}/wp-content/uploads/{path}", dest)
            except Exception as e:  # keep going; report at the end
                print(f"  ! image failed: {path}: {e}")
                downloaded[path] = f"https://{SITE}/wp-content/uploads/{path}"
                return downloaded[path]
        downloaded[path] = f"/assets/images/{path}"
    return downloaded[path]


def clean_html(content):
    soup = BeautifulSoup(content, "html.parser")

    # YouTube embeds -> Minimal Mistakes video include (placeholder text, swapped after markdownify)
    videos = []
    for span in soup.select("span.embed-youtube, iframe.youtube-player"):
        iframe = span if span.name == "iframe" else span.find("iframe")
        if not iframe:
            continue
        m = re.search(r"youtube\.com/embed/([\w-]+)", iframe.get("src", ""))
        if m:
            videos.append(m.group(1))
            span.replace_with(soup.new_string(f"\n\nWPVIDEO{len(videos) - 1}WPVIDEO\n\n"))

    for img in soup.find_all("img"):
        cls = img.get("class") or []
        align = next((c[5:] for c in cls if c in ("alignleft", "alignright", "aligncenter")), None)
        # Prefer the file WordPress actually shows. data-orig-file is the
        # full-size original, but it can be stale when an image was swapped
        # in the editor (it pointed CodeStock's logo at the Guild's), so use
        # it only when it names the same file as src.
        src = img.get("src", "")
        orig = img.get("data-orig-file") or ""
        if orig and os.path.basename(orig.split("?")[0]) == os.path.basename(src.split("?")[0]):
            src = orig
        m = UPLOAD_RE.search(src)
        if m:
            img["src"] = local_image(m.group(1))
        for attr in list(img.attrs):
            if attr not in ("src", "alt", "title", "width", "height"):
                del img[attr]
        # Use the displayed size only when WordPress scaled the image down
        if not img.get("alt"):
            img["alt"] = img.get("title", "")
        if align:  # kept as a kramdown class after conversion
            img["alt"] = img["alt"] + f"WPALIGN{align}"

    for a in soup.find_all("a", href=True):
        m = UPLOAD_RE.search(a["href"])
        if m:
            a["href"] = local_image(m.group(1))
        else:
            a["href"] = internal(a["href"])

    # Contact form shortcode/blocks don't survive on a static host
    for el in soup.select("form, .contact-form, .wp-block-jetpack-contact-form"):
        el.decompose()

    return str(soup), videos


def internal(href):
    """Turn absolute links to the WordPress site into site-relative ones."""
    if WP_HOST_RE.match(href):
        u = urlparse(href)
        path = u.path or "/"
        if path.startswith("/feed"):
            return "/feed.xml"
        q = re.sub(r"(^|&)rel=author", "", u.query).strip("&")
        return path + (f"?{q}" if q else "") + (f"#{u.fragment}" if u.fragment else "")
    return href


def code_lang(el):
    m = re.search(r"brush:\s*([\w#+-]+)", " ".join(el.get("class") or []))
    return {"csharp": "csharp", "js": "javascript", "jscript": "javascript", "xml": "xml"}.get(m.group(1), m.group(1)) if m else None


def to_markdown(content):
    htm, videos = clean_html(content)
    md = markdownify(htm, heading_style="ATX", bullets="-", escape_underscores=False,
                     escape_asterisks=False, code_language_callback=code_lang, keep_inline_images_in=["a", "td", "th", "li", "p"])
    md = re.sub(r"WPALIGN(left|right|center)\]\(([^)]*)\)", r"](\2){: .align-\1}", md)
    for i, vid in enumerate(videos):
        md = md.replace(f"WPVIDEO{i}WPVIDEO", f'{{% include video id="{vid}" provider="youtube" %}}')
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    # Liquid would choke on literal {{ or {% in the original text
    if re.search(r"\{\{|\{%(?! include video)", md):
        md = "{% raw %}\n" + md + "{% endraw %}\n"
    return md


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def front_matter(fields):
    out = ["---"]
    for k, v in fields.items():
        if v in (None, "", [], {}):
            continue
        if isinstance(v, list):
            out.append(f"{k}:")
            out += [f"  - {yaml_str(x)}" for x in v]
        elif isinstance(v, dict):
            out.append(f"{k}:")
            out += [f"  {kk}: {yaml_str(vv)}" for kk, vv in v.items()]
        elif isinstance(v, bool):
            out.append(f"{k}: {'true' if v else 'false'}")
        else:
            out.append(f"{k}: {yaml_str(v)}")
    out.append("---\n")
    return "\n".join(out)


def featured(item):
    m = UPLOAD_RE.search(item.get("featured_image") or "")
    if not m:
        return {}
    img = local_image(m.group(1))
    return {"teaser": img, "overlay_image": img, "overlay_filter": 0.5}


def section_footer(path, pages_by_parent):
    slug = path.strip("/")
    parts = []
    kids = pages_by_parent.get(slug, [])
    if kids:
        parts.append("## Projects\n")
        parts += [f"- [{t}](/{slug}/{s}/)" for t, s in sorted(kids)]
        parts.append("")
    cat = SECTIONS[slug]
    parts.append(f"## {cat} posts\n")
    parts.append(f"{{% assign entries = site.categories[\"{cat}\"] %}}\n"
                 "{% for post in entries %}{% include archive-single.html type=\"list\" %}{% endfor %}")
    return "\n".join(parts) + "\n"


def main():
    items = fetch_all()
    print(f"{len(items)} items")
    pages_by_parent = {}
    for it in items:
        if it["type"] == "page":
            path = urlparse(it["URL"]).path.strip("/").split("/")
            if len(path) == 2:
                pages_by_parent.setdefault(path[0], []).append((text(it["title"]), path[1]))

    for it in items:
        title = text(it["title"])
        body = to_markdown(it["content"])
        excerpt = text(it["excerpt"])
        header = featured(it)
        if it["type"] == "post":
            fm = {
                "title": title,
                "date": it["date"][:19].replace("T", " "),  # local time; WP offsets are unreliable
                "last_modified_at": it["modified"].replace("T", " "),
                "categories": list(it["categories"].keys()),
                "tags": list(it["tags"].keys()),
                "header": {"teaser": header["teaser"]} if header else None,
            }
            name = f"{it['date'][:10]}-{it['slug']}.md"
            dest = os.path.join(ROOT, "_posts", name)
        else:
            path = urlparse(it["URL"]).path
            slug = path.strip("/")
            if slug == "":
                continue  # the WordPress front page; index.html replaces it
            if slug in SECTIONS:
                body = body + "\n" + section_footer(path, pages_by_parent)
            if slug == "contact":
                body = body.replace(
                    "Please fill out the following form if you would like to contact me.",
                    "You can reach me on any of the networks linked in the sidebar.")
            fm = {
                "title": title,
                "permalink": path,
                "excerpt": excerpt[:200] if excerpt else None,
                "header": header or None,
            }
            dest = os.path.join(ROOT, "_pages", slug.replace("/", "-") + ".md")
        with open(dest, "w") as f:
            f.write(front_matter(fm) + "\n" + body)
    print(f"{len(downloaded)} images")


if __name__ == "__main__":
    main()
