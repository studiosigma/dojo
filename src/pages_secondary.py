"""Secondary pages & Insight blog renderers for DOJO."""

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


def build_pricing_page() -> str:
    crumbs = [("Beranda", "/"), ("Harga", "/harga/")]

    service_rows = []
    for svc in SERVICES:
        feats = "\n".join(
            f'<li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>{f}</span></li>'
            for f in svc["features"]
        )
        service_rows.append(
            f"""
            <article class="card">
              <span class="card-num">{svc['num']} · {svc['name']}</span>
              <div class="bundle-price" style="font-size:26px;margin-top:10px;">{svc['price']} <span class="text-sm text-secondary" style="font-weight:500;">{svc['price_unit']}</span></div>
              <p class="card-desc" style="margin-top:8px;">{svc['home_desc']}</p>
              <ul class="feature-list">{feats}</ul>
              <div class="card-footer-cta">
                <a href="/layanan/{svc['slug']}/" class="btn btn-secondary btn-sm">{svc['cta_label']}</a>
              </div>
            </article>
            """
        )

    body_html = f"""
    <section class="section section-hero">
      <div class="container">
        {render_breadcrumbs(crumbs)}
        <div class="eyebrow">Harga Transparan</div>
        <h1 class="h1-page">Start where your business needs it.</h1>
        <p class="hero-sub">Pilih layanan yang sesuai dengan kebutuhan bisnis Anda. Anda tidak harus menggunakan semuanya sekaligus.</p>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="section-header">
          <h2>Layanan Satuan</h2>
          <p>Mulai dari satu fondasi yang paling mendesak bagi bisnis Anda.</p>
        </div>
        <div class="grid-2">
          {"".join(service_rows)}
        </div>
      </div>
    </section>

    <section class="section" id="bundles">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Paket Terarah</div>
          <h2>Paket DOJO Launch &amp; Growth</h2>
          <p>Kombinasi layanan yang dirancang untuk tahapan pertumbuhan UMKM.</p>
        </div>

        <div class="grid-2">
          <div class="card" id="launch">
            <div class="bundle-label">Paket Fondasi</div>
            <h3>DOJO Launch</h3>
            <div class="bundle-price">Rp2.499K</div>
            <div class="bundle-includes">Website + SEO Foundation</div>
            <p class="card-desc">Bangun fondasi digital bisnis Anda.</p>
            <ul class="feature-list">
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Website profesional responsif &amp; integrasi WhatsApp</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Struktur SEO teknis awal &amp; meta tag lengkap</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Analytics &amp; conversion tracking dasar</span></li>
            </ul>
            <div class="card-footer-cta">
              <a href="{wa_link('Halo DOJO, saya tertarik dengan paket DOJO Launch (Website + SEO Foundation).')}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary" data-wa-source="pricing-launch">Konsultasi DOJO Launch <span class="btn-arrow" aria-hidden="true">→</span></a>
            </div>
          </div>

          <div class="card card-featured" id="growth">
            <div class="bundle-label">Paket Pertumbuhan</div>
            <h3>DOJO Growth</h3>
            <div class="bundle-price">Rp2.499K <span class="text-sm text-secondary" style="font-weight:500;">/ bulan</span></div>
            <div class="bundle-includes">SEO + Meta Ads atau SEO + Google Ads</div>
            <p class="card-desc">Bangun traffic dan mulai mendapatkan pelanggan.</p>
            <ul class="feature-list">
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Optimasi SEO berkelanjutan &amp; laporan bulanan</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Pengelolaan kampanye Meta Ads atau Google Ads</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Conversion tracking &amp; optimasi berkala</span></li>
            </ul>
            <div class="card-footer-cta">
              <a href="{wa_link('Halo DOJO, saya tertarik dengan paket DOJO Growth.')}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="pricing-growth">Konsultasi DOJO Growth <span class="btn-arrow" aria-hidden="true">→</span></a>
            </div>
          </div>
        </div>

        <div class="pricing-footnote">
          <p class="text-sm" style="font-weight:500;"><strong>Penting:</strong> Advertising budget tidak termasuk dalam management fee. Anggaran iklan dibayarkan langsung ke platform (Google / Meta) sesuai kendali bisnis Anda.</p>
        </div>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Perbandingan Ringkas</div>
          <h2>Pilih sesuai tahap bisnis Anda</h2>
        </div>
        <div class="comparison-wrap">
          <table class="comparison-table">
            <thead>
              <tr>
                <th>Layanan / Paket</th>
                <th>Fokus Utama</th>
                <th>Cocok Untuk</th>
                <th>Estimasi Biaya</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Website</td>
                <td>Fondasi &amp; konversi WhatsApp</td>
                <td>Bisnis yang belum memiliki rumah digital profesional</td>
                <td>Mulai Rp999K (setup)</td>
              </tr>
              <tr>
                <td>SEO</td>
                <td>Visibilitas organik jangka panjang</td>
                <td>Website yang ingin mulai muncul saat dicari di Google</td>
                <td>Mulai Rp799K / bulan</td>
              </tr>
              <tr>
                <td>Google Ads</td>
                <td>Menangkap permintaan aktif</td>
                <td>Produk atau jasa yang sedang dicari pelanggan di Google</td>
                <td>Mulai Rp999K / bulan*</td>
              </tr>
              <tr>
                <td>Meta Ads</td>
                <td>Menciptakan demand &amp; retargeting</td>
                <td>Bisnis visual yang ingin menjangkau audiens baru di IG/FB</td>
                <td>Mulai Rp999K / bulan*</td>
              </tr>
              <tr>
                <td>DOJO Launch</td>
                <td>Website + SEO Foundation</td>
                <td>UMKM yang ingin membangun fondasi rapi sejak hari pertama</td>
                <td>Rp2.499K (setup)</td>
              </tr>
              <tr>
                <td>DOJO Growth</td>
                <td>SEO + Meta Ads / Google Ads</td>
                <td>Bisnis siap tumbuh dengan kombinasi organik &amp; iklan terukur</td>
                <td>Rp2.499K / bulan*</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p class="text-xs text-secondary" style="margin-top:12px;">*Tidak termasuk advertising budget yang dibayarkan langsung ke Google atau Meta.</p>
      </div>
    </section>

    {render_faq(HOME_FAQS[:4], heading="Pertanyaan Seputar Harga")}
    {render_final_cta(secondary_href="/#layanan", secondary_label="Lihat Layanan")}
    """

    return render_page(
        title="Harga Layanan Website, SEO, Google Ads & Meta Ads UMKM | DOJO",
        description="Daftar harga transparan DOJO untuk jasa Website, SEO, Meta Ads, Google Ads, serta paket DOJO Launch dan DOJO Growth untuk UMKM Indonesia.",
        path="/harga/",
        body_html=body_html,
        active_nav="harga",
        schemas=[breadcrumb_schema(crumbs), faq_schema(HOME_FAQS[:4])],
    )


def build_about_page() -> str:
    crumbs = [("Beranda", "/"), ("Tentang", "/tentang/")]

    body_html = f"""
    <section class="section section-hero">
      <div class="container container-narrow">
        {render_breadcrumbs(crumbs)}
        <div class="eyebrow">Tentang DOJO</div>
        <h1 class="h1-page">Digital Optimization Journey untuk UMKM Indonesia.</h1>
        <p class="hero-sub">DOJO hadir sebagai partner pertumbuhan digital yang fokus, jujur, dan terstruktur—membantu UMKM membangun fondasi online tanpa kerumitan agensi konvensional.</p>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container container-narrow prose">
        <h2>Kenapa DOJO Fokus pada Empat Layanan?</h2>
        <p>Banyak pelaku UMKM merasa kewalahan ketika berhadapan dengan digital marketing karena terlalu banyak istilah, paket yang membingungkan, atau layanan tambahan yang sebenarnya belum dibutuhkan.</p>
        <p>DOJO menyederhanakan semuanya ke dalam satu perjalanan yang masuk akal: <strong>Build (Website)</strong>, <strong>Get Found (SEO)</strong>, <strong>Capture &amp; Create Demand (Google Ads &amp; Meta Ads)</strong>, dan <strong>Grow (Optimization)</strong>.</p>
        <p>Kami tidak memposisikan diri sebagai creative agency serba ada. Dengan fokus hanya pada empat pilar inti ini, setiap pekerjaan bisa dijalankan lebih rapi, transparan, dan terhubung langsung dengan tujuan bisnis Anda.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Prinsip Kami</div>
          <h2>Simple. Focused. Transparent. Business-minded.</h2>
        </div>
        <div class="why-grid">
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

    {render_final_cta()}
    """

    return render_page(
        title="Tentang DOJO — Digital Optimization Journey untuk UMKM",
        description="Kenali DOJO (Digital Optimization Journey), partner pertumbuhan digital yang fokus membantu UMKM Indonesia melalui Website, SEO, Meta Ads, dan Google Ads.",
        path="/tentang/",
        body_html=body_html,
        active_nav="tentang",
        schemas=[breadcrumb_schema(crumbs)],
    )


def build_portfolio_page() -> str:
    crumbs = [("Beranda", "/"), ("Portfolio", "/portfolio/")]

    cards = []
    for p in SELECTED_PROJECTS:
        cards.append(
            f"""
            <article class="card">
              <div class="project-meta">
                <span class="project-tag">{html.escape(p['industry'])}</span>
                <span class="text-xs text-secondary">{html.escape(p['scope'])}</span>
              </div>
              <h2 class="h3">{html.escape(p['project'])}</h2>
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

    body_html = f"""
    <section class="section section-hero">
      <div class="container">
        {render_breadcrumbs(crumbs)}
        <div class="eyebrow">Selected Projects</div>
        <h1 class="h1-page">Work that speaks.</h1>
        <p class="hero-sub">Kumpulan pendekatan proyek terpilih untuk UMKM. Kami hanya menampilkan konteks masalah, solusi teknis, dan hasil nyata tanpa statistik atau logo klien yang dibuat-buat.</p>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="grid-3">
          {"".join(cards)}
        </div>
      </div>
    </section>

    {render_final_cta()}
    """

    return render_page(
        title="Selected Projects & Portfolio | DOJO",
        description="Lihat selected projects DOJO dalam membantu UMKM membangun website, struktur SEO, Google Ads, dan Meta Ads.",
        path="/portfolio/",
        body_html=body_html,
        active_nav="portfolio",
        schemas=[breadcrumb_schema(crumbs)],
    )


def build_contact_page() -> str:
    crumbs = [("Beranda", "/"), ("Kontak", "/kontak/")]

    body_html = f"""
    <section class="section section-hero">
      <div class="container">
        {render_breadcrumbs(crumbs)}
        <div class="eyebrow">Kontak &amp; Konsultasi</div>
        <h1 class="h1-page">Mari diskusikan langkah digital bisnis Anda.</h1>
        <p class="hero-sub">Ceritakan kondisi bisnis Anda saat ini. Kami bantu memetakan apakah Anda perlu mulai dari Website, SEO, Google Ads, atau Meta Ads.</p>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="grid-2">
          <div class="card card-featured">
            <span class="card-num">Jalur Tercepat</span>
            <h2 class="h3" style="margin-top:10px;">Konsultasi Gratis via WhatsApp</h2>
            <p class="card-desc" style="margin-top:10px;">Klik tombol di bawah untuk langsung terhubung ke WhatsApp DOJO dengan pesan pembuka otomatis.</p>
            <div style="margin-top:24px;">
              <a href="{wa_link()}" target="_blank" rel="noopener noreferrer" class="btn btn-primary" data-wa-source="contact">Konsultasi Gratis via WhatsApp →</a>
            </div>
            <p class="text-xs text-secondary" style="margin-top:14px;">Senin – Sabtu · 09.00 – 17.00 WIB</p>
          </div>

          <div class="card">
            <span class="card-num">Yang Perlu Disiapkan</span>
            <h2 class="h3" style="margin-top:10px;">Agar diskusi lebih efektif</h2>
            <ul class="feature-list">
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Nama bisnis &amp; produk/layanan utama Anda</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Tautan website atau Instagram yang sudah ada (jika ada)</span></li>
              <li><span class="feature-check" aria-hidden="true">{ICONS["check"]}</span><span>Target utama saat ini (bangun kredibilitas, SEO, atau leads iklan)</span></li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Pemetaan Cepat</div>
          <h2>Temukan langkah pertama Anda</h2>
          <p>Pilih kondisi dan fokus bisnis Anda untuk mendapatkan pesan konsultasi WhatsApp yang lebih spesifik.</p>
        </div>
        {render_journey_finder("contact-journey-finder")}
      </div>
    </section>
    """

    return render_page(
        title="Kontak & Konsultasi Gratis | DOJO",
        description="Hubungi DOJO untuk konsultasi gratis seputar pembuatan website, SEO, Google Ads, dan Meta Ads untuk UMKM.",
        path="/kontak/",
        body_html=body_html,
        schemas=[breadcrumb_schema(crumbs)],
    )


def build_insight_hub() -> str:
    crumbs = [("Beranda", "/"), ("Insight", "/insight/")]
    categories = ["all", "Website", "SEO", "Google Ads", "Meta Ads", "Strategi Ads"]

    filter_buttons = "\n".join(
        f'<button type="button" class="btn btn-sm {"btn-primary" if c == "all" else "btn-secondary"}" data-filter="{c}">{"Semua" if c == "all" else c}</button>'
        for c in categories
    )

    cards = []
    for art in ARTICLES:
        cards.append(
            f"""
            <a href="/insight/{art['slug']}/" class="card card-interactive" data-category="{html.escape(art['category'])}">
              <div class="project-meta project-meta-inline">
                <span class="project-tag">{html.escape(art['category'])}</span>
                <span class="text-xs text-secondary">{html.escape(art['read_time'])}</span>
              </div>
              <h2 class="card-title">{html.escape(art['title'])}</h2>
              <p class="card-desc">{html.escape(art['excerpt'])}</p>
              <span class="card-link">Baca Artikel {ICONS['arrow-right']}</span>
            </a>
            """
        )

    body_html = f"""
    <section class="section section-hero">
      <div class="container">
        {render_breadcrumbs(crumbs)}
        <div class="eyebrow">DOJO Insight</div>
        <h1 class="h1-page">Insight for growing businesses.</h1>
        <p class="hero-sub">Panduan praktis dan jujur seputar Website, SEO, Google Ads, dan Meta Ads untuk pemilik UMKM di Indonesia.</p>
        <div class="btn-group" style="margin-top:28px;" role="group" aria-label="Filter kategori artikel">
          {filter_buttons}
        </div>
      </div>
    </section>

    <section class="section section-subtle">
      <div class="container">
        <div class="grid-3">
          {"".join(cards)}
        </div>
      </div>
    </section>

    {render_final_cta()}
    """

    return render_page(
        title="Insight — Panduan Website, SEO & Ads untuk UMKM | DOJO",
        description="Kumpulan artikel dan panduan praktis seputar pembuatan website, SEO, Google Ads, dan Meta Ads untuk membantu UMKM tumbuh online.",
        path="/insight/",
        body_html=body_html,
        active_nav="insight",
        schemas=[breadcrumb_schema(crumbs)],
    )


ARTICLE_CTA_MAP = {
    "Website": (
        "Siapkan website bisnis UMKM yang meyakinkan",
        "Mulai dari struktur halaman yang jelas, cepat di HP, dan siap menerima konsultasi via WhatsApp.",
        "/layanan/website/",
        "Pelajari Layanan Website →",
        "Halo DOJO, saya membaca artikel Website dan ingin konsultasi pembuatan website untuk bisnis saya.",
    ),
    "SEO": (
        "Bantu bisnis Anda lebih mudah ditemukan di Google",
        "DOJO membantu menata SEO teknis, riset kata kunci, dan struktur halaman secara jujur dan terukur.",
        "/layanan/seo/",
        "Pelajari Layanan SEO →",
        "Halo DOJO, saya membaca artikel SEO dan ingin konsultasi optimasi website bisnis saya.",
    ),
    "Google Ads": (
        "Tangkap calon pelanggan yang aktif mencari di Google",
        "Kami bantu menyusun kata kunci yang relevan, negative keywords, dan conversion tracking sejak awal.",
        "/layanan/google-ads/",
        "Pelajari Google Ads →",
        "Halo DOJO, saya membaca artikel Google Ads dan ingin berdiskusi tentang budget serta strateginya.",
    ),
    "Meta Ads": (
        "Jangkau audiens baru di Instagram & Facebook secara terukur",
        "Susun struktur kampanye yang jelas antara audiens baru dan retargeting dengan pengujian materi iklan.",
        "/layanan/meta-ads/",
        "Pelajari Meta Ads →",
        "Halo DOJO, saya membaca artikel Meta Ads dan ingin konsultasi kampanye untuk bisnis saya.",
    ),
    "Strategi Ads": (
        "Belum yakin memilih Google Ads atau Meta Ads?",
        "Ceritakan produk atau jasa Anda, kami bantu pilihkan channel iklan yang paling masuk akal.",
        "/harga/#growth",
        "Lihat Paket DOJO Growth →",
        "Halo DOJO, saya ingin konsultasi memilih antara Google Ads atau Meta Ads untuk bisnis saya.",
    ),
}


def build_article_page(art: dict) -> str:
    crumbs = [("Beranda", "/"), ("Insight", "/insight/"), (art["title"], f"/insight/{art['slug']}/")]
    related = [a for a in ARTICLES if a["slug"] != art["slug"]][:3]
    cta_title, cta_desc, cta_href, cta_label, cta_wa_msg = ARTICLE_CTA_MAP.get(
        art["category"], ARTICLE_CTA_MAP["Strategi Ads"]
    )

    related_cards = "\n".join(
        f"""
        <a href="/insight/{r['slug']}/" class="card card-interactive">
          <span class="project-tag" style="align-self:flex-start;margin-bottom:12px;">{html.escape(r['category'])}</span>
          <h3 class="card-title">{html.escape(r['title'])}</h3>
          <span class="card-link">Baca Artikel {ICONS['arrow-right']}</span>
        </a>
        """
        for r in related
    )

    body_html = f"""
    <div class="reading-progress" aria-hidden="true"><div class="reading-progress-bar" data-reading-progress></div></div>
    <article>
      <section class="section section-hero">
        <div class="container container-narrow">
          {render_breadcrumbs(crumbs)}
          <div class="eyebrow">{html.escape(art['category'])} · {html.escape(art['read_time'])}</div>
          <h1 class="h1-page">{html.escape(art['title'])}</h1>
          <p class="hero-sub">{html.escape(art['excerpt'])}</p>
          <p class="text-xs text-secondary" style="margin-top:16px;">Dipublikasikan pada {art['date']} · Oleh Tim DOJO</p>
        </div>
      </section>

      <section class="section section-subtle">
        <div class="container container-narrow">
          <div class="prose">
            {art['content']}
          </div>
          <div class="article-cta">
            <div class="eyebrow" style="margin-bottom:0;">Langkah Berikutnya</div>
            <h3>{html.escape(cta_title)}</h3>
            <p>{html.escape(cta_desc)}</p>
            <div class="btn-group" style="margin-top:4px;">
              <a href="{wa_link(cta_wa_msg)}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm" data-wa-source="article-cta">Konsultasi Gratis <span class="btn-arrow" aria-hidden="true">→</span></a>
              <a href="{cta_href}" class="btn btn-secondary btn-sm">{html.escape(cta_label)}</a>
            </div>
          </div>
        </div>
      </section>
    </article>

    <section class="section">
      <div class="container">
        <div class="section-header">
          <div class="eyebrow">Artikel Lainnya</div>
          <h2>Baca panduan lainnya</h2>
        </div>
        <div class="grid-3">
          {related_cards}
        </div>
      </div>
    </section>

    {render_final_cta()}
    """

    article_url = f"{SITE_URL}/insight/{art['slug']}/"
    og_image = f"{SITE_URL}/assets/img/og-image.png"
    article_schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": art["title"],
        "description": art["meta_desc"],
        "url": article_url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": article_url},
        "image": [og_image],
        "datePublished": art["date"],
        "dateModified": art["date"],
        "inLanguage": "id-ID",
        "author": {"@type": "Organization", "name": "DOJO", "url": SITE_URL},
        "publisher": {
            "@type": "Organization",
            "name": "DOJO",
            "url": SITE_URL,
            "logo": {"@type": "ImageObject", "url": og_image},
        },
    }

    base_title = art["title"]
    if len(f"{base_title} | Insight DOJO") <= 65:
        page_title = f"{base_title} | Insight DOJO"
    elif len(f"{base_title} | DOJO") <= 65:
        page_title = f"{base_title} | DOJO"
    else:
        page_title = base_title

    return render_page(
        title=page_title,
        description=art["meta_desc"],
        path=f"/insight/{art['slug']}/",
        body_html=body_html,
        active_nav="insight",
        schemas=[article_schema, breadcrumb_schema(crumbs)],
        og_type="article",
    )


def build_legal_page(
    title: str,
    slug: str,
    intro: str,
    sections: list[tuple[str, str]],
    seo_title: str | None = None,
) -> str:
    crumbs = [("Beranda", "/"), (title, f"/{slug}/")]
    body_blocks = "\n".join(f"<h2>{html.escape(h)}</h2><p>{html.escape(p)}</p>" for h, p in sections)

    body_html = f"""
    <section class="section section-hero">
      <div class="container container-narrow">
        {render_breadcrumbs(crumbs)}
        <h1 class="h1-page">{html.escape(title)}</h1>
        <p class="hero-sub">{html.escape(intro)}</p>
      </div>
    </section>
    <section class="section section-subtle">
      <div class="container container-narrow prose">
        {body_blocks}
      </div>
    </section>
    """

    return render_page(
        title=f"{seo_title or title} | DOJO",
        description=intro,
        path=f"/{slug}/",
        body_html=body_html,
        schemas=[breadcrumb_schema(crumbs)],
    )


def build_404_page() -> str:
    body_html = f"""
    <section class="section section-hero">
      <div class="container container-narrow">
        <div class="eyebrow">Error 404</div>
        <h1 class="h1-page">Halaman tidak ditemukan.</h1>
        <p class="hero-sub">Tautan yang Anda buka mungkin telah berpindah atau tidak tersedia. Anda dapat kembali ke beranda atau menjelajahi layanan DOJO.</p>
        <div class="btn-group hero-cta">
          <a href="/" class="btn btn-primary">Kembali ke Beranda →</a>
          <a href="/#layanan" class="btn btn-secondary">Lihat Layanan</a>
          <a href="/insight/" class="btn btn-secondary">Baca Insight</a>
        </div>
      </div>
    </section>
    """

    return render_page(
        title="Halaman Tidak Ditemukan (404) | DOJO",
        description="Halaman yang Anda cari tidak ditemukan di website DOJO.",
        path="/404.html",
        body_html=body_html,
        robots="noindex, follow",
    )
