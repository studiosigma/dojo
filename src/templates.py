"""Shared HTML templates, SEO helpers, and UI components for DOJO."""

import json
import html
from urllib.parse import quote

SITE_URL = "https://dojo.site"
BRAND_NAME = "DOJO"
BRAND_FULL = "DOJO — Digital Optimization Journey"
WHATSAPP_NUMBER = "6287892251216"  # Nomor WhatsApp Business aktif (format 62...)
WHATSAPP_DEFAULT_MSG = "Halo DOJO, saya ingin konsultasi mengenai digital marketing untuk bisnis saya."
GA4_MEASUREMENT_ID = ""  # Opsional: isi mis. "G-XXXXXXXXXX" untuk mengaktifkan Google Analytics 4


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
    "grid": '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="5" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="19" cy="19" r="2"/></svg>',
    "close": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
}


def render_screenshot(
    name: str,
    alt: str,
    *,
    sizes: str = "(max-width: 860px) 100vw, 540px",
    eager: bool = False,
) -> str:
    loading = "eager" if eager else "lazy"
    fetch = ' fetchpriority="high"' if eager else ""
    esc_alt = html.escape(alt)
    return (
        f'<picture>'
        f'<source type="image/webp" srcset="/assets/img/screens/{name}-720.webp 720w, /assets/img/screens/{name}-1200.webp 1200w" sizes="{sizes}">'
        f'<img src="/assets/img/screens/{name}-1200.jpg" '
        f'srcset="/assets/img/screens/{name}-720.jpg 720w, /assets/img/screens/{name}-1200.jpg 1200w" '
        f'sizes="{sizes}" alt="{esc_alt}" width="1200" height="800" loading="{loading}" decoding="async"{fetch}>'
        f'</picture>'
    )


def render_project_card(project: dict, *, heading_tag: str = "h3", reveal: bool = False) -> str:
    reveal_cls = " reveal" if reveal else ""
    thumb_html = ""
    if project.get("image"):
        thumb_html = (
            f'<div class="project-thumb">'
            f'{render_screenshot(project["image"], project["image_alt"], sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 360px")}'
            f'</div>'
        )
    return f"""
            <article class="card card-project{reveal_cls}">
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
    subtle: bool = False,
) -> str:
    sec_cls = "section section-subtle" if subtle else "section"
    return f"""
    <section class="{sec_cls}">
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
) -> str:
    canonical = f"{SITE_URL}{path}"
    og_image = f"{SITE_URL}/assets/img/og-image.png"
    schema_tags = "\n  ".join(json_ld_script(s) for s in (schemas or []))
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
        ("01", "website", "Website", "Bangun fondasi digital bisnis"),
        ("02", "seo", "SEO", "Muncul organik di Google"),
        ("03", "google-ads", "Google Ads", "Tangkap calon pembeli aktif"),
        ("04", "meta-ads", "Meta Ads", "Jangkau audiens IG & FB"),
    ]

    dropdown_html = "\n            ".join(
        f"""<a href="/layanan/{slug}/" class="nav-dropdown-link">
              <div class="nav-dropdown-code">{num}</div>
              <div class="nav-dropdown-title">{name}</div>
              <div class="nav-dropdown-sub">{desc}</div>
            </a>"""
        for num, slug, name, desc in service_dropdown_items
    )

    nav_items = [
        ("beranda", "Beranda", "/"),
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
                f"""<div class="nav-item-dropdown">
            <a href="{href}" class="nav-link{active_cls}">{label} {ICONS["chevron"]}</a>
            <div class="nav-dropdown" role="menu" aria-label="Layanan DOJO">
              {dropdown_html}
            </div>
          </div>"""
            )
        else:
            nav_parts.append(f'<a href="{href}" class="nav-link{active_cls}">{label}</a>')
    nav_links_html = "\n          ".join(nav_parts)

    mobile_sublinks = "\n        ".join(
        f'<a href="/layanan/{slug}/" class="mobile-sublink">{name} →</a>'
        for _, slug, name, _ in service_dropdown_items
    )

    mobile_links_html = f"""<a href="/" class="mobile-nav-link">Beranda <span>→</span></a>
    <a href="/#layanan" class="mobile-nav-link">Layanan <span>→</span></a>
    <div class="mobile-sublinks" aria-label="Pilihan layanan">
      {mobile_sublinks}
    </div>
    """ + "\n    ".join(
        f'<a href="{href}" class="mobile-nav-link">{label} <span>→</span></a>'
        for key, label, href in nav_items if key not in ("beranda", "layanan")
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="{robots}">
  <link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">
  <meta name="theme-color" content="#0D1A2D">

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

  <link rel="stylesheet" href="/assets/css/style.css">
  {schema_tags}{ga4_snippet}
</head>
<body>
  <header class="navbar">
    <div class="container navbar-inner">
      <a href="/" class="logo" aria-label="DOJO Home">
        <img src="/assets/img/dojo-logo-light.png" alt="DOJO" class="logo-img" width="100" height="22">
      </a>

      <nav class="nav-links" aria-label="Navigasi utama">
        {nav_links_html}
      </nav>

      <div class="nav-actions">
        <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-nav-cta btn-sm" data-wa-source="navbar">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
        <button class="nav-drawer-btn" type="button" aria-label="Buka info &amp; kontak cepat DOJO" aria-expanded="false" aria-controls="dojo-contact-drawer" data-drawer-open>
          {ICONS["grid"]}
        </button>
        <button class="nav-toggle" type="button" aria-label="Buka menu" aria-expanded="false" data-nav-toggle>
          {ICONS["menu"]}
        </button>
      </div>
    </div>
  </header>

  <div class="drawer-backdrop" data-drawer-backdrop hidden></div>
  <aside id="dojo-contact-drawer" class="contact-drawer" aria-label="Info dan kontak cepat DOJO" aria-hidden="true" data-contact-drawer>
    <div class="drawer-watermark" aria-hidden="true">DOJO</div>
    <div class="drawer-head">
      <a href="/" class="logo" aria-label="DOJO Home">
        <img src="/assets/img/dojo-logo-light.png" alt="DOJO" class="logo-img" width="100" height="22">
      </a>
      <button type="button" class="drawer-close" aria-label="Tutup panel kontak" data-drawer-close>
        {ICONS["close"]}
      </button>
    </div>

    <div class="drawer-body">
      <div class="drawer-eyebrow">Digital Optimization Journey</div>
      <p class="drawer-mission">Kami membantu UMKM Indonesia membangun fondasi website, ditemukan organik di Google, dan menjalankan iklan yang terukur.</p>

      <div class="drawer-contact-block">
        <span class="drawer-label">Konsultasi WhatsApp</span>
        <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="drawer-wa-num" data-wa-source="drawer">+62 878-9225-1216</a>
        <span class="drawer-note">Senin – Sabtu · 09.00 – 17.00 WIB</span>
      </div>

      <div class="drawer-contact-block">
        <span class="drawer-label">Cakupan Layanan</span>
        <div class="drawer-scope">Website · SEO · Google Ads · Meta Ads</div>
        <span class="drawer-note">Fokus UMKM di seluruh Indonesia</span>
      </div>

      <div class="drawer-cta-wrap">
        <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-nav-cta" style="width:100%;" data-wa-source="drawer-cta">Mulai Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
      </div>
    </div>

    <div class="drawer-foot">
      <span class="drawer-label" style="margin-bottom:10px;">Jelajahi Cepat</span>
      <div class="drawer-pills">
        <a href="/layanan/website/" class="drawer-pill">Website</a>
        <a href="/layanan/seo/" class="drawer-pill">SEO</a>
        <a href="/layanan/google-ads/" class="drawer-pill">Google Ads</a>
        <a href="/layanan/meta-ads/" class="drawer-pill">Meta Ads</a>
        <a href="/harga/" class="drawer-pill">Harga</a>
        <a href="/kontak/" class="drawer-pill">Kontak</a>
      </div>
    </div>
  </aside>

  <div class="mobile-menu" data-mobile-menu>
    {mobile_links_html}
    <a href="/kontak/" class="mobile-nav-link">Kontak <span>→</span></a>
    <div style="margin-top:20px;">
      <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-nav-cta" style="width:100%;" data-wa-source="mobile-menu">Konsultasi Gratis →</a>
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
            <img src="/assets/img/dojo-logo-light.png" alt="DOJO" class="logo-img" width="100" height="22">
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

  <script src="/assets/js/main.js" defer></script>
</body>
</html>
"""
