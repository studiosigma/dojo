// DOJO — Minimal, accessible UI interactions & conversion helpers
(function () {
  'use strict';

  // Overlay navbar scroll transition on homepage dark hero
  const navbarEl = document.querySelector('[data-navbar]');
  if (navbarEl && navbarEl.classList.contains('navbar-overlay')) {
    function syncNavbarScroll() {
      navbarEl.classList.toggle('is-scrolled', window.scrollY > 36);
    }
    window.addEventListener('scroll', syncNavbarScroll, { passive: true });
    syncNavbarScroll();
  }

  // Mega-menu interactive toggle (hover on mouse, tap-to-open on touch, clean navigate on click)
  const megaWrap = document.querySelector('[data-mega-wrap]');
  const megaTrigger = document.querySelector('[data-mega-trigger]');
  if (megaWrap && megaTrigger) {
    let lastPointerType = 'mouse';

    function setMegaOpen(open) {
      megaWrap.classList.toggle('is-open', open);
      megaTrigger.setAttribute('aria-expanded', String(open));
    }

    megaTrigger.addEventListener('pointerdown', (e) => {
      lastPointerType = e.pointerType || 'mouse';
    });

    megaTrigger.addEventListener('click', (e) => {
      const canHover = window.matchMedia('(hover: hover)').matches && lastPointerType !== 'touch';
      if (!canHover && window.innerWidth > 960 && !megaWrap.classList.contains('is-open')) {
        e.preventDefault();
        setMegaOpen(true);
        return;
      }
      setMegaOpen(false);
      megaWrap.classList.add('suppress-hover');
      megaTrigger.blur();
    });

    megaWrap.addEventListener('mouseleave', () => {
      megaWrap.classList.remove('suppress-hover');
    });

    megaWrap.querySelectorAll('.nav-mega-item, [data-mega-close]').forEach((link) => {
      link.addEventListener('click', () => {
        setMegaOpen(false);
        megaWrap.classList.add('suppress-hover');
        link.blur();
      });
    });

    document.addEventListener('click', (e) => {
      if (!megaWrap.contains(e.target)) setMegaOpen(false);
    });
  }

  // Slide-over Quick Contact Drawer (top-right circular button)
  const drawerOpenBtn = document.querySelector('[data-drawer-open]');
  const drawerCloseBtn = document.querySelector('[data-drawer-close]');
  const quickDrawer = document.querySelector('[data-quick-drawer]');
  const drawerBackdrop = document.querySelector('[data-drawer-backdrop]');

  function setDrawerOpen(open) {
    if (!quickDrawer || !drawerBackdrop) return;
    quickDrawer.classList.toggle('is-open', open);
    drawerBackdrop.classList.toggle('is-open', open);
    quickDrawer.setAttribute('aria-hidden', String(!open));
    if (drawerOpenBtn) drawerOpenBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open && drawerCloseBtn) drawerCloseBtn.focus();
  }

  if (drawerOpenBtn && quickDrawer) {
    drawerOpenBtn.addEventListener('click', () => setDrawerOpen(true));
    if (drawerCloseBtn) drawerCloseBtn.addEventListener('click', () => setDrawerOpen(false));
    if (drawerBackdrop) drawerBackdrop.addEventListener('click', () => setDrawerOpen(false));
  }

  // Quick Search Modal
  const searchOpenBtn = document.querySelector('[data-search-open]');
  const searchCloseBtn = document.querySelector('[data-search-close]');
  const searchModal = document.querySelector('[data-search-modal]');
  const searchBackdrop = document.querySelector('[data-search-backdrop]');
  const searchInput = document.querySelector('[data-search-input]');
  const searchResults = document.querySelector('[data-search-results]');
  let searchCache = null;

  function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, (ch) => (
      { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
    ));
  }

  function renderSearchList(items, query) {
    if (!searchResults) return;
    const q = (query || '').trim().toLowerCase();
    const matches = q
      ? items.filter((item) => (
          item.title.toLowerCase().includes(q)
          || item.category.toLowerCase().includes(q)
          || item.desc.toLowerCase().includes(q)
        ))
      : items.slice(0, 6);

    if (!matches.length) {
      searchResults.innerHTML = '<div class="search-modal-hint">Tidak ada hasil yang cocok. Coba kata kunci "Website", "SEO", "Google Ads", atau "Meta Ads".</div>';
      return;
    }

    searchResults.innerHTML = matches.slice(0, 8).map((item) => (
      `<a href="${escapeHtml(item.url)}" class="search-result-item">
        <span class="search-result-cat">${escapeHtml(item.category)}</span>
        <span class="search-result-title">${escapeHtml(item.title)}</span>
        <span class="search-result-desc">${escapeHtml(item.desc)}</span>
      </a>`
    )).join('');
  }

  async function ensureSearchIndex() {
    if (searchCache) return searchCache;
    try {
      const res = await fetch('/assets/js/search-index.json');
      if (res.ok) searchCache = await res.json();
    } catch (_) {
      searchCache = [];
    }
    return searchCache || [];
  }

  async function setSearchOpen(open) {
    if (!searchModal || !searchBackdrop) return;
    searchModal.classList.toggle('is-open', open);
    searchBackdrop.classList.toggle('is-open', open);
    searchModal.setAttribute('aria-hidden', String(!open));
    if (searchOpenBtn) searchOpenBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) {
      const items = await ensureSearchIndex();
      renderSearchList(items, searchInput ? searchInput.value : '');
      if (searchInput) searchInput.focus();
    }
  }

  if (searchOpenBtn && searchModal) {
    searchOpenBtn.addEventListener('click', () => setSearchOpen(true));
    if (searchCloseBtn) searchCloseBtn.addEventListener('click', () => setSearchOpen(false));
    if (searchBackdrop) searchBackdrop.addEventListener('click', () => setSearchOpen(false));
    if (searchInput) {
      searchInput.addEventListener('input', async () => {
        const items = await ensureSearchIndex();
        renderSearchList(items, searchInput.value);
      });
    }
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (megaWrap && megaWrap.classList.contains('is-open')) {
        megaWrap.classList.remove('is-open');
        if (megaTrigger) megaTrigger.setAttribute('aria-expanded', 'false');
      }
      if (quickDrawer && quickDrawer.classList.contains('is-open')) setDrawerOpen(false);
      if (searchModal && searchModal.classList.contains('is-open')) setSearchOpen(false);
    }
  });

  // Mobile navigation toggle
  const navToggle = document.querySelector('[data-nav-toggle]');
  const mobileMenu = document.querySelector('[data-mobile-menu]');

  if (navToggle && mobileMenu) {
    function setMobileMenuOpen(open) {
      mobileMenu.classList.toggle('open', open);
      if (navbarEl) navbarEl.classList.toggle('is-menu-open', open);
      navToggle.setAttribute('aria-expanded', String(open));
      navToggle.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu');
      document.body.style.overflow = open ? 'hidden' : '';
    }

    function closeMobileMenu() {
      setMobileMenuOpen(false);
    }

    navToggle.addEventListener('click', () => {
      setMobileMenuOpen(!mobileMenu.classList.contains('open'));
    });

    mobileMenu.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeMobileMenu);
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileMenu.classList.contains('open')) {
        closeMobileMenu();
        navToggle.focus();
      }
    });
  }

  // Smart Mobile Sticky CTA: hide near hero, final CTA box, or footer
  const stickyCta = document.querySelector('.mobile-sticky-cta');
  if (stickyCta) {
    const heroSection = document.querySelector('.section-hero');
    const finalCtaBox = document.querySelector('.cta-box');
    const footerEl = document.querySelector('.footer');

    function isInViewport(el) {
      if (!el) return false;
      const r = el.getBoundingClientRect();
      return r.top < window.innerHeight && r.bottom > 0;
    }

    function syncStickyCta() {
      const heroVisible = isInViewport(heroSection);
      const finalCtaVisible = isInViewport(finalCtaBox);
      const footerVisible = isInViewport(footerEl);
      const nearBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 40;
      const shouldShow = !heroVisible && !finalCtaVisible && !footerVisible && !nearBottom && window.scrollY > 180;
      stickyCta.classList.toggle('is-visible', shouldShow);
    }

    if ('IntersectionObserver' in window) {
      const stickyObs = new IntersectionObserver(syncStickyCta, { threshold: [0, 0.05] });
      if (heroSection) stickyObs.observe(heroSection);
      if (finalCtaBox) stickyObs.observe(finalCtaBox);
      if (footerEl) stickyObs.observe(footerEl);
    }

    window.addEventListener('scroll', syncStickyCta, { passive: true });
    window.addEventListener('resize', syncStickyCta, { passive: true });
    window.addEventListener('hashchange', () => setTimeout(syncStickyCta, 60));
    syncStickyCta();
  }

  // FAQ Accordion
  const faqItems = document.querySelectorAll('.faq-item');
  faqItems.forEach((item) => {
    const trigger = item.querySelector('.faq-trigger');
    if (!trigger) return;

    trigger.addEventListener('click', () => {
      const isOpen = item.getAttribute('data-open') === 'true';
      faqItems.forEach((other) => {
        other.setAttribute('data-open', 'false');
        const otherBtn = other.querySelector('.faq-trigger');
        if (otherBtn) otherBtn.setAttribute('aria-expanded', 'false');
      });

      item.setAttribute('data-open', String(!isOpen));
      trigger.setAttribute('aria-expanded', String(!isOpen));
    });
  });

  // Reliable Scroll Reveal (never leaves skipped/above-fold elements invisible on End or #hash jump)
  const reveals = Array.from(document.querySelectorAll('.reveal'));
  if (reveals.length) {
    function revealVisibleOrPassed() {
      const vh = window.innerHeight || document.documentElement.clientHeight;
      reveals.forEach((el) => {
        if (el.classList.contains('is-visible')) return;
        const rect = el.getBoundingClientRect();
        if (rect.top <= vh - 20) {
          el.classList.add('is-visible');
        }
      });
    }

    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add('is-visible');
              observer.unobserve(entry.target);
            }
          });
          revealVisibleOrPassed();
        },
        { threshold: 0.02, rootMargin: '0px 0px -10px 0px' }
      );
      reveals.forEach((el) => observer.observe(el));
    } else {
      reveals.forEach((el) => el.classList.add('is-visible'));
    }

    window.addEventListener('scroll', revealVisibleOrPassed, { passive: true });
    window.addEventListener('resize', revealVisibleOrPassed, { passive: true });
    window.addEventListener('hashchange', () => setTimeout(revealVisibleOrPassed, 60));
    document.addEventListener('click', (e) => {
      if (e.target.closest('a[href*="#"]')) {
        setTimeout(revealVisibleOrPassed, 80);
        setTimeout(revealVisibleOrPassed, 350);
      }
    });
    revealVisibleOrPassed();
  }

  // Insight category filter
  const filterBtns = document.querySelectorAll('[data-filter]');
  const articleCards = document.querySelectorAll('[data-category]');
  if (filterBtns.length && articleCards.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.getAttribute('data-filter');
        filterBtns.forEach((b) => {
          b.classList.remove('btn-primary');
          b.classList.add('btn-secondary');
        });
        btn.classList.remove('btn-secondary');
        btn.classList.add('btn-primary');

        articleCards.forEach((card) => {
          const cat = card.getAttribute('data-category');
          if (target === 'all' || cat === target) {
            card.style.display = 'flex';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }

  // Interactive Journey Finder ("Temukan Langkah Pertama Anda")
  const finders = document.querySelectorAll('[data-journey-finder]');
  if (finders.length) {
    const RECOMMENDATIONS = {
      'no-site|credibility': {
        title: 'Mulai dari Website (01 Build)',
        price: 'Mulai Rp999K · atau DOJO Launch Rp2.499K',
        desc: 'Bangun fondasi digital yang meyakinkan terlebih dahulu sebelum mendatangkan trafik iklan agar calon pelanggan percaya dan mudah menghubungi WhatsApp Anda.',
        href: '/layanan/website/',
        linkLabel: 'Pelajari Website →',
        waMsg: 'Halo DOJO, bisnis saya belum memiliki website dan ingin membangun fondasi digital yang profesional.',
      },
      'no-site|seo': {
        title: 'Mulai dengan DOJO Launch (Website + SEO Foundation)',
        price: 'Rp2.499K · Sekali bayar setup',
        desc: 'Untuk bisa ditemukan di Google secara organik, Anda butuh website dengan struktur teknis SEO yang rapi sejak hari pertama.',
        href: '/harga/#launch',
        linkLabel: 'Lihat DOJO Launch →',
        waMsg: 'Halo DOJO, saya belum punya website dan ingin mulai dari DOJO Launch agar bisnis saya siap ditemukan di Google.',
      },
      'no-site|leads': {
        title: 'Website Konversi + Persiapan Google Ads',
        price: 'Website Mulai Rp999K + Google Ads Mulai Rp999K/bln',
        desc: 'Iklan pencarian membutuhkan halaman tujuan yang jelas agar biaya klik tidak terbuang. Kami siapkan landing page siap konversi sebelum kampanye berjalan.',
        href: '/layanan/website/',
        linkLabel: 'Pelajari Website →',
        waMsg: 'Halo DOJO, saya belum punya website tapi ingin segera mendapatkan leads dari iklan. Bisa bantu arahkan langkahnya?',
      },
      'no-site|awareness': {
        title: 'Meta Ads + Landing Page Ringkas',
        price: 'Meta Ads Mulai Rp999K/bln · Website Mulai Rp999K',
        desc: 'Jika produk Anda visual, Meta Ads bisa menjangkau audiens baru di IG/FB dan mengarahkannya langsung ke WhatsApp atau landing page resmi bisnis Anda.',
        href: '/layanan/meta-ads/',
        linkLabel: 'Pelajari Meta Ads →',
        waMsg: 'Halo DOJO, saya ingin menjangkau pelanggan baru lewat Meta Ads dan menyiapkan fondasi website bisnis.',
      },
      'has-site|seo': {
        title: 'Fokus ke SEO (02 Get Found)',
        price: 'Mulai Rp799K / bulan',
        desc: 'Website Anda sudah ada—langkah paling masuk akal adalah optimasi teknis, riset kata kunci, dan perbaikan konten agar mulai muncul di Google secara organik.',
        href: '/layanan/seo/',
        linkLabel: 'Pelajari SEO →',
        waMsg: 'Halo DOJO, saya sudah memiliki website dan ingin mengoptimalkannya lewat SEO agar lebih mudah ditemukan di Google.',
      },
      'has-site|leads': {
        title: 'Mulai Google Ads (03 Capture)',
        price: 'Mulai Rp999K / bulan (di luar budget iklan)',
        desc: 'Tangkap calon pelanggan yang saat ini aktif mengetikkan layanan atau produk Anda di Google Search dengan conversion tracking yang terukur.',
        href: '/layanan/google-ads/',
        linkLabel: 'Pelajari Google Ads →',
        waMsg: 'Halo DOJO, saya sudah punya website dan ingin mulai menjalankan Google Ads untuk menangkap calon pelanggan.',
      },
      'has-site|awareness': {
        title: 'Mulai Meta Ads (04 Create Demand)',
        price: 'Mulai Rp999K / bulan (di luar budget iklan)',
        desc: 'Perluas jangkauan ke calon pelanggan baru di Instagram dan Facebook sekaligus jalankan retargeting bagi pengunjung website Anda.',
        href: '/layanan/meta-ads/',
        linkLabel: 'Pelajari Meta Ads →',
        waMsg: 'Halo DOJO, saya sudah memiliki website dan ingin menjangkau lebih banyak pelanggan baru melalui Meta Ads.',
      },
      'has-site|credibility': {
        title: 'Audit Website & DOJO Growth',
        price: 'SEO Mulai Rp799K/bln · DOJO Growth Rp2.499K/bln',
        desc: 'Jika website sudah ada namun belum menghasilkan pertanyaan pelanggan, kami evaluasi struktur konversi sekaligus menggabungkan SEO dengan channel iklan yang paling pas.',
        href: '/harga/#growth',
        linkLabel: 'Lihat DOJO Growth →',
        waMsg: 'Halo DOJO, saya sudah punya website tetapi hasilnya belum maksimal. Saya ingin konsultasi langkah optimasi terbaik.',
      },
    };

    finders.forEach((finder) => {
      const waNumber = finder.getAttribute('data-wa-number') || '6287892251216';
      const statusBtns = finder.querySelectorAll('[data-status]');
      const goalBtns = finder.querySelectorAll('[data-goal]');
      const titleEl = finder.querySelector('[data-finder-title]');
      const priceEl = finder.querySelector('[data-finder-price]');
      const descEl = finder.querySelector('[data-finder-desc]');
      const linkEl = finder.querySelector('[data-finder-link]');
      const waEl = finder.querySelector('[data-finder-wa]');
      const sectionScope = finder.closest('section') || document;
      const journeyStepBtns = sectionScope.querySelectorAll('[data-journey-preset]');

      let currentStatus = 'no-site';
      let currentGoal = 'credibility';

      function syncJourneyStepHighlight() {
        const key = `${currentStatus}|${currentGoal}`;
        journeyStepBtns.forEach((stepBtn) => {
          stepBtn.classList.toggle('is-selected', stepBtn.getAttribute('data-journey-preset') === key);
        });
      }

      function updateFinder() {
        const key = `${currentStatus}|${currentGoal}`;
        const rec = RECOMMENDATIONS[key] || RECOMMENDATIONS['no-site|credibility'];
        if (titleEl) titleEl.textContent = rec.title;
        if (priceEl) priceEl.textContent = rec.price;
        if (descEl) descEl.textContent = rec.desc;
        if (linkEl) {
          linkEl.setAttribute('href', rec.href);
          linkEl.textContent = rec.linkLabel;
        }
        if (waEl) {
          waEl.setAttribute('href', `https://wa.me/${waNumber}?text=${encodeURIComponent(rec.waMsg)}`);
        }
        statusBtns.forEach((b) => b.classList.toggle('is-active', b.getAttribute('data-status') === currentStatus));
        goalBtns.forEach((b) => b.classList.toggle('is-active', b.getAttribute('data-goal') === currentGoal));
        syncJourneyStepHighlight();
      }

      statusBtns.forEach((btn) => {
        btn.addEventListener('click', () => {
          currentStatus = btn.getAttribute('data-status');
          updateFinder();
        });
      });

      goalBtns.forEach((btn) => {
        btn.addEventListener('click', () => {
          currentGoal = btn.getAttribute('data-goal');
          updateFinder();
        });
      });

      journeyStepBtns.forEach((stepBtn) => {
        stepBtn.addEventListener('click', () => {
          const preset = stepBtn.getAttribute('data-journey-preset') || '';
          const parts = preset.split('|');
          if (parts.length === 2) {
            currentStatus = parts[0];
            currentGoal = parts[1];
            updateFinder();
          }
        });
      });

      updateFinder();
    });
  }

  // Article reading progress bar
  const progressBar = document.querySelector('[data-reading-progress]');
  const articleEl = document.querySelector('article');
  if (progressBar && articleEl) {
    let ticking = false;
    function updateProgress() {
      ticking = false;
      const rect = articleEl.getBoundingClientRect();
      const total = articleEl.offsetHeight - window.innerHeight * 0.45;
      if (total <= 0) {
        progressBar.style.width = '100%';
        return;
      }
      const scrolled = Math.max(0, -rect.top);
      const pct = Math.min(100, Math.max(0, (scrolled / total) * 100));
      progressBar.style.width = `${pct.toFixed(1)}%`;
    }
    window.addEventListener(
      'scroll',
      () => {
        if (!ticking) {
          ticking = true;
          window.requestAnimationFrame(updateProgress);
        }
      },
      { passive: true }
    );
    updateProgress();
  }

  // WhatsApp conversion click tracking hook (GA4 / GTM ready)
  document.addEventListener('click', (e) => {
    const waAnchor = e.target.closest('a[data-wa-source]');
    if (!waAnchor) return;
    const source = waAnchor.getAttribute('data-wa-source') || 'unknown';
    const pagePath = window.location.pathname;

    if (typeof window.gtag === 'function') {
      window.gtag('event', 'whatsapp_consultation_click', {
        cta_source: source,
        page_path: pagePath,
      });
    }
    if (Array.isArray(window.dataLayer)) {
      window.dataLayer.push({
        event: 'whatsapp_consultation_click',
        cta_source: source,
        page_path: pagePath,
      });
    }
  });
})();
