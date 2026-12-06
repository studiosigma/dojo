# DOJO — Digital Optimization Journey

Website statis modern, cepat, dan SEO-ready untuk **DOJO** (*Build. Get Found. Grow.*), partner pertumbuhan digital untuk UMKM Indonesia dengan empat layanan inti: **Website**, **SEO**, **Meta Ads**, dan **Google Ads**.

## Struktur Proyek

```text
├── admin/
│   ├── index.html          # Sveltia CMS (https://dojo.site/admin/)
│   └── config.yml          # Konfigurasi repository GitHub & koleksi artikel Insight
├── content/
│   └── insight/*.md        # Sumber artikel Insight dalam format Markdown + frontmatter
├── assets/
│   ├── css/style.css       # Design system & responsive styles
│   ├── js/main.js          # Mobile nav, FAQ accordion, filter Insight, Journey Finder & tracking
│   └── img/
│       ├── dojo-logo.png   # Logo branding DOJO transparan
│       ├── favicon.svg     # SVG favicon
│       └── og-image.png    # Open Graph & Twitter preview card (1200x630)
├── src/
│   ├── templates.py        # Konfigurasi brand, layout utama, schema JSON-LD, & Journey Finder
│   ├── markdown_util.py    # Parser Markdown + frontmatter (tanpa dependensi eksternal)
│   ├── data.py             # Konten layanan, FAQ, Selected Projects, & loader artikel Insight
│   ├── pages.py            # Renderer homepage & 4 halaman layanan (/layanan/*)
│   ├── pages_secondary.py  # Renderer /harga, /tentang, /portfolio, /insight, /kontak, legal, & 404
│   ├── generate_og.py      # Generator Pillow untuk assets/img/og-image.png
│   └── build.py            # Generator seluruh halaman statis, sitemap.xml, dan robots.txt
├── .github/workflows/
│   └── build-site.yml      # Rebuild HTML & sitemap otomatis saat artikel baru dipublish via CMS
├── _headers                # Cache & security headers (Cloudflare Pages / Netlify)
├── vercel.json             # Konfigurasi routing & headers untuk Vercel
├── sitemap.xml             # Dihasilkan otomatis oleh build.py
└── robots.txt              # Dihasilkan otomatis oleh build.py
```

## Menulis & Upload Artikel Lewat Halaman Admin (`/admin/`)

Halaman admin menggunakan **Sveltia CMS** di `/admin/` yang terhubung langsung ke repository `studiosigma/dojo`:

1. Buka `https://dojo.site/admin/`.
2. **Cara login paling cepat (tanpa setup OAuth server):**
   - Buat **Fine-grained Personal Access Token** di GitHub (`Settings → Developer settings → Personal access tokens → Fine-grained tokens`).
   - Pilih akses **Only select repositories → `studiosigma/dojo`** dengan izin **Contents: Read and write**.
   - Di halaman login `/admin/`, pilih **Sign In with Token** dan masukkan token tersebut.
   *(Opsional: jika ingin login 1-klik "Login with GitHub", deploy worker `sveltia-cms-auth` di Cloudflare Workers lalu isi `base_url` di `admin/config.yml`.)*
3. Tulis artikel baru atau edit artikel yang sudah ada, lalu klik **Publish**.
4. CMS otomatis menyimpan file `.md` ke `content/insight/`. Workflow GitHub Actions (`.github/workflows/build-site.yml`) otomatis menjalankan `python3 src/build.py` untuk memperbarui HTML & `sitemap.xml`, lalu Cloudflare Pages / Vercel menayangkannya secara otomatis.

## Konfigurasi Sebelum Live

Buka `src/templates.py` dan sesuaikan variabel di bagian atas file:

- `SITE_URL` — Domain produksi Anda (mis. `https://dojo.site`, tanpa trailing slash).
- `WHATSAPP_NUMBER` — Nomor WhatsApp Business aktif dalam format internasional tanpa `+` (mis. `6281234567890`).
- `GA4_MEASUREMENT_ID` — *(Opsional)* Isi ID Google Analytics 4 (mis. `G-XXXXXXXXXX`) untuk mengaktifkan pelacakan otomatis termasuk event klik WhatsApp (`whatsapp_consultation_click`).

Setelah mengedit konten atau konfigurasi, jalankan generator:

```bash
python3 src/build.py
```

Untuk menghasilkan ulang `assets/img/og-image.png` (membutuhkan Pillow):

```bash
python3 src/generate_og.py
```

## Pratinjau Lokal

```bash
python3 -m http.server 8000
```

Buka `http://localhost:8000/` di browser.

## Deployment

Karena seluruh output berupa file statis murni tanpa runtime server:

- **Cloudflare Pages / Netlify**: Arahkan root directory ke `/` tanpa build command khusus (atau jalankan `python3 src/build.py`), file `_headers` otomatis diterapkan.
- **Vercel**: Import repository langsung; file `vercel.json` mengatur `cleanUrls`, `trailingSlash`, dan header keamanan/cache.
- Setelah live, daftarkan `https://<domain-anda>/sitemap.xml` di **Google Search Console**.
