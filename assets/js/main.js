// DOJO — Minimal, accessible UI interactions & conversion helpers
(function () {
  'use strict';

  // Mobile navigation toggle
  const navToggle = document.querySelector('[data-nav-toggle]');
  const mobileMenu = document.querySelector('[data-mobile-menu]');

  function closeMobileMenu() {
    if (!mobileMenu || !navToggle) return;
    mobileMenu.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  if (navToggle && mobileMenu) {
    navToggle.addEventListener('click', () => {
      if (typeof closeContactDrawer === 'function') closeContactDrawer();
      const isOpen = mobileMenu.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    mobileMenu.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeMobileMenu);
    });
  }

  // Right Quick-Contact Slide Drawer (Desktop & Mobile)
  const drawerOpenBtns = document.querySelectorAll('[data-drawer-open]');
  const contactDrawer = document.querySelector('[data-contact-drawer]');
  const drawerBackdrop = document.querySelector('[data-drawer-backdrop]');
  const drawerCloseBtn = document.querySelector('[data-drawer-close]');
  let lastDrawerTrigger = null;

  function closeContactDrawer() {
    if (!contactDrawer) return;
    contactDrawer.classList.remove('open');
    contactDrawer.setAttribute('aria-hidden', 'true');
    if (drawerBackdrop) {
      drawerBackdrop.classList.remove('open');
      drawerBackdrop.hidden = true;
    }
    drawerOpenBtns.forEach((b) => b.setAttribute('aria-expanded', 'false'));
    if (!mobileMenu || !mobileMenu.classList.contains('open')) {
      document.body.style.overflow = '';
    }
  }

  function openContactDrawer(trigger) {
    if (!contactDrawer) return;
    closeMobileMenu();
    lastDrawerTrigger = trigger || null;
    if (drawerBackdrop) {
      drawerBackdrop.hidden = false;
      window.requestAnimationFrame(() => drawerBackdrop.classList.add('open'));
    }
    contactDrawer.classList.add('open');
    contactDrawer.setAttribute('aria-hidden', 'false');
    drawerOpenBtns.forEach((b) => b.setAttribute('aria-expanded', 'true'));
    document.body.style.overflow = 'hidden';
    if (drawerCloseBtn) drawerCloseBtn.focus();
  }

  if (contactDrawer && drawerOpenBtns.length) {
    drawerOpenBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        if (contactDrawer.classList.contains('open')) {
          closeContactDrawer();
        } else {
          openContactDrawer(btn);
        }
      });
    });

    if (drawerCloseBtn) {
      drawerCloseBtn.addEventListener('click', () => {
        closeContactDrawer();
        if (lastDrawerTrigger) lastDrawerTrigger.focus();
      });
    }

    if (drawerBackdrop) {
      drawerBackdrop.addEventListener('click', closeContactDrawer);
    }

    contactDrawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeContactDrawer);
    });
  }

  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    if (contactDrawer && contactDrawer.classList.contains('open')) {
      closeContactDrawer();
      if (lastDrawerTrigger) lastDrawerTrigger.focus();
    } else if (mobileMenu && mobileMenu.classList.contains('open')) {
      closeMobileMenu();
      if (navToggle) navToggle.focus();
    }
  });

  // Smart Mobile Sticky CTA: show after scrolling past hero, hide near final CTA
  const stickyCta = document.querySelector('.mobile-sticky-cta');
  if (stickyCta) {
    const heroSection = document.querySelector('.section-hero');
    const finalCtaBox = document.querySelector('.cta-box');
    let heroVisible = Boolean(heroSection);
    let finalCtaVisible = false;

    function syncStickyCta() {
      const shouldShow = !heroVisible && !finalCtaVisible && window.scrollY > 180;
      stickyCta.classList.toggle('is-visible', shouldShow);
    }

    if ('IntersectionObserver' in window) {
      if (heroSection) {
        const heroObs = new IntersectionObserver(
          (entries) => {
            heroVisible = entries[0].isIntersecting;
            syncStickyCta();
          },
          { threshold: 0.15 }
        );
        heroObs.observe(heroSection);
      }
      if (finalCtaBox) {
        const finalObs = new IntersectionObserver(
          (entries) => {
            finalCtaVisible = entries[0].isIntersecting;
            syncStickyCta();
          },
          { threshold: 0.15 }
        );
        finalObs.observe(finalCtaBox);
      }
    }

    window.addEventListener('scroll', syncStickyCta, { passive: true });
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

  // Subtle scroll reveal
  const reveals = document.querySelectorAll('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.01, rootMargin: '120px 0px -10px 0px' }
    );
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-visible'));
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
