"""Page renderers for DOJO static site."""

import html
from src.data import SERVICES, HOME_FAQS, SELECTED_PROJECTS, ARTICLES
from src.templates import (
    SITE_URL,
    ICONS,
    wa_link,
    render_page,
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


SERVICE_PREVIEWS = {
    "website": """
      <div class="svc-browser" aria-hidden="true">
        <div class="svc-browser-bar">
          <span>bisnisanda.com</span>
          <span>HTTPS · Mobile-Ready</span>
        </div>
        <div class="svc-browser-body">
          <div class="svc-browser-headline">Solusi Jasa Profesional untuk Bisnis Anda</div>
          <p class="svc-browser-copy">Struktur halaman dirancang jelas agar calon pelanggan langsung memahami penawaran dan menghubungi tim Anda.</p>
          <div class="svc-browser-actions">
            <span class="svc-chip-btn">Konsultasi WhatsApp →</span>
            <span class="svc-chip-btn svc-chip-btn-ghost">Lihat Layanan</span>
          </div>
          <div class="svc-wire-grid">
            <div class="svc-wire-box">Profil Singkat</div>
            <div class="svc-wire-box">Daftar Layanan</div>
            <div class="svc-wire-box">FAQ &amp; Kontak</div>
          </div>
        </div>
      </div>
    """,
    "seo": """
      <div aria-hidden="true">
        <div class="svc-search-bar">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color:var(--text-muted);flex-shrink:0;"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <span>jasa layanan bisnis terpercaya</span>
        </div>
        <div class="svc-serp-card">
          <div class="svc-serp-url">
            <span>bisnisanda.com › layanan</span>
          </div>
          <div class="svc-serp-title">Jasa Layanan Bisnis Profesional &amp; Terpercaya | Bisnis Anda</div>
          <p class="svc-serp-desc">Struktur konten, heading, dan SEO teknis yang rapi membantu halaman layanan Anda lebih mudah dipahami Google dan ditemukan calon pelanggan.</p>
        </div>
      </div>
    """,
    "google-ads": """
      <div aria-hidden="true">
        <div class="svc-search-bar">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color:var(--text-muted);flex-shrink:0;"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <span>butuh jasa spesialis terdekat</span>
        </div>
        <div class="svc-serp-card">
          <div class="svc-serp-url">
            <span class="svc-serp-ad-tag">Bersponsor</span>
            <span>bisnisanda.com</span>
          </div>
          <div class="svc-serp-title">Layanan Siap Panggil · Konsultasi Cepat via WhatsApp</div>
          <p class="svc-serp-desc">Tampil tepat saat calon pelanggan aktif mencari solusi Anda di Google Search dengan pelacakan konversi yang jelas.</p>
          <div class="svc-sitelinks">
            <span>Estimasi Biaya</span>
            <span>·</span>
            <span>Cakupan Area</span>
            <span>·</span>
            <span>Chat WhatsApp</span>
          </div>
        </div>
      </div>
    """,
    "meta-ads": """
      <div class="svc-social-card" aria-hidden="true">
        <div class="svc-social-head">
          <strong>Bisnis Anda</strong>
          <span class="text-xs text-secondary">Bersponsor</span>
        </div>
        <div class="svc-social-media">
          <span class="svc-social-kicker">Instagram &amp; Facebook Feed</span>
          <div class="svc-social-title">Perkenalkan produk &amp; penawaran langsung ke audiens yang tepat.</div>
        </div>
        <div class="svc-social-cta">
          <span>Konsultasi Produk via WhatsApp</span>
          <span class="svc-chip-btn">Kirim Pesan</span>
        </div>
      </div>
    """,
}


def build_homepage() -> str:
    # 1. Hero + Abstract Digital Growth Schematic
    hero_html = f"""
    <section class="section section-hero section-hero-home">
      <div class="container">
        <div class="hero-grid">
          <div>
            <div class="eyebrow eyebrow-accent">DIGITAL OPTIMIZATION JOURNEY</div>
            <h1>Build. Get Found. Grow<span class="word-accent-dot">.</span></h1>
            <p class="hero-sub">Kami membantu UMKM membangun kehadiran digital, ditemukan calon pelanggan, dan tumbuh online.</p>
            <p class="hero-pillars" aria-label="Empat layanan inti DOJO">
              Website<span class="sep">·</span>SEO<span class="sep">·</span>Meta Ads<span class="sep">·</span>Google Ads
            </p>
            <div class="btn-group hero-cta">
              <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="hero">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
              <a href="#layanan" class="btn btn-secondary">Lihat Layanan</a>
            </div>
            <div class="hero-trust-row">
              <span class="hero-trust-item"><span class="hero-trust-mark" aria-hidden="true"></span>Fokus UMKM Indonesia</span>
              <span class="hero-trust-item"><span class="hero-trust-mark" aria-hidden="true"></span>Harga &amp; scope jelas</span>
              <span class="hero-trust-item"><span class="hero-trust-mark" aria-hidden="true"></span>Konsultasi langsung WhatsApp</span>
            </div>
          </div>

          <div class="schematic" aria-label="Arsitektur pertumbuhan digital DOJO">
            <div class="schematic-head">
              <span class="schematic-title">Growth System</span>
              <span class="schematic-tag">UMKM Digital Flow</span>
            </div>

            <div class="schematic-body">
              <a href="/layanan/website/" class="flow-node flow-node-link">
                <div class="flow-node-left">
                  <div class="flow-icon">{ICONS["website"]}</div>
                  <div>
                    <div class="flow-label">Website</div>
                    <div class="flow-sub">Digital foundation &amp; conversion hub</div>
                  </div>
                </div>
                <span class="flow-step-id">01 Build</span>
              </a>

              <div class="flow-arrow" aria-hidden="true">↓</div>

              <a href="/layanan/seo/" class="flow-node flow-node-link">
                <div class="flow-node-left">
                  <div class="flow-icon">{ICONS["seo"]}</div>
                  <div>
                    <div class="flow-label">SEO</div>
                    <div class="flow-sub">Organic search visibility</div>
                  </div>
                </div>
                <span class="flow-step-id">02 Get Found</span>
              </a>

              <div class="flow-arrow" aria-hidden="true">↓</div>

              <div class="flow-split">
                <a href="/layanan/google-ads/" class="flow-node flow-node-link">
                  <div class="flow-node-left">
                    <div class="flow-icon">{ICONS["google-ads"]}</div>
                    <div>
                      <div class="flow-label">Google Ads</div>
                      <div class="flow-sub">Capture intent</div>
                    </div>
                  </div>
                </a>
                <a href="/layanan/meta-ads/" class="flow-node flow-node-link">
                  <div class="flow-node-left">
                    <div class="flow-icon">{ICONS["meta-ads"]}</div>
                    <div>
                      <div class="flow-label">Meta Ads</div>
                      <div class="flow-sub">Create demand</div>
                    </div>
                  </div>
                </a>
              </div>

              <div class="flow-arrow" aria-hidden="true">↓</div>

              <div class="flow-node flow-node-accent">
                <div class="flow-node-left">
                  <div>
                    <div class="flow-label">Leads</div>
                    <div class="flow-sub">WhatsApp inquiries &amp; qualified prospects</div>
                  </div>
                </div>
                <span class="flow-step-id" style="color:var(--accent);">Tracked</span>
              </div>

              <div class="flow-arrow" aria-hidden="true">↓</div>

              <div class="flow-node flow-node-dark">
                <div class="flow-node-left">
                  <div>
                    <div class="flow-label">Growth</div>
                    <div class="flow-sub">Measurable optimization cycle</div>
                  </div>
                </div>
                <span class="flow-step-id" style="color:rgba(255,255,255,0.72);">05 Scale</span>
              </div>
            </div>

            <div class="schematic-metrics">
              <div class="schematic-metric"><span>Website Traffic</span><span class="metric-arrow">↑</span></div>
              <div class="schematic-metric"><span>Google Visibility</span><span class="metric-arrow">↑</span></div>
              <div class="schematic-metric"><span>Leads</span><span class="metric-arrow">↑</span></div>
              <div class="schematic-metric"><span>Conversion</span><span class="metric-arrow">↑</span></div>
            </div>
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
        preview_html = SERVICE_PREVIEWS.get(svc["slug"], "")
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
    project_cards = []
    for p in SELECTED_PROJECTS:
        project_cards.append(
            f"""
            <article class="card reveal">
              <div class="project-meta">
                <span class="project-tag">{html.escape(p['industry'])}</span>
                <span class="text-xs text-secondary">{html.escape(p['scope'])}</span>
              </div>
              <h3 class="card-title">{html.escape(p['project'])}</h3>
              <div class="project-rows">
                <div>
                  <div class="project-row-label">Challenge</div>
                  <p class="project-row-val">{html.escape(p['challenge'])}</p>
                </div>
                <div>
                  <div class="project-row-label">Solution</div>
                  <p class="project-row-val">{html.escape(p['solution'])}</p>
                </div>
                <div class="project-row-result">
                  <div class="project-row-label">Result</div>
                  <p class="project-row-val">{html.escape(p['result'])}</p>
                </div>
              </div>
            </article>
            """
        )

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

    preview_html = SERVICE_PREVIEWS.get(svc["slug"], "")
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
