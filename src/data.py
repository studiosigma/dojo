"""Structured content for DOJO website, services, projects, FAQs, and Insight articles."""

from pathlib import Path
from src.markdown_util import load_markdown_articles

SERVICES = [
    {
        "slug": "website",
        "num": "01",
        "name": "Website",
        "intro_desc": "Build your digital foundation.",
        "subtitle": "Build your digital foundation.",
        "price": "Mulai Rp999K",
        "price_idr": 999000,
        "price_unit": "sekali bayar / setup",
        "home_desc": "Website profesional yang dirancang untuk memperkenalkan bisnis, membangun kepercayaan, dan menghasilkan leads.",
        "features": [
            "Responsive design",
            "WhatsApp integration",
            "SEO foundation",
            "Analytics",
            "Conversion-focused structure",
        ],
        "cta_label": "Pelajari Website →",
        "page_title": "Jasa Pembuatan Website untuk UMKM | DOJO",
        "meta_desc": "Jasa pembuatan website profesional untuk UMKM. Desain responsif, cepat, siap SEO, terintegrasi WhatsApp, dan dirancang untuk menghasilkan leads.",
        "h1": "Jasa Pembuatan Website untuk UMKM",
        "hero_desc": "Bangun rumah digital bisnis Anda dengan website yang cepat, rapi, mudah dipahami calon pelanggan, dan siap terhubung dengan SEO serta iklan.",
        "audience": [
            "UMKM yang saat ini hanya mengandalkan media sosial atau marketplace",
            "Bisnis jasa, kuliner, manufaktur, klinik, dan B2B lokal yang butuh kredibilitas",
            "Pemilik usaha yang ingin calon pelanggan langsung menghubungi via WhatsApp",
        ],
        "deliverables": [
            "Struktur halaman yang jelas (Hero, Layanan, Keunggulan, FAQ, Kontak)",
            "Desain mobile-first yang rapi di smartphone maupun desktop",
            "Integrasi tombol WhatsApp dengan pesan otomatis",
            "Fondasi SEO teknis (meta tags, heading hierarchy, sitemap, kecepatan akses)",
            "Pemasangan Google Analytics / tracking dasar",
        ],
        "faqs": [
            {
                "q": "Berapa lama proses pembuatan website di DOJO?",
                "a": "Untuk website profil bisnis atau landing page UMKM, rata-rata pengerjaan memakan waktu 5–10 hari kerja setelah materi bisnis (profil, layanan, foto, kontak) lengkap.",
            },
            {
                "q": "Apakah website sudah termasuk domain dan hosting?",
                "a": "Kami menyediakan opsi paket termasuk domain & hosting tahun pertama, atau menggunakan domain dan hosting yang sudah Anda miliki agar aset tetap 100% atas nama bisnis Anda.",
            },
            {
                "q": "Apakah website bisa dikembangkan lagi nanti?",
                "a": "Bisa. Struktur website dibangun secara modular sehingga mudah ditambah halaman layanan baru, artikel Insight/blog, atau tracking iklan saat bisnis Anda bertumbuh.",
            },
        ],
    },
    {
        "slug": "seo",
        "num": "02",
        "name": "SEO",
        "intro_desc": "Get found organically.",
        "subtitle": "Get found organically.",
        "price": "Mulai Rp799K",
        "price_idr": 799000,
        "price_unit": "/ bulan",
        "home_desc": "Optimalkan website agar lebih mudah ditemukan oleh calon pelanggan melalui Google.",
        "features": [
            "Keyword research",
            "On-page SEO",
            "Technical SEO",
            "Content optimization",
            "Monthly reporting",
        ],
        "cta_label": "Pelajari SEO →",
        "page_title": "Jasa SEO untuk UMKM | DOJO",
        "meta_desc": "Jasa SEO untuk UMKM yang fokus pada visibilitas organik jangka panjang di Google. Riset keyword, optimasi on-page, technical SEO, dan laporan transparan.",
        "h1": "Jasa SEO untuk UMKM",
        "hero_desc": "Bantu calon pelanggan menemukan bisnis Anda secara organik saat mereka mencari produk atau layanan Anda di Google—tanpa bergantung penuh pada iklan berbayar.",
        "audience": [
            "Bisnis yang sudah memiliki website tetapi belum muncul di pencarian Google",
            "UMKM yang ingin membangun trafik jangka panjang yang lebih hemat biaya per klik",
            "Bisnis lokal maupun nasional yang menargetkan kata kunci produk atau jasa spesifik",
        ],
        "deliverables": [
            "Riset kata kunci berbasis niat beli calon pelanggan (search intent)",
            "Audit & perbaikan SEO teknis (kecepatan, indexing, struktur URL, schema markup)",
            "Optimasi on-page (judul, meta description, heading, internal linking)",
            "Perencanaan dan optimasi konten yang menjawab kebutuhan target pasar",
            "Laporan bulanan perkembangan visibilitas, impresi, dan klik organik",
        ],
        "faqs": [
            {
                "q": "Berapa lama hasil SEO mulai terlihat?",
                "a": "SEO adalah investasi jangka menengah hingga panjang. Perbaikan teknis dan indeksasi dapat terlihat dalam beberapa minggu, sementara pertumbuhan trafik organik yang konsisten umumnya mulai terasa dalam 3–6 bulan tergantung tingkat persaingan.",
            },
            {
                "q": "Apakah DOJO menjamin website masuk peringkat #1 Google?",
                "a": "Tidak. Tidak ada pihak yang bisa menjamin peringkat #1 secara pasti karena algoritma Google terus berkembang. Yang kami jamin adalah pengerjaan SEO yang terstruktur, sesuai standar Google, dan transparan.",
            },
            {
                "q": "Apakah harus punya website dulu sebelum menggunakan jasa SEO?",
                "a": "Ya, SEO bekerja di atas website. Jika belum memiliki website, Anda bisa memulai dengan paket DOJO Launch (Website + SEO Foundation).",
            },
        ],
    },
    {
        "slug": "google-ads",
        "num": "03",
        "name": "Google Ads",
        "intro_desc": "Capture high-intent customers.",
        "subtitle": "Capture existing demand.",
        "price": "Mulai Rp999K",
        "price_idr": 999000,
        "price_unit": "/ bulan",
        "home_desc": "Tampilkan bisnis Anda ketika calon pelanggan sedang mencari produk atau layanan yang Anda tawarkan.",
        "features": [
            "Keyword research",
            "Campaign setup",
            "Conversion tracking",
            "Optimization",
            "Reporting",
        ],
        "cta_label": "Pelajari Google Ads →",
        "page_title": "Jasa Google Ads untuk UMKM | DOJO",
        "meta_desc": "Jasa Google Ads untuk UMKM. Jangkau calon pelanggan dengan niat beli tinggi di Google Search, lengkap dengan conversion tracking dan optimasi berkala.",
        "h1": "Jasa Google Ads untuk UMKM",
        "hero_desc": "Tangkap permintaan yang sudah ada. Saat calon pelanggan mengetikkan layanan Anda di Google, bisnis Anda siap tampil di momen yang paling tepat.",
        "audience": [
            "UMKM yang membutuhkan leads atau pertanyaan pelanggan dalam waktu lebih cepat",
            "Bisnis jasa, B2B, klinik, atau produk yang aktif dicari orang di Google",
            "Pemilik usaha yang pernah beriklan sendiri tetapi klik terasa mahal dan kurang terarah",
        ],
        "deliverables": [
            "Riset kata kunci berintensitas tinggi & penyusunan negative keywords",
            "Setup struktur kampanye dan penulisan teks iklan yang relevan",
            "Pemasangan conversion tracking (klik WhatsApp, form, atau panggilan)",
            "Optimasi berkala untuk efisiensi biaya per klik dan kualitas leads",
            "Laporan performa kampanye yang mudah dibaca pemilik bisnis",
        ],
        "faqs": [
            {
                "q": "Apakah biaya management fee sudah termasuk budget iklan Google?",
                "a": "Belum. Advertising budget dibayarkan langsung ke platform Google sesuai kemampuan bisnis Anda, terpisah dari management fee DOJO.",
            },
            {
                "q": "Berapa budget iklan minimal yang disarankan untuk UMKM?",
                "a": "Budget tergantung persaingan kata kunci dan wilayah target. Saat konsultasi, kami bantu menghitung estimasi budget harian yang masuk akal sebelum Anda mulai.",
            },
            {
                "q": "Apakah Google Ads tetap butuh website?",
                "a": "Sangat disarankan menggunakan website atau landing page yang jelas agar calon pelanggan yang mengklik iklan langsung memahami penawaran Anda dan mudah menghubungi via WhatsApp.",
            },
        ],
    },
    {
        "slug": "meta-ads",
        "num": "04",
        "name": "Meta Ads",
        "intro_desc": "Create demand and reach new customers.",
        "subtitle": "Create demand.",
        "price": "Mulai Rp999K",
        "price_idr": 999000,
        "price_unit": "/ bulan",
        "home_desc": "Jangkau calon pelanggan baru melalui Facebook dan Instagram dengan strategi advertising yang terukur.",
        "features": [
            "Audience research",
            "Campaign setup",
            "Retargeting",
            "Creative testing",
            "Optimization",
        ],
        "cta_label": "Pelajari Meta Ads →",
        "page_title": "Jasa Meta Ads untuk UMKM | DOJO",
        "meta_desc": "Jasa Meta Ads (Instagram & Facebook Ads) untuk UMKM. Bangun demand, jangkau audiens baru, dan ukur hasil kampanye secara transparan.",
        "h1": "Jasa Meta Ads untuk UMKM",
        "hero_desc": "Perkenalkan produk atau layanan Anda kepada audiens baru di Instagram dan Facebook yang belum tahu mereka membutuhkan bisnis Anda—dengan struktur kampanye yang terukur.",
        "audience": [
            "UMKM dengan produk visual, F&B, fashion, kecantikan, edukasi, atau jasa gaya hidup",
            "Bisnis yang ingin memperluas jangkauan pasar di luar pengikut organik",
            "Brand yang ingin menjalankan retargeting bagi pengunjung website atau media sosial",
        ],
        "deliverables": [
            "Riset audiens berdasarkan lokasi, minat, dan perilaku target pelanggan",
            "Setup struktur kampanye (awareness, traffic, leads/WhatsApp, atau retargeting)",
            "Pengujian variasi materi iklan (creative & copy testing)",
            "Setup Meta Pixel / tracking dasar jika terhubung ke website",
            "Optimasi rutin dan ringkasan hasil kampanye bulanan",
        ],
        "faqs": [
            {
                "q": "Apakah Meta Ads cocok untuk semua jenis UMKM?",
                "a": "Meta Ads sangat kuat untuk menciptakan minat (demand) secara visual. Namun untuk produk/jasa yang dicari mendadak saat dibutuhkan, Google Ads atau SEO sering kali lebih efektif. Kami bantu pilihkan yang paling pas.",
            },
            {
                "q": "Apakah budget iklan sudah termasuk dalam harga layanan?",
                "a": "Belum. Advertising budget dibayarkan terpisah langsung ke Meta (Facebook/Instagram), sehingga Anda memiliki kendali penuh atas pengeluaran iklan.",
            },
            {
                "q": "Apakah materi iklan (gambar/video) harus disiapkan klien?",
                "a": "Anda dapat mengirimkan foto atau video produk yang ada, dan kami bantu merumuskan arahan sudut pesan (angle) serta copywriting iklan yang jelas.",
            },
        ],
    },
]

HOME_FAQS = [
    {
        "q": "Apakah DOJO hanya melayani UMKM?",
        "a": "Fokus utama kami adalah UMKM dan bisnis yang sedang bertumbuh di Indonesia. Pendekatan, struktur harga, dan komunikasi kami dirancang agar relevan, praktis, dan terjangkau bagi pemilik bisnis.",
    },
    {
        "q": "Apakah saya harus mengambil semua layanan?",
        "a": "Tidak. Anda bisa memulai dari satu layanan yang paling dibutuhkan saat ini—misalnya Website terlebih dahulu, atau langsung Google Ads jika fondasi website sudah siap.",
    },
    {
        "q": "Apakah budget iklan termasuk dalam harga?",
        "a": "Tidak. Advertising budget untuk Meta Ads maupun Google Ads tidak termasuk dalam management fee DOJO dan dibayarkan terpisah sesuai anggaran yang Anda tentukan.",
    },
    {
        "q": "Apakah DOJO menjamin website masuk halaman pertama Google?",
        "a": "Tidak. Kami tidak memberikan klaim palsu seperti jaminan peringkat #1 Google karena algoritma pencarian bersifat dinamis. Kami berkomitmen menjalankan praktik SEO terbaik yang jujur, teknis, dan terukur.",
    },
    {
        "q": "Berapa lama SEO mulai terlihat hasilnya?",
        "a": "Perbaikan fondasi teknis dan indeksasi dapat berjalan dalam hitungan minggu, sedangkan peningkatan visibilitas dan trafik organik yang stabil umumnya terlihat dalam 3–6 bulan.",
    },
    {
        "q": "Berapa lama pembuatan website?",
        "a": "Rata-rata 5–10 hari kerja untuk website profil bisnis atau landing page UMKM, terhitung setelah seluruh materi dan informasi bisnis tersedia.",
    },
    {
        "q": "Apakah website sudah termasuk domain dan hosting?",
        "a": "Kami menyediakan opsi paket dengan domain dan hosting, atau pemasangan langsung di domain dan hosting milik Anda sendiri agar kendali aset tetap berada di tangan bisnis Anda.",
    },
    {
        "q": "Apakah bisa konsultasi terlebih dahulu?",
        "a": "Tentu. Anda bisa memulai dengan konsultasi gratis via WhatsApp. Ceritakan kondisi bisnis Anda saat ini, dan kami bantu menentukan langkah digital yang paling masuk akal.",
    },
]

SELECTED_PROJECTS = [
    {
        "project": "Katalog & Landing Page Konversi B2B",
        "industry": "Manufaktur Kemasan UMKM",
        "scope": "Website · SEO Foundation",
        "screen": "project-katalog",
        "screen_alt": "Screenshot katalog produk kemasan custom B2B dengan filter kategori dan tombol minta harga via WhatsApp",
        "challenge": "Calon pembeli grosir kesulitan melihat spesifikasi produk dan harus bertanya berulang kali lewat chat tanpa informasi awal yang rapi.",
        "solution": "Membangun website katalog ringan dengan struktur kategori produk yang jelas, fondasi SEO lokal, dan tombol permintaan penawaran langsung ke WhatsApp.",
        "result": "Proses informasi produk menjadi terpusat dalam satu tautan profesional yang siap dibagikan ke calon mitra maupun digunakan sebagai halaman tujuan iklan.",
    },
    {
        "project": "Struktur Pencarian Lokal & Optimasi Layanan",
        "industry": "Klinik Kesehatan & Perawatan",
        "scope": "Website · SEO · Google Ads",
        "screen": "project-klinik",
        "screen_alt": "Screenshot halaman layanan klinik gigi di desktop dan tampilan reservasi jam kunjungan di smartphone",
        "challenge": "Pasien di sekitar lokasi lebih sering menemukan kompetitor di Google ketika mencari layanan spesifik.",
        "solution": "Merapikan halaman layanan per kategori, mengoptimalkan struktur SEO lokal, dan menyiapkan kampanye Google Search untuk kata kunci berintensitas tinggi.",
        "result": "Calon pasien mendapatkan jalur informasi jadwal, lokasi, dan reservasi WhatsApp yang terstruktur sejak pencarian pertama.",
    },
    {
        "project": "Landing Page & Pengujian Kampanye Berbayar",
        "industry": "Kuliner & Katering Harian",
        "scope": "Meta Ads · Conversion Tracking",
        "screen": "project-katering",
        "screen_alt": "Screenshot landing page katering harian nasi box kantor dengan jadwal menu mingguan dan tombol pemesanan WhatsApp",
        "challenge": "Promosi sebelumnya hanya mengandalkan posting organik dan boost post tanpa pemisahan audiens atau pengukuran konversi.",
        "solution": "Menyusun struktur kampanye Meta Ads terpisah untuk audiens baru dan retargeting, disertai pengujian variasi pesan penawaran yang mengarah ke WhatsApp.",
        "result": "Pengambilan keputusan materi iklan menjadi lebih terarah karena setiap kampanye diukur berdasarkan respons yang relevan.",
    },
]

ARTICLES = load_markdown_articles(Path(__file__).resolve().parent.parent / "content" / "insight")
