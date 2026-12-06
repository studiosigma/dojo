# DOJO — Digital Optimization Journey

Website statis modern, cepat, dan SEO-ready untuk **DOJO** (*Build. Get Found. Grow.*), partner pertumbuhan digital untuk UMKM Indonesia dengan empat layanan inti: **Website**, **SEO**, **Meta Ads**, dan **Google Ads**.

## Struktur Proyek

```text
├── assets/
│   ├── css/style.css       # Design system & responsive styles
│   ├── js/main.js          # Mobile nav, FAQ accordion, filter Insight, Journey Finder & tracking
│   └── img/
│       ├── favicon.svg     # SVG favicon
│       └── og-image.png    # Open Graph & Twitter preview card (1200x630)
├── src/
│   ├── templates.py        # Konfigurasi brand, layout utama, schema JSON-LD, & Journey Finder
│   ├── data.py             # Konten layanan, FAQ, Selected Projects, & 9 artikel Insight
│   ├── pages.py            # Renderer homepage & 4 halaman layanan (/layanan/*)
│   ├── pages_secondary.py  # Renderer /harga, /tentang, /portfolio, /insight, /kontak, legal, & 404
│   ├── generate_og.py      # Generator Pillow untuk assets/img/og-image.png
│   └── build.py            # Generator seluruh halaman statis, sitemap.xml, dan robots.txt
├── _headers                # Cache & security headers (Cloudflare Pages / Netlify)
├── vercel.json             # Konfigurasi routing & headers untuk Vercel
├── sitemap.xml             # Dihasilkan otomatis oleh build.py
└── robots.txt              # Dihasilkan otomatis oleh build.py
```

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
