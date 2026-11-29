# GAC Door Handles Website

The site is built from simple content files and published for free on **GitHub Pages**.
You edit the content with **Pages CMS**, a free visual editor. No code needed.

## ✏️ Editing the site (Pages CMS)

1. Go to **https://app.pagescms.org** and sign in with GitHub.
2. Open the **infrastatera/gac-website** repository (branch `main`).
3. In the left menu you'll find:
   - **Product Categories**: add, edit, reorder or delete categories and their products (name + photo).
   - **Homepage**: all homepage text, hero image, about section and finishes list.
   - **Contact Page**: contact blocks, phone numbers and addresses.
   - **Site Settings**: logo, footer text, email, WhatsApp, phone, social links.
   - **Media**: upload and delete images.
4. Click **Save**. The site rebuilds and goes live in about 1 to 2 minutes.

Tips
- Upload product photos into `images/products/<category>/` to keep things tidy.
- In the homepage title, wrap a word in `*stars*` to show it in gold italic.
- A new category needs a lowercase web address with no spaces (e.g. `door-stoppers`).

## 📁 How it's organized

```
content/                 ← all editable text and product lists (JSON)
  site.json              ← logo, footer, contact details, social links
  home.json              ← homepage
  contact.json           ← contact page
  categories/*.json      ← one file per product category (with its products)
templates/               ← page layouts (HTML)
css/ js/ images/         ← styles, scripts, pictures
build.py                 ← turns content + templates into the site (_site/)
.pages.yml               ← Pages CMS configuration
.github/workflows/       ← builds and publishes to GitHub Pages on every change
```

## 🖥️ Preview on your computer (optional)

```
pip install jinja2
python3 build.py
python3 -m http.server -d _site 8080   # open http://localhost:8080
```

## 🌐 Custom domain

In the repo on GitHub: **Settings → Pages → Custom domain**. Enter your domain and follow the DNS instructions.
Hosting is free; you only pay for the domain (~$10–15/year).
