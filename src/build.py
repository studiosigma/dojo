"""Build script to generate DOJO static website, sitemap.xml, and robots.txt."""

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data import SERVICES, ARTICLES
from src.templates import SITE_URL
from src.pages import build_homepage, build_service_page
from src.pages_secondary import (
    build_pricing_page,
    build_about_page,
    build_portfolio_page,
    build_contact_page,
    build_insight_hub,
    build_article_page,
    build_legal_page,
    build_404_page,
)


def write_page(rel_path: str, content: str) -> None:
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def main() -> None:
    today = date.today().isoformat()
    urls: list[tuple[str, str]] = []

    # Homepage
    write_page("index.html", build_homepage())
    urls.append(("/", today))

    # Dedicated Service Pages
    for svc in SERVICES:
        path = f"/layanan/{svc['slug']}/"
        write_page(f"layanan/{svc['slug']}/index.html", build_service_page(svc))
        urls.append((path, today))

    # Core Pages
    core_pages = [
        ("harga", build_pricing_page()),
        ("tentang", build_about_page()),
        ("portfolio", build_portfolio_page()),
        ("kontak", build_contact_page()),
        ("insight", build_insight_hub()),
    ]
    for slug, content in core_pages:
        write_page(f"{slug}/index.html", content)
        urls.append((f"/{slug}/", today))

    # Insight Articles
    for art in ARTICLES:
        path = f"/insight/{art['slug']}/"
        write_page(f"insight/{art['slug']}/index.html", build_article_page(art))
        urls.append((path, art["date"]))

    # Legal Pages
    privacy = build_legal_page(
        "Privacy Policy",
        "kebijakan-privasi",
        "Kebijakan privasi DOJO mengenai pengumpulan, penggunaan, dan perlindungan data konsultasi bisnis UMKM yang dibagikan secara sukarela.",
        [
            ("Informasi yang Kami Kumpulkan", "DOJO hanya menerima informasi yang Anda bagikan secara sukarela saat melakukan konsultasi melalui WhatsApp atau saluran kontak resmi kami, seperti nama, nama bisnis, tautan website, dan kebutuhan layanan."),
            ("Penggunaan Informasi", "Informasi tersebut digunakan semata-mata untuk memahami kebutuhan bisnis Anda, menyusun rekomendasi strategi digital, dan menjalankan layanan yang disepakati."),
            ("Kerahasiaan Data", "Kami tidak menjual, menyewakan, atau membagikan data bisnis Anda kepada pihak ketiga di luar kebutuhan teknis pengerjaan proyek yang telah Anda setujui."),
        ],
        seo_title="Privacy Policy — Kebijakan Privasi",
    )
    terms = build_legal_page(
        "Terms & Conditions",
        "syarat-ketentuan",
        "Syarat dan ketentuan umum layanan Website, SEO, Google Ads, dan Meta Ads di DOJO, termasuk ruang lingkup kerja dan pemisahan budget iklan.",
        [
            ("Ruang Lingkup Layanan", "Setiap layanan Website, SEO, Meta Ads, dan Google Ads dikerjakan sesuai scope yang disepakati secara tertulis sebelum proyek dimulai."),
            ("Biaya & Advertising Budget", "Management fee DOJO terpisah dari advertising budget untuk platform iklan seperti Google Ads dan Meta Ads. Advertising budget dibayarkan langsung sesuai kesepakatan anggaran Anda."),
            ("Ekspektasi Hasil", "DOJO menjalankan praktik terbaik di bidang website, SEO, dan periklanan digital secara transparan tanpa memberikan jaminan peringkat tertentu pada mesin pencari."),
        ],
        seo_title="Terms & Conditions — Syarat Layanan",
    )
    write_page("kebijakan-privasi/index.html", privacy)
    urls.append(("/kebijakan-privasi/", today))
    write_page("syarat-ketentuan/index.html", terms)
    urls.append(("/syarat-ketentuan/", today))

    # Custom 404 Page (not included in sitemap)
    write_page("404.html", build_404_page())

    # sitemap.xml
    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{SITE_URL}{u}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>{'weekly' if u == '/' or u.startswith('/insight') else 'monthly'}</changefreq>\n  </url>"
        for u, lastmod in urls
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_entries}
</urlset>
"""
    write_page("sitemap.xml", sitemap_xml)

    # Search index JSON (for client-side quick search modal)
    search_items = [
        {"title": svc["name"], "category": "Layanan", "desc": svc["home_desc"], "url": f"/layanan/{svc['slug']}/"}
        for svc in SERVICES
    ] + [
        {"title": "Harga & Paket DOJO", "category": "Halaman", "desc": "Estimasi harga Website, SEO, Google Ads, Meta Ads, serta paket DOJO Launch & DOJO Growth.", "url": "/harga/"},
        {"title": "Selected Projects & Portfolio", "category": "Halaman", "desc": "Studi kasus implementasi website, SEO, Google Ads, dan Meta Ads untuk UMKM.", "url": "/portfolio/"},
        {"title": "Tentang DOJO", "category": "Halaman", "desc": "Prinsip kerja DOJO membantu UMKM membangun pertumbuhan digital secara terstruktur.", "url": "/tentang/"},
        {"title": "Kontak & Konsultasi WhatsApp", "category": "Halaman", "desc": "Hubungi tim DOJO untuk konsultasi gratis strategi digital bisnis Anda.", "url": "/kontak/"},
    ] + [
        {"title": art["title"], "category": f"Insight · {art['category']}", "desc": art["excerpt"], "url": f"/insight/{art['slug']}/"}
        for art in ARTICLES
    ]
    write_page("assets/js/search-index.json", json.dumps(search_items, ensure_ascii=False))

    # robots.txt
    robots_txt = f"""User-agent: *
Allow: /
Disallow: /admin/

Sitemap: {SITE_URL}/sitemap.xml
"""
    write_page("robots.txt", robots_txt)

    print(f"Built {len(urls)} pages + sitemap.xml + robots.txt")


if __name__ == "__main__":
    main()
