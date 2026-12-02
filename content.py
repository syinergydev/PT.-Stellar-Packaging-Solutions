# -*- coding: utf-8 -*-
"""
Content for the Stellar Packaging Solutions website (English / Indonesian).

Rules followed:
- Every technical figure comes from the original website (gauge, colours, web width,
  registration, substrates). Nothing else is invented.
- Strings are (en, id) tuples so both languages sit side by side and cannot drift apart.
"""

# --------------------------------------------------------------------------- company
COMPANY = {
    "legal": "PT Stellar Packaging Solutions",
    "brand": "Stellar Packaging",
    "sub": "SOLUTIONS",
    "email": "sales@stellarpackagingsolutions.com",
    "wa_number": "6281232551707",
    "wa_display": "+62 812-3255-1707",
    "address_lines": ["Buluresik, Manduro MG, Ngoro", "Mojokerto, Jawa Timur 61384"],
    "address_flat": "Buluresik, Manduro MG, Ngoro, Mojokerto, Jawa Timur 61384",
    "maps": "https://maps.google.com/?q=Buluresik+Manduro+MG+Ngoro+Mojokerto+Jawa+Timur+61384",
}

# --------------------------------------------------------------------------- navigation
# key -> (slug_en, slug_id)
SLUGS = {
    "home": ("", ""),
    "about": ("about", "tentang-kami"),
    "products": ("products", "produk"),
    "industries": ("industries", "industri"),
    "production": ("production-quality", "produksi-kualitas"),
    "contact": ("contact", "kontak"),
}
NAV = [  # key, label
    ("about", ("About us", "Tentang kami")),
    ("products", ("Products & solutions", "Produk & solusi")),
    ("industries", ("Industries", "Industri")),
    ("production", ("Production & quality", "Produksi & kualitas")),
]

# --------------------------------------------------------------------------- capability (verified, from original site)
CAPABILITY = [
    (("Print process", "Proses cetak"), ("Rotogravure", "Rotogravure")),
    (("Colours", "Warna"), ("Up to 9", "Hingga 9")),
    (("Web width", "Lebar web"), ("Up to 1,250 mm", "Hingga 1.250 mm")),
    (("Substrates", "Substrat"), ("CPP · LLDPE · PET · BOPP", "CPP · LLDPE · PET · BOPP")),
    (("Film gauge", "Ketebalan film"), ("25–80 µm", "25–80 µm")),
    (("Registration", "Register"), ("±0.1 mm", "±0,1 mm")),
    (("Formats", "Format"), ("Rolls · bags · pouches", "Roll · kantong · pouch")),
]
CAPABILITY_NOTE = (
    "Specifications depend on structure and application. Technical datasheets and minimum order quantities are available on request.",
    "Spesifikasi bergantung pada struktur dan aplikasi. Lembar data teknis dan jumlah pesanan minimum tersedia atas permintaan.",
)
QUALITY_CHECKS = [
    ("Registration", "Register"),
    ("Colour density", "Densitas warna"),
    ("Coefficient of friction", "Koefisien gesek"),
    ("Seal strength", "Kekuatan seal"),
    ("Gauge", "Ketebalan"),
]
QUALITY_SENTENCE = (
    "Registration, colour density, coefficient of friction, seal strength and gauge are checked throughout production and before dispatch.",
    "Register, densitas warna, koefisien gesek, kekuatan seal, dan ketebalan diperiksa selama produksi dan sebelum pengiriman.",
)
SPECIALIZATION_NOTE = (
    "Tissue and hygiene is our current specialization. Other structures and formats are confirmed job by job.",
    "Tisu dan higiene merupakan spesialisasi kami saat ini. Struktur dan format lainnya dikonfirmasi per pesanan.",
)

# --------------------------------------------------------------------------- products
# group: tissue | lamination | format
PRODUCTS = [
    {
        "slug": "cpp-overwrap-rolls", "group": "tissue", "img": "cpp-pack",
        "name": ("CPP overwrap rolls", "Roll overwrap CPP"),
        "desc": ("High-clarity printed film for automatic tissue wrapping lines. Printed in up to nine colours and supplied on reels made to your core and roll diameter.",
                 "Film cetak berkejernihan tinggi untuk lini pembungkus tisu otomatis. Dicetak hingga sembilan warna dan dipasok dalam roll sesuai core dan diameter roll Anda."),
        "apps": ("Tissue soft packs on automatic wrapping lines.", "Kemasan soft pack tisu pada lini pembungkus otomatis."),
        "alt": ("CPP tissue soft pack", "Kemasan soft pack tisu CPP"),
        "specs": [(("Gauge", "Ketebalan"), ("25–50 µm", "25–50 µm")),
                  (("Print", "Cetak"), ("Up to 9 colours", "Hingga 9 warna")),
                  (("Format", "Format"), ("To your core & roll diameter", "Sesuai core & diameter roll"))],
    },
    {
        "slug": "lldpe-bundle-bags", "group": "tissue", "img": "bundle-pack",
        "name": ("LLDPE bundle bags", "Kantong bundel LLDPE"),
        "desc": ("Tough, gusseted bags for tissue and towel multipacks. Printed in up to nine colours.",
                 "Kantong gusset kuat untuk bundel tisu dan towel. Dicetak hingga sembilan warna."),
        "apps": ("Tissue and towel multipacks.", "Bundel multipack tisu dan towel."),
        "alt": ("LLDPE tissue multipack bundle", "Bundel multipack tisu LLDPE"),
        "specs": [(("Gauge", "Ketebalan"), ("40–80 µm", "40–80 µm")),
                  (("Print", "Cetak"), ("Up to 9 colours", "Hingga 9 warna")),
                  (("Format", "Format"), ("Gusseted bundle bags", "Kantong bundel gusset"))],
    },
    {
        "slug": "solvent-based-lamination", "group": "lamination", "img": "solvent-based",
        "name": ("Solvent-based lamination", "Laminasi berbasis pelarut"),
        "desc": ("Controlled adhesive coating and drying for demanding multilayer structures.",
                 "Pelapisan perekat dan pengeringan terkendali untuk struktur multilapis."),
        "apps": ("Multilayer structures, specified around your product and filling line.",
                 "Struktur multilapis, disesuaikan dengan produk dan lini pengisian Anda."),
        "alt": ("Illustration of solvent-based laminating equipment", "Ilustrasi mesin laminasi berbasis pelarut"),
        "caption": ("Illustration of laminating equipment, not a photograph of the Stellar plant.",
                    "Ilustrasi mesin laminasi, bukan foto pabrik Stellar."),
        "specs": [],
    },
    {
        "slug": "solvent-free-lamination", "group": "lamination", "img": "solvent-free",
        "name": ("Solvent-free lamination", "Laminasi tanpa pelarut"),
        "desc": ("Efficient adhesive application for selected film combinations.",
                 "Aplikasi perekat efisien untuk kombinasi film terpilih."),
        "apps": ("Selected film combinations, confirmed job by job.", "Kombinasi film terpilih, dikonfirmasi per pesanan."),
        "alt": ("Illustration of solvent-free laminating equipment", "Ilustrasi mesin laminasi tanpa pelarut"),
        "caption": ("Illustration of laminating equipment, not a photograph of the Stellar plant.",
                    "Ilustrasi mesin laminasi, bukan foto pabrik Stellar."),
        "specs": [],
    },
    {
        "slug": "centre-seal", "group": "format", "icon": "centre",
        "name": ("Centre seal", "Centre seal"),
        "shape": ("Back seam", "Seal belakang"),
        "desc": ("A finished format built around a seal along the back seam.",
                 "Format kemasan dengan seal di sepanjang sambungan belakang."),
        "apps": ("Centre-seal bags for food packaging.", "Kantong centre seal untuk kemasan makanan."),
        "specs": [],
    },
    {
        "slug": "stand-up-pouch", "group": "format", "icon": "standup",
        "name": ("Stand-up pouch", "Stand-up pouch"),
        "shape": ("Expandable base", "Dasar mengembang"),
        "desc": ("A pouch with an expandable base, so the pack can stand on the shelf.",
                 "Pouch dengan dasar mengembang agar kemasan dapat berdiri di rak."),
        "apps": None,
        "specs": [],
    },
    {
        "slug": "three-side-seal", "group": "format", "icon": "threeside",
        "name": ("Three-side seal", "Three-side seal"),
        "shape": ("Three sealed edges", "Tiga sisi tersegel"),
        "desc": ("A pouch with three sealed edges, filled through the open side.",
                 "Pouch dengan tiga sisi tersegel, diisi melalui sisi yang terbuka."),
        "apps": ("Three-side-seal pouches for food packaging.", "Pouch three-side seal untuk kemasan makanan."),
        "specs": [],
    },
    {
        "slug": "side-gusset", "group": "format", "icon": "gusset",
        "name": ("Side gusset", "Side gusset"),
        "shape": ("Folded side panels", "Lipatan di samping"),
        "desc": ("A bag with folded side panels that open out when filled.",
                 "Kantong dengan lipatan di samping yang membuka saat diisi."),
        "apps": None,
        "specs": [],
    },
    {
        "slug": "flat-bottom", "group": "format", "icon": "flat",
        "name": ("Flat bottom", "Flat bottom"),
        "shape": ("Flat, box-shaped base", "Dasar datar berbentuk kotak"),
        "desc": ("A pack with a flat, box-shaped base.", "Kemasan dengan dasar datar berbentuk kotak."),
        "apps": None,
        "specs": [],
    },
]
GROUPS = {
    "tissue": (("Tissue packaging", "Kemasan tisu"),
               ("Overwrap rolls and bundle bags, shaped by the everyday demands of tissue converting.",
                "Roll overwrap dan kantong bundel, dibentuk oleh kebutuhan sehari-hari proses converting tisu.")),
    "lamination": (("Lamination", "Laminasi"),
                   ("Two lamination routes, chosen around the structure your product needs.",
                    "Dua jalur laminasi, dipilih sesuai struktur yang dibutuhkan produk Anda.")),
    "format": (("Finished formats", "Format kemasan"),
               ("A different shape for every brief.", "Bentuk yang berbeda untuk setiap kebutuhan.")),
}
FORMAT_NOTE = (
    "Shaded edges show seals; dashed lines show folds. Illustrative formats.",
    "Area berwarna menunjukkan seal; garis putus-putus menunjukkan lipatan. Ilustrasi format.",
)
UNSPECIFIED_APPS = (
    "Suitability depends on your product and filling line. Confirmed job by job.",
    "Kesesuaian bergantung pada produk dan lini pengisian Anda. Dikonfirmasi per pesanan.",
)
UNSPECIFIED_SPECS = (
    "Specifications are confirmed job by job.", "Spesifikasi dikonfirmasi per pesanan.",
)

# --------------------------------------------------------------------------- industries (all eight originals)
INDUSTRIES = [
    {"slug": "food", "img": "food", "name": ("Food", "Makanan"),
     "tag": ("Printed roll stock for everyday products.", "Roll film cetak untuk produk sehari-hari."),
     "prio": ("Seal integrity · print consistency", "Integritas seal · konsistensi cetak"),
     "fmt": ("Roll stock, centre-seal bags and three-side-seal pouches.", "Roll film, kantong centre seal, dan pouch three-side seal."),
     "alt": ("Food flexible packaging examples", "Contoh kemasan fleksibel makanan")},
    {"slug": "frozen-food", "img": "frozen", "name": ("Frozen food", "Makanan beku"),
     "tag": ("Made around the cold chain.", "Disesuaikan dengan rantai dingin."),
     "prio": ("Low-temperature toughness · secure seals", "Ketahanan suhu rendah · seal yang kuat"),
     "fmt": ("Film and pouch specifications matched to storage and handling.", "Spesifikasi film dan pouch disesuaikan dengan penyimpanan dan penanganan."),
     "alt": ("Frozen food flexible packaging examples", "Contoh kemasan fleksibel makanan beku")},
    {"slug": "personal-care", "img": "personal-care", "name": ("Personal care", "Perawatan diri"),
     "tag": ("Clean presentation. Dependable protection.", "Tampilan bersih. Perlindungan andal."),
     "prio": ("Moisture retention · clean opening", "Retensi kelembapan · kemudahan buka"),
     "fmt": ("Wipes, personal-care sachets and refill packaging.", "Kemasan tisu basah, saset perawatan diri, dan isi ulang."),
     "alt": ("Personal care flexible packaging examples", "Contoh kemasan fleksibel perawatan diri")},
    {"slug": "beverages", "img": "beverage", "name": ("Beverages", "Minuman"),
     "tag": ("Aroma and freshness, considered.", "Aroma dan kesegaran diperhatikan."),
     "prio": ("Moisture protection · seal consistency", "Perlindungan kelembapan · konsistensi seal"),
     "fmt": ("Sachets, pouches and roll stock for powders and ingredients.", "Saset, pouch, dan roll film untuk bubuk dan bahan minuman."),
     "alt": ("Beverages flexible packaging examples", "Contoh kemasan fleksibel minuman")},
    {"slug": "health-nutrition", "img": "health", "name": ("Health & nutrition", "Kesehatan & nutrisi"),
     "tag": ("The right structure for each portion.", "Struktur tepat untuk setiap porsi."),
     "prio": ("Barrier performance · portion control", "Kinerja barrier · kontrol porsi"),
     "fmt": ("Sachets and pouches for nutrition powders and supplements.", "Saset dan pouch untuk bubuk nutrisi dan suplemen."),
     "alt": ("Health & nutrition flexible packaging examples", "Contoh kemasan fleksibel kesehatan & nutrisi")},
    {"slug": "home-care", "img": "home-care", "name": ("Home care", "Perawatan rumah"),
     "tag": ("Practical packs for daily essentials.", "Kemasan praktis untuk kebutuhan harian."),
     "prio": ("Leak resistance · formulation compatibility", "Ketahanan bocor · kompatibilitas formulasi"),
     "fmt": ("Refill pouches, sachets and roll stock for household products.", "Pouch isi ulang, saset, dan roll film untuk produk rumah tangga."),
     "alt": ("Home care flexible packaging examples", "Contoh kemasan fleksibel perawatan rumah")},
    {"slug": "seasonings-oils", "img": "seasonings", "name": ("Seasonings & oils", "Bumbu & minyak"),
     "tag": ("Contain the flavour. Carry the brand.", "Menjaga rasa. Membawa merek."),
     "prio": ("Aroma retention · grease resistance", "Retensi aroma · ketahanan minyak"),
     "fmt": ("Flexible packs for condiments, sauces and edible oils.", "Kemasan fleksibel untuk bumbu, saus, dan minyak pangan."),
     "alt": ("Seasonings & oils flexible packaging examples", "Contoh kemasan fleksibel bumbu & minyak")},
    {"slug": "snacks-confectionery", "img": "snacks", "name": ("Snacks & confectionery", "Camilan & kembang gula"),
     "tag": ("Freshness with shelf presence.", "Kesegaran dengan daya tarik rak."),
     "prio": ("Crispness · shelf impact", "Kerenyahan · daya tarik rak"),
     "fmt": ("Pillow packs, printed roll stock and pouches.", "Pillow pack, roll film cetak, dan pouch."),
     "alt": ("Snacks & confectionery flexible packaging examples", "Contoh kemasan fleksibel camilan & kembang gula")},
]
IMAGE_NOTE = ("Images illustrate packaging applications.", "Gambar mengilustrasikan aplikasi kemasan.")

# --------------------------------------------------------------------------- production stages
STAGES = [
    {"slug": "cylinder", "img": "cylinder", "name": ("Cylinder engraving", "Pengukiran silinder"),
     "head": ("It starts with the detail.", "Dimulai dari detail."),
     "text": ("Engraved cylinders carry your artwork into every print repeat.", "Silinder terukir membawa desain Anda ke setiap pengulangan cetak."),
     "alt": ("Engraved cylinder on the rotogravure press", "Silinder terukir pada mesin rotogravure")},
    {"slug": "colour", "img": "pantone", "img2": "gold-ink", "name": ("Colour preparation", "Persiapan warna"),
     "head": ("Your colour. Held consistent.", "Warna Anda. Tetap konsisten."),
     "text": ("Colour references connect approved artwork to the production floor. Ink and cylinder then work together to reproduce the finish your pack needs.",
              "Referensi warna menghubungkan desain yang disetujui dengan proses produksi. Tinta dan silinder kemudian bekerja bersama untuk menghasilkan tampilan kemasan Anda."),
     "alt": ("Pantone colour references", "Referensi warna Pantone"),
     "alt2": ("Gold ink on a printing cylinder", "Tinta emas pada silinder cetak")},
    {"slug": "printing", "img": "printing", "name": ("Rotogravure printing", "Pencetakan rotogravure"),
     "head": ("From artwork to a moving web.", "Dari desain ke gulungan film."),
     "text": ("Rotogravure printing brings colour and registration together on the film.", "Pencetakan rotogravure menyatukan warna dan register pada film."),
     "alt": ("Printed film on the rotogravure line", "Film cetak pada lini rotogravure")},
    {"slug": "slitting", "img": "slitting", "name": ("Slitting and winding", "Slitting dan penggulungan"),
     "head": ("Prepared for your production line.", "Siap untuk lini produksi Anda."),
     "text": ("Printed film is slit and wound to the reel dimensions your equipment needs.", "Film cetak dipotong dan digulung sesuai dimensi yang dibutuhkan mesin Anda."),
     "alt": ("Finished film rolls on the slitter", "Roll film jadi pada mesin slitter")},
    {"slug": "inspection", "img": "inspection", "name": ("Inspection", "Inspeksi"),
     "head": ("Every roll deserves a closer look.", "Setiap roll diperiksa dengan teliti."),
     "text": ("Registration and print quality are checked throughout production and before dispatch.", "Register dan kualitas cetak diperiksa selama produksi dan sebelum pengiriman."),
     "alt": ("Web inspection camera monitoring printed film", "Kamera inspeksi web memantau film cetak")},
    {"slug": "quality", "img": None, "name": ("Quality control", "Pengendalian kualitas"),
     "head": ("Precision is a production habit.", "Presisi adalah kebiasaan produksi."),
     "text": QUALITY_SENTENCE,
     "alt": ("", "")},
]

# --------------------------------------------------------------------------- SPS Corporate network (logos cropped from the supplied reference image)
# NOTE: provisional assets. Replace assets/sps/*.png with original high-resolution files when available.
NETWORK = [
    ("sun-paper-source", "PT Sun Paper Source"),
    ("sopanusa", "PT Sopanusa Tissue & Packaging Saranasukses (Sopanusa)"),
    ("star-paper", "Star Paper"),
    ("mekabox-international", "PT Mekabox International"),
    ("sinergy-power-source", "Sinergy Power Source"),
    ("surabaya-mekabox", "PT Surabaya Mekabox (SMB)"),
    ("superior-prima-sukses", "Superior Prima Sukses"),
    ("kis", "KIS"),
    ("life-industrial-first-state", "LIFE Industrial First State"),
    ("psa", "PSA"),
    ("supreme-paper-solution", "Supreme Paper Solution"),
    ("hica-asian-eatery", "HICA Asian Eatery"),
    ("superior-porcelain-sukses", "Superior Porcelain Sukses"),
    ("sentra-pertanian-slimrawa", "PT Sentra Pertanian Slimrawa"),
]
SPS = {
    "confirmed": {
        "title": ("Part of SPS Corporate", "Bagian dari SPS Corporate"),
        "text": ("Stellar Packaging Solutions is connected with SPS Corporate, a diversified business group with interests in paper manufacturing, packaging, energy and engineering services, construction, property development, and hospitality.",
                 "Stellar Packaging Solutions merupakan bagian dari jaringan perusahaan SPS Corporate, sebuah grup usaha yang bergerak di bidang manufaktur kertas, kemasan, energi dan layanan teknik, konstruksi, pengembangan properti, serta hospitality."),
    },
    "neutral": {
        "title": ("Our corporate network", "Jaringan korporasi kami"),
        "text": ("Stellar Packaging Solutions is connected with a network of companies across paper, packaging and related industries.",
                 "Stellar Packaging Solutions terhubung dengan jaringan perusahaan di bidang kertas, kemasan, dan industri terkait."),
    },
    "note": ("Logos belong to their respective companies.", "Logo merupakan milik masing-masing perusahaan."),
    "aria": ("Companies in the corporate network", "Perusahaan dalam jaringan korporasi"),
}
