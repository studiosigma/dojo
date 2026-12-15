"""Shared HTML templates, SEO helpers, and UI components for DOJO."""

import hashlib
import json
import html
from pathlib import Path
from urllib.parse import quote

_ROOT = Path(__file__).resolve().parent.parent


def _asset_hash(rel_path: str) -> str:
    return hashlib.sha256((_ROOT / rel_path).read_bytes()).hexdigest()[:8]


CSS_VERSION = _asset_hash("assets/css/style.css")
JS_VERSION = _asset_hash("assets/js/main.js")

SITE_URL = "https://dojo-digital-marketing.vercel.app"  # Ganti ke custom domain Anda setelah domain aktif
BRAND_NAME = "DOJO"
BRAND_FULL = "DOJO — Digital Optimization Journey"
WHATSAPP_NUMBER = "6287892251216"  # Nomor WhatsApp Business aktif (format 62...)
WHATSAPP_DEFAULT_MSG = "Halo DOJO, saya ingin konsultasi mengenai digital marketing untuk bisnis saya."
GA4_MEASUREMENT_ID = ""  # Opsional: isi mis. "G-XXXXXXXXXX" untuk mengaktifkan Google Analytics 4
GOOGLE_SITE_VERIFICATION = ""  # Opsional: isi nilai `content` dari tag HTML Google Search Console


def wa_link(message: str = WHATSAPP_DEFAULT_MSG) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


ICONS = {
    "website": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="9" x2="9" y2="20"/></svg>',
    "seo": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><polyline points="8 11 10 13 14 9"/></svg>',
    "google-ads": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><line x1="12" y1="3" x2="12" y2="5"/><line x1="12" y1="19" x2="12" y2="21"/><line x1="3" y1="12" x2="5" y2="12"/><line x1="19" y1="12" x2="21" y2="12"/></svg>',
    "meta-ads": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V10"/><path d="M18 20V4"/><path d="M6 20v-4"/></svg>',
    "check": '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    "arrow-right": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "plus": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>',
    "menu": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>',
    "chevron": '<svg class="nav-chevron" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>',
    "search": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
    "grid": '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="5" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="19" cy="19" r="2"/></svg>',
    "close": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
}


def render_screen_picture(
    name: str,
    alt: str,
    *,
    eager: bool = True,
    priority: bool = False,
    cls: str = "screen-img",
    sizes: str = "(max-width: 860px) 100vw, 540px",
) -> str:
    """Render responsive WebP/JPEG mockup screenshot with explicit dimensions."""
    if priority:
        loading_attr = 'fetchpriority="high" decoding="sync"'
    elif eager:
        loading_attr = 'loading="eager" decoding="async"'
    else:
        loading_attr = 'loading="lazy" decoding="async"'
    return (
        f'<picture>'
        f'<source type="image/webp" srcset="/assets/img/screens/{name}-720.webp 720w, /assets/img/screens/{name}-1200.webp 1200w" sizes="{sizes}">'
        f'<img src="/assets/img/screens/{name}-1200.jpg" '
        f'srcset="/assets/img/screens/{name}-720.jpg 720w, /assets/img/screens/{name}-1200.jpg 1200w" '
        f'sizes="{sizes}" '
        f'alt="{html.escape(alt)}" width="1200" height="800" class="{cls}" {loading_attr}>'
        f'</picture>'
    )


def render_project_card(project: dict, *, heading_tag: str = "h3", reveal: bool = False) -> str:
    """Render a Selected Project card with a realistic UI screenshot preview."""
    card_cls = "card card-project reveal" if reveal else "card card-project"
    thumb_html = ""
    if project.get("screen"):
        thumb_html = (
            f'<div class="project-thumb">'
            f'{render_screen_picture(project["screen"], project["screen_alt"], sizes="(max-width: 860px) 100vw, 360px")}'
            f'</div>'
        )
    return f"""
            <article class="{card_cls}">
              {thumb_html}
              <div class="project-card-body">
                <div class="project-meta">
                  <span class="project-tag">{html.escape(project['industry'])}</span>
                  <span class="text-xs text-secondary">{html.escape(project['scope'])}</span>
                </div>
                <{heading_tag} class="card-title">{html.escape(project['project'])}</{heading_tag}>
                <div class="project-rows">
                  <div>
                    <div class="project-row-label">Challenge</div>
                    <p class="project-row-val">{html.escape(project['challenge'])}</p>
                  </div>
                  <div>
                    <div class="project-row-label">Solution</div>
                    <p class="project-row-val">{html.escape(project['solution'])}</p>
                  </div>
                  <div class="project-row-result">
                    <div class="project-row-label">Result</div>
                    <p class="project-row-val">{html.escape(project['result'])}</p>
                  </div>
                </div>
              </div>
            </article>
            """


def json_ld_script(data: dict | list) -> str:
    return f'<script type="application/ld+json">\n{json.dumps(data, ensure_ascii=False, indent=2)}\n</script>'


def breadcrumb_schema(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx + 1,
                "name": name,
                "item": f"{SITE_URL}{path}",
            }
            for idx, (name, path) in enumerate(items)
        ],
    }


def faq_schema(faqs: list[dict]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["q"],
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": item["a"],
                },
            }
            for item in faqs
        ],
    }


def render_breadcrumbs(items: list[tuple[str, str]]) -> str:
    parts = []
    for idx, (name, path) in enumerate(items):
        if idx < len(items) - 1:
            parts.append(f'<a href="{path}">{html.escape(name)}</a><span aria-hidden="true">/</span>')
        else:
            parts.append(f'<span aria-current="page">{html.escape(name)}</span>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'


def render_faq(faqs: list[dict], heading: str = "Pertanyaan yang Sering Diajukan") -> str:
    items_html = []
    for idx, item in enumerate(faqs):
        q = html.escape(item["q"])
        a = html.escape(item["a"])
        is_open = "true" if idx == 0 else "false"
        items_html.append(
            f"""
            <div class="faq-item" data-open="{is_open}">
              <button class="faq-trigger" type="button" aria-expanded="{is_open}">
                <span>{q}</span>
                <span class="faq-icon" aria-hidden="true">{ICONS["plus"]}</span>
              </button>
              <div class="faq-panel">
                <p>{a}</p>
              </div>
            </div>
            """
        )
    return f"""
    <section class="section" id="faq">
      <div class="container container-narrow">
        <div class="section-header reveal">
          <div class="eyebrow">FAQ</div>
          <h2>{html.escape(heading)}</h2>
        </div>
        <div class="faq-list reveal">
          {"".join(items_html)}
        </div>
      </div>
    </section>
    """


def render_journey_finder(source: str = "journey-finder") -> str:
    return f"""
    <div class="finder-card reveal" data-journey-finder data-wa-number="{WHATSAPP_NUMBER}">
      <div>
        <div class="finder-step">
          <span class="finder-label">1. Kondisi bisnis saat ini</span>
          <div class="finder-options" role="group" aria-label="Kondisi website bisnis saat ini">
            <button type="button" class="finder-chip is-active" data-status="no-site">Belum punya website</button>
            <button type="button" class="finder-chip" data-status="has-site">Sudah punya website</button>
          </div>
        </div>
        <div class="finder-step">
          <span class="finder-label">2. Fokus pertumbuhan terdekat</span>
          <div class="finder-options" role="group" aria-label="Fokus tujuan bisnis">
            <button type="button" class="finder-chip is-active" data-goal="credibility">Terlihat profesional</button>
            <button type="button" class="finder-chip" data-goal="seo">Muncul di Google (SEO)</button>
            <button type="button" class="finder-chip" data-goal="leads">Dapat leads cepat</button>
            <button type="button" class="finder-chip" data-goal="awareness">Jangkau audiens baru</button>
          </div>
        </div>
      </div>

      <div class="finder-result" aria-live="polite">
        <span class="finder-result-tag">Rekomendasi Langkah Pertama</span>
        <div class="finder-result-title" data-finder-title>Mulai dari Website (01 Build)</div>
        <div class="finder-result-price" data-finder-price>Mulai Rp999K · atau DOJO Launch Rp2.499K</div>
        <p class="finder-result-desc" data-finder-desc>Bangun fondasi digital yang meyakinkan terlebih dahulu sebelum mendatangkan trafik iklan agar calon pelanggan percaya dan mudah menghubungi WhatsApp Anda.</p>
        <div class="btn-group" style="margin-top:6px;">
          <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm" data-finder-wa data-wa-source="{source}">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="/layanan/website/" class="btn btn-secondary btn-sm" data-finder-link>Pelajari Website →</a>
        </div>
      </div>
    </div>
    """


def render_final_cta(
    title: str = "Ready to start your digital journey?",
    desc: str = "Tidak yakin harus mulai dari Website, SEO, Meta Ads, atau Google Ads? Ceritakan bisnis Anda. Kami bantu menentukan langkah yang paling masuk akal.",
    secondary_href: str = "/#layanan",
    secondary_label: str = "Lihat Layanan",
) -> str:
    return f"""
    <section class="section">
      <div class="container">
        <div class="cta-box reveal">
          <div class="eyebrow" style="color:rgba(255,255,255,0.65);margin-bottom:0;">Digital Optimization Journey</div>
          <h2>{html.escape(title)}</h2>
          <p>{html.escape(desc)}</p>
          <div class="btn-group">
            <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="final-cta">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
            <a href="{secondary_href}" class="btn btn-secondary">{html.escape(secondary_label)}</a>
          </div>
          <p class="text-sm" style="color:rgba(255,255,255,0.62);margin-top:4px;">Terhubung langsung via WhatsApp — respon cepat di jam kerja, tanpa komitmen di awal.</p>
        </div>
      </div>
    </section>
    """


def render_page(
    *,
    title: str,
    description: str,
    path: str,
    body_html: str,
    active_nav: str = "",
    schemas: list[dict] | None = None,
    og_type: str = "website",
    robots: str = "index, follow",
    navbar_overlay: bool = False,
) -> str:
    canonical = f"{SITE_URL}{path}"
    og_image = f"{SITE_URL}/assets/img/og-image.png"
    schema_tags = "\n  ".join(json_ld_script(s) for s in (schemas or []))
    gsc_meta = (
        f'\n  <meta name="google-site-verification" content="{html.escape(GOOGLE_SITE_VERIFICATION)}">'
        if GOOGLE_SITE_VERIFICATION
        else ""
    )
    ga4_snippet = (
        f"""
  <!-- Google Analytics 4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{GA4_MEASUREMENT_ID}');
  </script>"""
        if GA4_MEASUREMENT_ID
        else ""
    )

    service_dropdown_items = [
        ("website", "01", "Website", "Bangun fondasi digital bisnis", "Mulai Rp999K"),
        ("seo", "02", "SEO", "Muncul organik di Google", "Mulai Rp799K/bln"),
        ("google-ads", "03", "Google Ads", "Tangkap niat beli aktif", "Mulai Rp999K/bln"),
        ("meta-ads", "04", "Meta Ads", "Jangkau audiens IG & FB", "Mulai Rp999K/bln"),
    ]

    mega_items_html = "\n              ".join(
        f"""<a href="/layanan/{slug}/" class="nav-mega-item{' is-current' if path == f'/layanan/{slug}/' else ''}" role="menuitem">
                <div class="nav-mega-top">
                  <span class="nav-mega-icon" aria-hidden="true">{ICONS[slug]}</span>
                  <span class="nav-mega-num">{num}</span>
                </div>
                <span class="nav-mega-title">{title_name}</span>
                <span class="nav-mega-sub">{desc}</span>
                <span class="nav-mega-price">{price}</span>
              </a>"""
        for slug, num, title_name, desc, price in service_dropdown_items
    )

    nav_items = [
        ("home", "Beranda", "/"),
        ("layanan", "Layanan", "/#layanan"),
        ("harga", "Harga", "/harga/"),
        ("portfolio", "Portfolio", "/portfolio/"),
        ("insight", "Insight", "/insight/"),
        ("tentang", "Tentang", "/tentang/"),
    ]

    nav_parts = []
    for key, label, href in nav_items:
        active_cls = " active" if active_nav == key else ""
        if key == "layanan":
            nav_parts.append(
                f"""<div class="nav-item-dropdown" data-mega-wrap>
            <a href="{href}" class="nav-link{active_cls}" aria-expanded="false" aria-haspopup="true" data-mega-trigger>{label} {ICONS["chevron"]}</a>
            <div class="nav-mega" role="menu" aria-label="Pilihan Layanan DOJO" data-mega-panel>
              <div class="nav-mega-box">
                <div class="nav-mega-grid">
                  {mega_items_html}
                </div>
                <div class="nav-mega-footer">
                  <span>Bingung pilih layanan?</span>
                  <div class="nav-mega-footer-links">
                    <a href="/#journey" data-mega-close>Cek DOJO Journey →</a>
                    <a href="/harga/" data-mega-close>Lihat Paket Harga →</a>
                  </div>
                </div>
              </div>
            </div>
          </div>"""
            )
        else:
            nav_parts.append(f'<a href="{href}" class="nav-link{active_cls}">{label}</a>')
    nav_links_html = "\n          ".join(nav_parts)

    mobile_sublinks = "\n        ".join(
        f'<a href="/layanan/{slug}/" class="mobile-sublink"><span>{title_name}</span> {ICONS["arrow-right"]}</a>'
        for slug, _, title_name, _, _ in service_dropdown_items
    )

    mobile_links_html = f"""<a href="/" class="mobile-nav-link"><span>Beranda</span> {ICONS["arrow-right"]}</a>
    <a href="/#layanan" class="mobile-nav-link"><span>Layanan</span> {ICONS["arrow-right"]}</a>
    <div class="mobile-sublinks" aria-label="Pilihan layanan">
      {mobile_sublinks}
    </div>
    """ + "\n    ".join(
        f'<a href="{href}" class="mobile-nav-link"><span>{label}</span> {ICONS["arrow-right"]}</a>'
        for key, label, href in nav_items if key not in ("home", "layanan")
    )

    navbar_cls = "navbar navbar-overlay" if navbar_overlay else "navbar"

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="{robots}">{gsc_meta}
  <link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">
  <meta name="theme-color" content="#213759">

  <!-- Open Graph -->
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="DOJO">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="DOJO — Digital Optimization Journey untuk UMKM">
  <meta property="og:locale" content="id_ID">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{og_image}">
  <meta name="twitter:image:alt" content="DOJO — Digital Optimization Journey untuk UMKM">

  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="/assets/css/style.css?v={CSS_VERSION}">
  {schema_tags}{ga4_snippet}
</head>
<body>
  <header class="{navbar_cls}" data-navbar>
    <div class="container navbar-inner">
      <a href="/" class="logo" aria-label="DOJO Home">
        <img src="/assets/img/dojo-logo.png" alt="DOJO" class="logo-img" width="109" height="24">
      </a>

      <nav class="nav-pill" aria-label="Navigasi utama">
        {nav_links_html}
      </nav>

      <div class="nav-actions">
        <button class="nav-icon-btn" type="button" aria-label="Cari layanan dan artikel" aria-controls="dojo-search-modal" aria-expanded="false" data-search-open>
          {ICONS["search"]}
        </button>
        <button class="nav-drawer-btn" type="button" aria-label="Buka panel kontak cepat DOJO" aria-controls="dojo-quick-drawer" aria-expanded="false" data-drawer-open>
          {ICONS["grid"]}
        </button>
        <button class="nav-toggle" type="button" aria-label="Buka menu" aria-expanded="false" data-nav-toggle>
          <span class="nav-toggle-menu" aria-hidden="true">{ICONS["menu"]}</span>
          <span class="nav-toggle-close" aria-hidden="true">{ICONS["close"]}</span>
        </button>
      </div>
    </div>
  </header>

  <div class="quick-drawer-backdrop" data-drawer-backdrop></div>
  <aside id="dojo-quick-drawer" class="quick-drawer" aria-label="Kontak & Informasi Cepat DOJO" aria-hidden="true" data-quick-drawer>
    <div class="quick-drawer-watermark" aria-hidden="true">DOJO</div>
    <div class="quick-drawer-head">
      <a href="/" class="logo" aria-label="DOJO Home">
        <img src="/assets/img/dojo-logo.png" alt="DOJO" class="logo-img logo-img-white" width="100" height="22">
      </a>
      <button type="button" class="quick-drawer-close" aria-label="Tutup panel kontak" data-drawer-close>
        {ICONS["close"]}
      </button>
    </div>

    <div class="quick-drawer-statement">
      KAMI MEMBANTU UMKM MEMBANGUN FONDASI DIGITAL, DITEMUKAN DI GOOGLE, DAN TUMBUH TERUKUR.
    </div>

    <div class="quick-drawer-contact">
      <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="quick-drawer-wa" data-wa-source="quick-drawer-number">+62 878-9225-1216</a>
      <div class="quick-drawer-meta">Konsultasi Langsung via WhatsApp</div>
      <div class="quick-drawer-sub">Senin – Sabtu · 09.00 – 17.00 WIB<br>Melayani UMKM di seluruh Indonesia</div>
    </div>

    <p class="quick-drawer-copy">
      Tidak semua bisnis harus menjalankan semua channel sekaligus. Ceritakan kondisi usaha Anda, kami bantu pilihkan langkah paling masuk akal dari Website, SEO, Google Ads, atau Meta Ads.
    </p>

    <div class="quick-drawer-footer">
      <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" style="width:100%;" data-wa-source="quick-drawer-cta">
        Konsultasi Gratis Sekarang <span class="btn-arrow" aria-hidden="true">→</span>
      </a>
      <div class="quick-drawer-pills">
        <a href="/harga/" class="quick-drawer-pill">HARGA</a>
        <a href="/portfolio/" class="quick-drawer-pill">PORTFOLIO</a>
        <a href="/insight/" class="quick-drawer-pill">INSIGHT</a>
      </div>
    </div>
  </aside>

  <div class="search-modal-backdrop" data-search-backdrop></div>
  <div id="dojo-search-modal" class="search-modal" role="dialog" aria-modal="true" aria-labelledby="dojo-search-label" aria-hidden="true" data-search-modal>
    <div class="search-modal-box">
      <div class="search-modal-head">
        <label id="dojo-search-label" for="dojo-search-input" class="sr-only">Cari layanan, halaman, atau panduan DOJO</label>
        <span class="search-modal-ico" aria-hidden="true">{ICONS["search"]}</span>
        <input id="dojo-search-input" type="search" placeholder="Cari Website, SEO, Google Ads, Meta Ads, atau artikel Insight..." autocomplete="off" data-search-input>
        <button type="button" class="search-modal-close" aria-label="Tutup pencarian" data-search-close>Esc</button>
      </div>
      <div class="search-modal-results" data-search-results>
        <div class="search-modal-hint">Ketik kata kunci untuk mencari halaman layanan atau artikel Insight UMKM.</div>
      </div>
    </div>
  </div>

  <div class="mobile-menu" data-mobile-menu>
    {mobile_links_html}
    <a href="/kontak/" class="mobile-nav-link"><span>Kontak</span> {ICONS["arrow-right"]}</a>
    <div class="mobile-menu-cta">
      <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" style="width:100%;" data-wa-source="mobile-menu">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
    </div>
  </div>

  <main>
    {body_html}
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a href="/" class="logo" aria-label="DOJO Home">
            <img src="/assets/img/dojo-logo.png" alt="DOJO" class="logo-img" width="100" height="22">
          </a>
          <p class="footer-brand-desc">
            <strong>Digital Optimization Journey</strong><br>
            Helping UMKM Build, Get Found &amp; Grow Online.
          </p>
        </div>

        <div>
          <div class="footer-col-title">Services</div>
          <ul class="footer-links">
            <li><a href="/layanan/website/">Website</a></li>
            <li><a href="/layanan/seo/">SEO</a></li>
            <li><a href="/layanan/meta-ads/">Meta Ads</a></li>
            <li><a href="/layanan/google-ads/">Google Ads</a></li>
          </ul>
        </div>

        <div>
          <div class="footer-col-title">Company</div>
          <ul class="footer-links">
            <li><a href="/tentang/">About</a></li>
            <li><a href="/harga/">Pricing</a></li>
            <li><a href="/portfolio/">Portfolio</a></li>
            <li><a href="/insight/">Insight</a></li>
            <li><a href="/kontak/">Contact</a></li>
          </ul>
        </div>

        <div>
          <div class="footer-col-title">Legal</div>
          <ul class="footer-links">
            <li><a href="/kebijakan-privasi/">Privacy Policy</a></li>
            <li><a href="/syarat-ketentuan/">Terms &amp; Conditions</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <span>© 2026 DOJO. All rights reserved.</span>
        <span>Website · SEO · Meta Ads · Google Ads</span>
      </div>
    </div>
  </footer>

  <div class="mobile-sticky-cta">
    <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="mobile-sticky">Konsultasi Gratis via WhatsApp</a>
  </div>

  <script src="/assets/js/main.js?v={JS_VERSION}" defer></script>
</body>
</html>
"""
