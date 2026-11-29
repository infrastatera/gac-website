"""
Builds the GAC website from the content files.

  content/site.json          -> logo, contact details, footer, social links
  content/home.json          -> homepage text and images
  content/contact.json       -> contact page
  content/categories/*.json  -> one file per product category (with its products)

Edit those files (easiest: with Pages CMS at https://app.pagescms.org),
then GitHub builds and publishes the site automatically.

Run locally:  pip install jinja2 && python3 build.py && python3 -m http.server -d _site 8080
"""
import glob, json, os, re, shutil
from markupsafe import Markup, escape
from jinja2 import Environment, FileSystemLoader, select_autoescape

OUT = "_site"
STATIC = ["css", "js", "images", "CNAME"]

def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def nl2br(text):
    return Markup("<br>".join(escape(line) for line in str(text or "").split("\n")))

def emph(text):
    # *word* -> <em>word</em> (gold italic on the homepage title)
    return Markup(re.sub(r"\*(.+?)\*", r"<em>\1</em>", str(escape(text or ""))))

def main():
    env = Environment(loader=FileSystemLoader("templates"), autoescape=select_autoescape(["html"]))
    env.filters["nl2br"] = nl2br
    env.filters["emph"] = emph

    site = load("content/site.json")
    categories = sorted((load(p) for p in glob.glob("content/categories/*.json")),
                        key=lambda c: (c.get("order") or 99, c.get("title", "")))
    for c in categories:
        c["products"] = [p for p in (c.get("products") or []) if p.get("image")]

    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for item in STATIC:
        if os.path.isdir(item):
            shutil.copytree(item, os.path.join(OUT, item), ignore=shutil.ignore_patterns(".DS_Store", ".gitkeep"))
        elif os.path.isfile(item):
            shutil.copy(item, OUT)

    def render(template, filename, page, title, description):
        html = env.get_template(template).render(site=site, categories=categories, page=page,
                                                 seo_title=title, seo_description=description)
        with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
            f.write(html)
        print("built", filename)

    home = load("content/home.json")
    render("index.html", "index.html", home, home["seo_title"], home["seo_description"])
    contact = load("content/contact.json")
    render("contact.html", "contact.html", contact, contact["seo_title"], contact["seo_description"])
    for c in categories:
        render("category.html", f'{c["slug"]}.html', c, f'{c["title"]} — {site["site_name"]}', c["description"])

if __name__ == "__main__":
    main()
