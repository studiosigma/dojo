"""Page renderers for DOJO static site."""

import html
from src.data import SERVICES, HOME_FAQS, SELECTED_PROJECTS, ARTICLES
from src.templates import (
    SITE_URL,
    ICONS,
    wa_link,
    render_page,
    render_screen_picture,
    render_project_card,
    render_faq,
    render_journey_finder,
    render_final_cta,
    render_breadcrumbs,
    breadcrumb_schema,
    faq_schema,
)


def _service_by_slug(slug: str) -> dict:
    return next(s for s in SERVICES if s["slug"] == slug)


def _related_articles_for_service(slug: str) -> list[dict]:
    topic_map = {
        "website": {"Website"},
        "seo": {"SEO"},
        "google-ads": {"Google Ads", "Strategi Ads"},
        "meta-ads": {"Meta Ads", "Strategi Ads"},
    }
    preferred = topic_map.get(slug, set())
    matched = [a for a in ARTICLES if a["category"] in preferred]
    if len(matched) < 3:
        fallback = [a for a in ARTICLES if a not in matched and a["slug"] == "checklist-website-siap-iklan-untuk-umkm"]
        matched.extend(fallback)
    return matched[:3]


SERVICE_SCREEN_META = {
    "website": ("website", "Contoh desain website bisnis kemasan UMKM di layar desktop dan smartphone yang responsif serta terintegrasi WhatsApp"),
    "seo": ("seo", "Contoh hasil pencarian Google dan profil bisnis lokal yang teroptimasi untuk kata kunci produk UMKM"),
    "google-ads": ("google-ads", "Contoh iklan Google Search dengan ekstensi lengkap yang mengarah ke landing page layanan klinik dan WhatsApp"),
    "meta-ads": ("meta-ads", "Contoh alur iklan Instagram Feed menuju percakapan WhatsApp bisnis katering harian"),
}


def render_service_preview(slug: str, *, eager: bool = False) -> str:
    screen_name, alt_text = SERVICE_SCREEN_META[slug]
    return render_screen_picture(screen_name, alt_text, eager=True, priority=eager, cls="screen-img")


def build_homepage() -> str:
    # 1. Full-Bleed Atmospheric Editorial Hero (adapted from marketlab.id pill + bottom anchor UX)
    hero_html = f"""
    <section class="hero-editorial section-hero">
      <div class="hero-editorial-media" aria-hidden="true">
        <picture>
          <source type="image/webp" srcset="/assets/img/hero-growth-800.webp 800w, /assets/img/hero-growth-1440.webp 1440w" sizes="100vw">
          <img src="/assets/img/hero-growth-1440.jpg" srcset="/assets/img/hero-growth-800.jpg 800w, /assets/img/hero-growth-1440.jpg 1440w" sizes="100vw" alt="Ilustrasi pertumbuhan bisnis digital UMKM bersama DOJO" width="1440" height="810" class="hero-editorial-bg" fetchpriority="high" decoding="sync">
        </picture>
        <div class="hero-editorial-scrim"></div>
      </div>

      <div class="container hero-editorial-inner">
        <div class="hero-editorial-center">
          <div class="hero-editorial-brandwrap">
            <h1>Build. Get Found. Grow<span class="word-accent-dot">.</span></h1>
            <p class="hero-editorial-sublabel">DOJO Digital Optimization Journey</p>
          </div>
        </div>

        <div class="hero-editorial-bottom">
          <div class="hero-editorial-left">
            <p class="hero-editorial-desc">Kami membantu UMKM membangun kehadiran digital, ditemukan calon pelanggan, dan tumbuh online secara terukur.</p>
            <div class="hero-editorial-pills" aria-label="Empat layanan inti DOJO">
              <a href="/layanan/website/" class="hero-pill-tag">Website</a>
              <a href="/layanan/seo/" class="hero-pill-tag">SEO</a>
              <a href="/layanan/google-ads/" class="hero-pill-tag">Google Ads</a>
              <a href="/layanan/meta-ads/" class="hero-pill-tag">Meta Ads</a>
            </div>
          </div>

          <div class="hero-editorial-right">
            <div class="btn-group">
              <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-hero-light" data-wa-source="hero">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
              <a href="#journey" class="btn btn-hero-ghost">Lihat DOJO Journey ↓</a>
            </div>
            <p class="hero-editorial-trust">Fokus UMKM Indonesia · Harga &amp; scope jelas · Respons cepat via WhatsApp</p>
          </div>
        </div>
      </div>
    </section>
    """

    # 2. Trust / Introduction (Clean Hairline 4-Column Grid)
    intro_cards = []
    for svc in [
        _service_by_slug("website"),
        _service_by_slug("seo"),
        _service_by_slug("google-ads"),
        _service_by_slug("meta-ads"),
    ]:
        intro_cards.append(
            f"""
            <a href="/layanan/{svc['slug']}/" class="hairline-cell reveal">
              <span class="hairline-num">{svc['num']}</span>
              <div class="hairline-icon" aria-hidden="true">{ICONS[svc['slug']]}</div>
              <h3 class="hairline-title">{svc['name']}</h3>
              <p class="hairline-desc">{svc['intro_desc']}</p>
              <span class="hairline-link">Pelajari {svc['name']} {ICONS['arrow-right']}</span>
            </a>
            """
        )

    intro_html = f"""
    <section class="section section-subtle">
      <div class="container">
        <div class="section-header reveal">
          <h2>Digital solutions for growing businesses.</h2>
          <p>Empat layanan inti yang saling terhubung untuk membantu UMKM membangun fondasi, ditemukan di pencarian, dan menjangkau pelanggan baru.</p>
        </div>
        <div class="hairline-grid-4">
          {"".join(intro_cards)}
        </div>
      </div>
    </section>
    """

    # 3. Problem Section (Asymmetrical Editorial Split)
    problem_html = """
    <section class="section">
      <div class="container">
        <div class="split-editorial">
          <div class="reveal">
            <h2>Bisnis Anda sudah online.<br>Tapi apakah sudah ditemukan?</h2>
            <p class="bridge-statement">DOJO membantu menghubungkan semuanya dalam satu perjalanan digital.</p>
          </div>
          <div class="problem-rows reveal">
            <div class="problem-row">
              <div class="problem-num">01 — Sulit ditemukan</div>
              <p class="problem-text">Calon pelanggan mencari di Google, tetapi bisnis Anda tidak muncul.</p>
            </div>
            <div class="problem-row">
              <div class="problem-num">02 — Tidak terlihat profesional</div>
              <p class="problem-text">Pelanggan menemukan bisnis Anda tetapi belum memiliki website yang meyakinkan.</p>
            </div>
            <div class="problem-row">
              <div class="problem-num">03 — Iklan tidak optimal</div>
              <p class="problem-text">Sudah mengeluarkan budget iklan, tetapi hasilnya belum maksimal.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
    """

    # 4. DOJO Journey (Signature Deep Navy Band)
    connector = '<div class="journey-connector" aria-hidden="true"><span class="arrow-h">→</span><span class="arrow-v">↓</span></div>'
    journey_html = f"""
    <section class="section section-navy" id="journey">
      <div class="container">
        <div class="section-header reveal">
          <div class="eyebrow">DOJO Journey</div>
          <h2>Your digital journey starts here.</h2>
          <p>Tidak semua bisnis membutuhkan semua layanan sekaligus. DOJO membantu menentukan langkah yang paling tepat berdasarkan kondisi dan tujuan bisnis Anda.</p>
        </div>

        <div class="journey-track reveal">
          <button type="button" class="journey-step journey-step-btn is-selected" data-journey-preset="no-site|credibility">
            <span class="journey-num">01</span>
            <span class="journey-phase">BUILD</span>
            <div class="journey-name">Website</div>
          </button>
          {connector}
          <button type="button" class="journey-step journey-step-btn" data-journey-preset="has-site|seo">
            <span class="journey-num">02</span>
            <span class="journey-phase">GET FOUND</span>
            <div class="journey-name">SEO</div>
          </button>
          {connector}
          <button type="button" class="journey-step journey-step-btn" data-journey-preset="has-site|leads">
            <span class="journey-num">03</span>
            <span class="journey-phase">CAPTURE</span>
            <div class="journey-name">Google Ads</div>
          </button>
          {connector}
          <button type="button" class="journey-step journey-step-btn" data-journey-preset="has-site|awareness">
            <span class="journey-num">04</span>
            <span class="journey-phase">CREATE DEMAND</span>
            <div class="journey-name">Meta Ads</div>
          </button>
          {connector}
          <button type="button" class="journey-step journey-step-btn journey-step-final" data-journey-preset="has-site|credibility">
            <span class="journey-num">05</span>
            <span class="journey-phase">GROW</span>
            <div class="journey-name">Optimization</div>
          </button>
        </div>

        {render_journey_finder("home-journey-finder")}
      </div>
    </section>
    """

    # 5. Detailed Services Section (Alternating Showcase with Real UI Previews)
    service_rows = []
    for idx, svc in enumerate(SERVICES):
        feats = "\n".join(
            f'<li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>{f}</span></li>'
            for f in svc["features"]
        )
        reverse_cls = " service-row-reverse" if idx % 2 == 1 else ""
        preview_html = render_service_preview(svc["slug"], eager=False)
        service_rows.append(
            f"""
            <article class="service-row{reverse_cls} reveal">
              <div>
                <div class="service-kicker">
                  <span class="service-kicker-num">{svc['num']}</span>
                  <span>/</span>
                  <span>{svc['name']}</span>
                </div>
                <h3 class="h2" style="font-size:clamp(1.45rem,2.4vw,1.85rem);">{svc['name']}</h3>
                <p class="service-subtitle">{svc['subtitle']}</p>
                <p class="card-desc" style="margin-top:12px;">{svc['home_desc']}</p>
                <ul class="feature-list">
                  {feats}
                </ul>
                <div style="margin-top:22px;">
                  <a href="/layanan/{svc['slug']}/" class="btn btn-secondary btn-sm">{svc['cta_label']}</a>
                </div>
              </div>
              <div class="service-visual">
                {preview_html}
              </div>
            </article>
            """
        )

    services_html = f"""
    <section class="section section-subtle" id="layanan">
      <div class="container">
        <div class="section-header reveal">
          <h2>One journey. Four digital solutions.</h2>
          <p>Kami tidak menjual layanan yang tidak Anda butuhkan. Setiap layanan memiliki peran yang jelas dalam pertumbuhan bisnis Anda.</p>
        </div>
        <div class="service-rows">
          {"".join(service_rows)}
        </div>
      </div>
    </section>
    """

    # 6. Pricing Section
    pricing_html = f"""
    <section class="section" id="harga">
      <div class="container">
        <div class="section-header reveal">
          <h2>Start where your business needs it.</h2>
          <p>Pilih layanan yang sesuai dengan kebutuhan bisnis Anda. Anda tidak harus menggunakan semuanya sekaligus.</p>
        </div>

        <div class="price-strip reveal">
          <div class="price-mini">
            <div class="price-mini-name">Website</div>
            <div class="price-mini-val">Mulai Rp999K</div>
          </div>
          <div class="price-mini">
            <div class="price-mini-name">SEO</div>
            <div class="price-mini-val">Mulai Rp799K <span class="price-mini-unit">/ bulan</span></div>
          </div>
          <div class="price-mini">
            <div class="price-mini-name">Meta Ads</div>
            <div class="price-mini-val">Mulai Rp999K <span class="price-mini-unit">/ bulan</span></div>
          </div>
          <div class="price-mini">
            <div class="price-mini-name">Google Ads</div>
            <div class="price-mini-val">Mulai Rp999K <span class="price-mini-unit">/ bulan</span></div>
          </div>
        </div>

        <div class="grid-2">
          <div class="card reveal">
            <div class="bundle-label">Paket Fondasi</div>
            <h3>DOJO Launch</h3>
            <div class="bundle-price">Rp2.499K</div>
            <div class="bundle-includes">Website + SEO Foundation</div>
            <p class="card-desc">Bangun fondasi digital bisnis Anda.</p>
            <div class="card-footer-cta">
              <a href="/harga/#launch" class="btn btn-secondary">Lihat Paket →</a>
            </div>
          </div>

          <div class="card card-featured reveal">
            <div class="bundle-label">Paket Pertumbuhan</div>
            <h3>DOJO Growth</h3>
            <div class="bundle-price">Rp2.499K <span class="text-sm text-secondary" style="font-weight:500;">/ bulan</span></div>
            <div class="bundle-includes">SEO + Meta Ads atau SEO + Google Ads</div>
            <p class="card-desc">Bangun traffic dan mulai mendapatkan pelanggan.</p>
            <div class="card-footer-cta">
              <a href="/harga/#growth" class="btn btn-primary">Lihat Paket <span class="btn-arrow" aria-hidden="true">→</span></a>
            </div>
          </div>
        </div>

        <div class="pricing-footnote reveal">
          <p class="text-sm text-secondary">Catatan: Advertising budget tidak termasuk dalam management fee.</p>
          <a href="/harga/" class="btn btn-secondary btn-sm">Lihat Semua Harga →</a>
        </div>
      </div>
    </section>
    """

    # 7. Selected Projects (Portfolio)
    project_cards = [
        render_project_card(p, heading_tag="h3", reveal=True)
        for p in SELECTED_PROJECTS
    ]

    portfolio_html = f"""
    <section class="section section-subtle" id="portfolio">
      <div class="container">
        <div class="section-header-split reveal">
          <div>
            <div class="eyebrow">Selected Projects</div>
            <h2>Work that speaks.</h2>
            <p>Contoh pendekatan implementasi nyata yang kami rancang untuk kebutuhan UMKM—tanpa angka yang dibuat-buat.</p>
          </div>
          <a href="/portfolio/" class="btn btn-secondary">Lihat Selected Projects →</a>
        </div>
        <div class="grid-3">
          {"".join(project_cards)}
        </div>
      </div>
    </section>
    """

    # 8. Process Section
    process_html = """
    <section class="section" id="proses">
      <div class="container">
        <div class="section-header reveal">
          <h2>From idea to growth.</h2>
        </div>
        <div class="timeline reveal">
          <div class="timeline-item">
            <div class="timeline-num">01</div>
            <h3 class="timeline-title">Discover</h3>
            <p class="timeline-desc">Memahami bisnis, target pelanggan, dan tujuan.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-num">02</div>
            <h3 class="timeline-title">Strategy</h3>
            <p class="timeline-desc">Menentukan channel dan strategi yang paling relevan.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-num">03</div>
            <h3 class="timeline-title">Build</h3>
            <p class="timeline-desc">Membangun website, tracking, campaign, atau SEO foundation.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-num">04</div>
            <h3 class="timeline-title">Optimize</h3>
            <p class="timeline-desc">Menggunakan data untuk memperbaiki performa.</p>
          </div>
          <div class="timeline-item">
            <div class="timeline-num">05</div>
            <h3 class="timeline-title">Grow</h3>
            <p class="timeline-desc">Mengembangkan strategi berdasarkan hasil.</p>
          </div>
        </div>
      </div>
    </section>
    """

    # 9. Why DOJO (Editorial Bordered Row, no boxes)
    why_html = """
    <section class="section section-subtle" id="why-dojo">
      <div class="container">
        <div class="section-header reveal">
          <h2>Why DOJO?</h2>
        </div>
        <div class="why-grid reveal">
          <div class="why-item">
            <h3>Simple</h3>
            <p>Tidak ada layanan yang tidak Anda butuhkan.</p>
          </div>
          <div class="why-item">
            <h3>Focused</h3>
            <p>Fokus pada Website, SEO, Meta Ads, dan Google Ads.</p>
          </div>
          <div class="why-item">
            <h3>Transparent</h3>
            <p>Harga dan scope pekerjaan jelas sejak awal.</p>
          </div>
          <div class="why-item">
            <h3>Business-minded</h3>
            <p>Strategi digital harus terhubung dengan tujuan bisnis.</p>
          </div>
        </div>
      </div>
    </section>
    """

    # 10. FAQ + Final CTA
    faq_html = render_faq(HOME_FAQS)
    final_cta_html = render_final_cta()

    org_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "DOJO",
        "alternateName": "Digital Optimization Journey",
        "url": SITE_URL,
        "logo": f"{SITE_URL}/assets/img/dojo-logo.png",
        "description": "DOJO membantu UMKM membangun kehadiran digital, ditemukan calon pelanggan, dan tumbuh online melalui Website, SEO, Meta Ads, dan Google Ads.",
    }

    website_schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "DOJO",
        "url": SITE_URL,
    }

    return render_page(
        title="DOJO — Digital Marketing untuk UMKM | Website, SEO & Ads",
        description="DOJO membantu UMKM mengembangkan bisnis melalui website profesional, SEO, Google Ads, dan Meta Ads. Mulai perjalanan digital bisnis Anda bersama DOJO.",
        path="/",
        body_html=(
            hero_html
            + intro_html
            + problem_html
            + journey_html
            + services_html
            + pricing_html
            + portfolio_html
            + process_html
            + why_html
            + faq_html
            + final_cta_html
        ),
        active_nav="home",
        navbar_overlay=True,
        schemas=[org_schema, website_schema, faq_schema(HOME_FAQS)],
    )


def build_service_page(svc: dict) -> str:
    crumbs = [("Beranda", "/"), ("Layanan", "/#layanan"), (svc["name"], f"/layanan/{svc['slug']}/")]
    related = [s for s in SERVICES if s["slug"] != svc["slug"]]

    audience_items = "\n".join(
        f'<li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>{html.escape(a)}</span></li>'
        for a in svc["audience"]
    )
    deliverable_items = "\n".join(
        f'<li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>{html.escape(d)}</span></li>'
        for d in svc["deliverables"]
    )
    related_cards = "\n".join(
        f"""
        <a href="/layanan/{r['slug']}/" class="card card-interactive">
          <span class="card-num">{r['num']}</span>
          <h3 class="card-title" style="margin-top:10px;">{r['name']}</h3>
          <p class="card-desc">{r['intro_desc']}</p>
          <span class="card-link">Pelajari {r['name']} {ICONS['arrow-right']}</span>
        </a>
        """
        for r in related
    )

    related_articles = _related_articles_for_service(svc["slug"])
    article_cards = "\n".join(
        f"""
        <a href="/insight/{art['slug']}/" class="card card-interactive">
          <div class="project-meta project-meta-inline">
            <span class="project-tag">{html.escape(art['category'])}</span>
            <span class="text-xs text-secondary">{html.escape(art['read_time'])}</span>
          </div>
          <h3 class="card-title">{html.escape(art['title'])}</h3>
          <p class="card-desc">{html.escape(art['excerpt'])}</p>
          <span class="card-link">Baca Artikel {ICONS['arrow-right']}</span>
        </a>
        """
        for art in related_articles
    )

    preview_html = render_service_preview(svc["slug"], eager=True)
    body_html = f"""
    <section class="section section-hero">
      <div class="container">
        {render_breadcrumbs(crumbs)}
        <div class="hero-grid">
          <div>
            <div class="eyebrow eyebrow-accent">Layanan {svc['num']} · {svc['name']}</div>
            <h1 class="h1-page">{html.escape(svc['h1'])}</h1>
            <p class="hero-sub">{html.escape(svc['hero_desc'])}</p>
            <p class="hero-pillars">
              {svc['price']} {svc['price_unit']}<span class="sep">·</span>Fokus UMKM Indonesia
            </p>
            <div class="btn-group hero-cta">
              <a href="{wa_link(f'Halo DOJO, saya ingin konsultasi mengenai layanan {svc["name"]} untuk bisnis saya.')}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="service-hero">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
              <a href="/harga/" class="btn btn-secondary">Lihat Harga</a>
            </div>
          </div>
          <div class="service-visual">
            {preview_html}
          </div>
        </div>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="grid-2">
          <div class="card">
            <span class="card-num">Kesesuaian</span>
            <h2 class="h3" style="margin-top:10px;">Cocok untuk siapa?</h2>
            <ul class="feature-list">
              {audience_items}
            </ul>
          </div>
          <div class="card">
            <span class="card-num">Scope Pekerjaan</span>
            <h2 class="h3" style="margin-top:10px;">Apa yang Anda dapatkan</h2>
            <ul class="feature-list">
              {deliverable_items}
            </ul>
          </div>
        </div>
      </div>
    </section>

    {render_faq(svc["faqs"], heading=f"FAQ Layanan {svc['name']}")}

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Insight Terkait</div>
          <h2>Panduan praktis seputar {svc['name']}.</h2>
        </div>
        <div class="grid-3">
          {article_cards}
        </div>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Layanan Lainnya</div>
          <h2>Lengkapi perjalanan digital bisnis Anda.</h2>
        </div>
        <div class="grid-3">
          {related_cards}
        </div>
      </div>
    </section>

    {render_final_cta(secondary_href="/harga/", secondary_label="Lihat Harga")}
    """

    service_url = f"{SITE_URL}/layanan/{svc['slug']}/"
    service_schema = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": svc["h1"],
        "serviceType": svc["name"],
        "url": service_url,
        "description": svc["meta_desc"],
        "provider": {"@type": "Organization", "name": "DOJO", "url": SITE_URL},
        "areaServed": {"@type": "Country", "name": "Indonesia"},
        "offers": {
            "@type": "Offer",
            "url": service_url,
            "priceCurrency": "IDR",
            "price": svc["price_idr"],
            "description": f"{svc['price']} {svc['price_unit']}",
        },
    }

    return render_page(
        title=svc["page_title"],
        description=svc["meta_desc"],
        path=f"/layanan/{svc['slug']}/",
        body_html=body_html,
        active_nav="layanan",
        schemas=[service_schema, breadcrumb_schema(crumbs), faq_schema(svc["faqs"])],
    )
