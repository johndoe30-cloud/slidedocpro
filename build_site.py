import json
import shutil
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

def main():
    config = json.loads((ROOT / "seo_tools.json").read_text(encoding="utf-8"))
    site, tools, legal = config["site"], config["tools"], config["legal"]

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    shutil.copytree(SRC / "assets", DIST / "assets")

    if (SRC / "_headers").exists():
        shutil.copy(SRC / "_headers", DIST / "_headers")
        for gf in SRC.glob("google*.html"):
        shutil.copy(gf, DIST / gf.name)

    env = Environment(loader=FileSystemLoader(str(SRC)))
    base_tpl = env.get_template("base.html")
    all_urls = [f"{site['domain']}/"]

    # 1. Homepage
    home_html = base_tpl.render(
        site=site, tools=tools,
        page={
            "slug": "",
            "h1": f"{site['name']} — All-in-One PDF, Docs, PPT, Image & WiFi QR Studio",
            "title": f"{site['name']} — Free PDF Converter, PPT Maker, Watermark Remover & QR Scanner",
            "desc": "Convert PDF, Word, Excel, CSV, TXT, PPTX, remove image watermarks, create animated slides, and scan WiFi QR passwords 100% free.",
            "partial": "partials/home.html", "faqs": []
        }
    )
    (DIST / "index.html").write_text(home_html, encoding="utf-8")

    # 2. Tool Pages
    for tool in tools:
        t_copy = dict(tool)
        t_copy["partial"] = f"partials/{tool['partial']}"
        out_dir = DIST / tool["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(base_tpl.render(site=site, tools=tools, page=t_copy), encoding="utf-8")
        all_urls.append(f"{site['domain']}/{tool['slug']}/")

    # 3. Legal Pages
    for leg in legal:
        l_copy = dict(leg)
        l_copy["partial"] = "partials/legal.html"
        out_dir = DIST / leg["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(base_tpl.render(site=site, tools=tools, page=l_copy), encoding="utf-8")
        all_urls.append(f"{site['domain']}/{leg['slug']}/")

    # 4. Sitemap & Robots
    entries = "\n".join(
        f"  <url><loc>{u}</loc><changefreq>weekly</changefreq><priority>{'1.0' if u == site['domain'] + '/' else '0.9'}</priority></url>"
        for u in all_urls
    )
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>',
        encoding="utf-8"
    )
    (DIST / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {site['domain']}/sitemap.xml\n",
        encoding="utf-8"
    )

    print(f"Built {len(all_urls)} SEO pages + security _headers + sitemap.xml into dist/!")

if __name__ == "__main__":
    main()