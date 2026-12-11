"""
Home Page Generator
Renders the corporate home page for Asabiyyah Technologies Ltd.
"""
from src.components.seo import render_head
from src.components.header import render_header
from src.components.footer import render_footer
from src.components.service_card import render_service_card
from src.components.disclaimer_box import render_disclaimer_box
from src.components.faq_section import render_faq_section, build_faq_schema

def render_home_page(company_data, services_data, products_data, team_data, faqs_data=None):
    # Service Cards HTML
    services_cards_html = "\n".join([render_service_card(s, detailed=False) for s in services_data])
    home_faqs = (faqs_data or {}).get("home", [])
    faq_html = render_faq_section(home_faqs, section_bg="bg-slate-50/70")

    base_url = "https://www.asabiyyah.com"
    extra_nodes = [
        {
            "@type": "OfferCatalog",
            "@id": f"{base_url}/#service-catalog",
            "name": "Asabiyyah Commercial Engineering Practices",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": s["title"],
                        "description": s["description"],
                        "url": f"{base_url}/services#{s['slug']}",
                        "provider": {"@id": f"{base_url}/#organization"}
                    }
                }
                for s in services_data
            ]
        },
        {
            "@type": "SoftwareApplication",
            "name": "Dila: Community Savings & Adashe Ledger",
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Android, iOS, Web",
            "inLanguage": ["en", "ha"],
            "softwareVersion": "Closed-Cohort Alpha Pilot",
            "url": "https://dila-pilot.asabiyyah.com",
            "description": "Offline-first, English and Hausa non-custodial double-entry ledger software tool for rotating community savings (Adashe, Esusu, Ajo) and cooperatives.",
            "creator": {"@id": f"{base_url}/#organization"}
        }
    ]
    faq_schema = build_faq_schema(home_faqs)
    if faq_schema:
        extra_nodes.append(faq_schema)

    # Head & SEO / AEO
    head_html = render_head(
        title="Asabiyyah Technologies Ltd | Software, AI & Offline Systems",
        description="Asabiyyah Technologies Ltd (RC 9918400) builds custom software, applied AI, process automation, data analytics, and offline-first systems in Nigeria.",
        canonical_path="/",
        page_type="WebPage",
        extra_graph_nodes=extra_nodes,
        extra_meta_tags=[
            ("business-profile-verification", "oPXW5e7ul17TfX6W0iiEvUIfoM0AjS0t8Qx4Tk6og5U")
        ]
    )

    header_html = render_header(active_route="/", company_data=company_data)
    footer_html = render_footer(company_data=company_data)

    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
{head_html}
<body class="bg-white text-slate-900 antialiased selection:bg-amber-100 selection:text-amber-900">
  {header_html}

  <main id="main-content">
    <!-- HERO SECTION (Split 7:5 Desktop) -->
    <section class="relative overflow-hidden bg-gradient-to-b from-slate-50 via-white to-white pt-16 pb-20 lg:pt-24 lg:pb-32 border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-8 items-center">
          
          <!-- Left Column (7 cols) -->
          <div class="lg:col-span-7">
            <!-- Institutional Verification Badge -->
            <div class="inline-flex items-center gap-2.5 px-3.5 py-1.5 rounded-full bg-slate-100 border border-slate-200 text-slate-800 text-xs font-semibold mb-6">
              <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
              <span>Federal Republic of Nigeria · RC 9918400</span>
            </div>

            <h1 class="text-4xl sm:text-5xl lg:text-6xl font-extrabold text-[#0A192F] tracking-tight font-display leading-[1.1] mb-6">
              Engineering <span class="text-transparent bg-clip-text bg-gradient-to-r from-[#0D2B4E] via-[#1B2A4A] to-blue-700">High-Integrity</span> Systems for African Realities.
            </h1>

            <p class="text-lg sm:text-xl text-slate-600 leading-relaxed font-normal max-w-2xl mb-8" data-speakable="true">
              Asabiyyah Technologies Ltd is an African technology house (RC 9918400). We engineer custom enterprise software, grounded artificial intelligence systems, and offline-first digital infrastructure built for real-world African connectivity and institutional constraints.
            </p>

            <!-- Action CTAs -->
            <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-4 mb-12">
              <a href="/services" class="inline-flex items-center justify-center px-7 py-3.5 text-base font-semibold text-white bg-[#0D2B4E] hover:bg-[#0A192F] rounded-xl shadow-md hover:shadow-lg transition-all focus:outline-none focus:ring-2 focus:ring-blue-600 focus:ring-offset-2">
                <span>Explore Commercial Practices</span>
                <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
              </a>
              <a href="/contact" class="inline-flex items-center justify-center px-7 py-3.5 text-base font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 rounded-xl shadow-sm transition-all focus:outline-none focus:ring-2 focus:ring-slate-400">
                Start a Conversation
              </a>
            </div>

            <!-- Trust Bar / Key Proof Points -->
            <div class="pt-8 border-t border-slate-200/80 grid grid-cols-2 sm:grid-cols-4 gap-6 text-left">
              <div>
                <div class="font-extrabold text-2xl text-[#0A192F] font-display">RC 9918400</div>
                <div class="text-xs text-slate-500 font-medium">CAMA 2020 Reg</div>
              </div>
              <div>
                <div class="font-extrabold text-2xl text-[#0A192F] font-display">4 Practices</div>
                <div class="text-xs text-slate-500 font-medium">Commercial Services</div>
              </div>
              <div>
                <div class="font-extrabold text-2xl text-[#0A192F] font-display">Offline-First</div>
                <div class="text-xs text-slate-500 font-medium">Edge Sync Architecture</div>
              </div>
              <div>
                <div class="font-extrabold text-2xl text-[#0A192F] font-display">Jigawa, NG</div>
                <div class="text-xs text-slate-500 font-medium">Corporate HQ</div>
              </div>
            </div>
          </div>

          <!-- Right Column (5 cols): Sovereign Identity Card -->
          <div class="lg:col-span-5">
            <div class="relative mx-auto max-w-md lg:max-w-none">
              <!-- Decorative subtle backdrop blur -->
              <div class="absolute -inset-1 bg-gradient-to-r from-blue-600 to-amber-500 rounded-3xl opacity-20 blur-xl"></div>
              
              <div class="relative bg-white rounded-3xl p-8 border border-slate-200/90 shadow-xl">
                <!-- Card Header (Refined Original Identity) -->
                <div class="flex items-center justify-between pb-6 border-b border-slate-100">
                  <div class="flex items-center gap-3">
                    <img src="/assets/brand/asabiyyah-mark.png" alt="Asabiyyah Technologies Ltd Emblem" width="44" height="44" class="w-11 h-11 object-contain shrink-0">
                    <div>
                      <img src="/assets/brand/asabiyyah-wordmark.png" alt="ASABIYYAH" width="136" height="17" class="h-[16px] w-auto object-contain object-left">
                      <span class="text-[9.5px] tracking-[0.22em] font-bold uppercase block mt-1 leading-none">
                        <span class="text-[#C8960C]">TECHNOLOGIES</span> <span class="text-[#0A192F]">LTD</span>
                      </span>
                    </div>
                  </div>
                  <span class="px-2.5 py-1 rounded-md bg-emerald-50 text-emerald-700 text-xs font-bold border border-emerald-200">ACTIVE</span>
                </div>

                <!-- Motto Quote -->
                <div class="py-6 border-b border-slate-100">
                  <div class="text-xs font-bold uppercase tracking-wider text-[#C8960C] mb-1">Corporate Motto</div>
                  <p class="text-xl font-extrabold text-[#0A192F] font-display">
                    "Building Technology That Matters."
                  </p>
                  <p class="text-xs text-slate-500 mt-2">
                    Official letterhead declaration grounded in practical execution, zero hype, and measurable community utility.
                  </p>
                </div>

                <!-- Corporate Registry Specs -->
                <div class="py-6 space-y-3 text-xs">
                  <div class="flex items-center justify-between">
                    <span class="text-slate-500 font-medium">Registration Authority</span>
                    <span class="font-semibold text-slate-800">CAC Nigeria (CAMA 2020)</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-500 font-medium">Corporate Registration No.</span>
                    <span class="font-mono font-bold text-[#0D2B4E]">RC 9918400</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-500 font-medium">Tax ID Number (TIN)</span>
                    <span class="font-mono text-slate-700">2621713612761</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-500 font-medium">Registered Capital</span>
                    <span class="font-semibold text-slate-800">₦5,000,000 (Fully Issued)</span>
                  </div>
                  <div class="flex items-center justify-between">
                    <span class="text-slate-500 font-medium">Registered Head Office</span>
                    <span class="font-medium text-slate-700 text-right">Babura, Jigawa State</span>
                  </div>
                </div>

                <!-- Link to Legal & CAC Record -->
                <div class="pt-4 border-t border-slate-100">
                  <a href="/about#legal" class="text-xs font-semibold text-[#0D2B4E] hover:text-blue-700 flex items-center justify-between">
                    <span>Inspect corporate governance disclosures</span>
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                  </a>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>

    <!-- CORPORATE PHILOSOPHY & THESIS SECTION -->
    <section class="py-20 bg-white border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="max-w-3xl mb-12">
          <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">Corporate Foundation</span>
          <h2 class="text-3xl sm:text-4xl font-extrabold text-[#0A192F] font-display tracking-tight">
            The Philosophy of <span class="italic text-[#0D2B4E]">'Asabiyyah</span> (عصبية)
          </h2>
          <p class="text-base text-slate-600 mt-4 leading-relaxed">
            Formulated by the 14th-century North African historian and philosopher Ibn Khaldun, <em>'Asabiyyah</em> denotes social cohesion, communal solidarity, mutual responsibility, and shared resolve.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="p-8 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="w-10 h-10 rounded-xl bg-amber-100 text-amber-800 flex items-center justify-center font-bold text-sm mb-4">01</div>
            <h3 class="text-lg font-bold text-[#0A192F] mb-2 font-display">Code-Enforced Trust</h3>
            <p class="text-sm text-slate-600 leading-relaxed">
              We reject opaque systems. Natural communal trust is reinforced by mathematical double-entry ledgers, cryptographic proofs, and deterministic schedules.
            </p>
          </div>

          <div class="p-8 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="w-10 h-10 rounded-xl bg-blue-100 text-[#0D2B4E] flex items-center justify-center font-bold text-sm mb-4">02</div>
            <h3 class="text-lg font-bold text-[#0A192F] mb-2 font-display">Resilience in Constraints</h3>
            <p class="text-sm text-slate-600 leading-relaxed">
              Software must not break when networks fail. We architect offline-first data engines with local SQLite databases that smoothly synchronize when connections return.
            </p>
          </div>

          <div class="p-8 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="w-10 h-10 rounded-xl bg-slate-200 text-slate-800 flex items-center justify-center font-bold text-sm mb-4">03</div>
            <h3 class="text-lg font-bold text-[#0A192F] mb-2 font-display">Zero Speculation</h3>
            <p class="text-sm text-slate-600 leading-relaxed">
              We claim only what is engineered, tested, and audited. We deliver functional code and verified outcomes rather than speculative technology hype.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- COMMERCIAL PRACTICES SECTION -->
    <section class="py-20 bg-slate-50/60 border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col md:flex-row md:items-end justify-between mb-12">
          <div>
            <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">Our Capabilities</span>
            <h2 class="text-3xl sm:text-4xl font-extrabold text-[#0A192F] font-display tracking-tight">
              Commercial Engineering Practices
            </h2>
            <p class="text-sm text-slate-600 max-w-2xl mt-2" data-speakable="true">
              Four focused practices delivering six integrated core capabilities: Custom Software Engineering, AI and Intelligent Systems, Business Process Automation, Data Engineering and Analytics, Digital Infrastructure, and Offline-First Multilingual Technology.
            </p>
          </div>
          <div class="mt-4 md:mt-0">
            <a href="/services" class="inline-flex items-center text-sm font-semibold text-[#0D2B4E] hover:text-blue-700">
              <span>View full practice specifications</span>
              <svg class="w-4 h-4 ml-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </a>
          </div>
        </div>

        <!-- 6 Core Capabilities Strip -->
        <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3 mb-10">
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">Custom Software Engineering</div>
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">AI &amp; Intelligent Systems</div>
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">Business Process Automation</div>
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">Data Engineering &amp; Analytics</div>
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">Digital Infrastructure</div>
          <div class="bg-white rounded-xl border border-slate-200 px-3.5 py-3 text-xs font-semibold text-[#0D1B3E]">Offline-First &amp; Multilingual Tech</div>
        </div>

        <!-- 4 Practices Grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          {services_cards_html}
        </div>
      </div>
    </section>

    <!-- PRODUCTS & INITIATIVES SPOTLIGHT SECTION -->
    <section class="py-20 bg-white border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="mb-12">
          <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">Internal Technology &amp; R&amp;D</span>
          <h2 class="text-3xl sm:text-4xl font-extrabold text-[#0A192F] font-display tracking-tight">
            Demonstrated Products &amp; Initiatives
          </h2>
          <p class="text-sm text-slate-600 max-w-2xl mt-2">
            Asabiyyah develops internal platforms that validate our engineering capabilities under rigorous real-world conditions.
          </p>
        </div>

        <div class="space-y-10">
          <!-- Spotlight 1: Dila -->
          <div class="bg-gradient-to-br from-amber-50/40 via-white to-slate-50 rounded-2xl border border-amber-200/80 p-8 sm:p-10 shadow-sm">
            <div class="flex flex-wrap items-center justify-between gap-4 pb-6 border-b border-amber-200/60">
              <div class="flex items-center gap-3">
                <span class="text-xs font-bold uppercase tracking-wider text-amber-900 bg-amber-100 px-2.5 py-1 rounded">Commercial Flagship</span>
                <span class="text-xs font-semibold text-slate-500">Tier 1 Product</span>
              </div>
              <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-semibold bg-amber-100 text-amber-900 border border-amber-300">
                <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                <span>Closed-Cohort Alpha Pilot Validation</span>
              </div>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center pt-8">
              <div class="lg:col-span-8">
                <div class="flex items-center gap-3 mb-4">
                  <img src="/assets/products/dila/dila_primary_asabiyyah.svg" alt="Dila Brandmark" class="h-9 w-auto">
                </div>
                <h3 class="text-2xl sm:text-3xl font-extrabold text-[#0A192F] font-display mb-2">
                  Dila: Community Savings &amp; Adashe Ledger
                </h3>
                <p class="text-base font-semibold text-[#0D2B4E] mb-3">
                  Offline-First, English &amp; Hausa Software for Community Finance.
                </p>
                <p class="text-sm text-slate-600 leading-relaxed mb-6" data-speakable="true">
                  Over 48.8 million Nigerian adults save in informal rotating community circles (Adashe, Esusu, Ajo). Dila is an offline-first, English and Hausa non-custodial ledger tool replacing chaotic paper notebooks with code-enforced double-entry accounting, deterministic payout schedules, and printable QR cash reconciliation bridges.
                </p>

                <!-- 4 Highlights -->
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-6">
                  <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs">
                    <strong class="text-slate-900 block mb-0.5">Double-Entry Accounting</strong>
                    <span class="text-slate-600">Zero-dependency relational balance enforcement.</span>
                  </div>
                  <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs">
                    <strong class="text-slate-900 block mb-0.5">Printable QR Bridge</strong>
                    <span class="text-slate-600">Physical cash collection reconciliation for field markets.</span>
                  </div>
                  <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs">
                    <strong class="text-slate-900 block mb-0.5">Offline SQLite Engine</strong>
                    <span class="text-slate-600">Local record keeping with asynchronous server sync.</span>
                  </div>
                  <div class="p-3 bg-white rounded-lg border border-slate-200 text-xs">
                    <strong class="text-slate-900 block mb-0.5">English &amp; Hausa Interface</strong>
                    <span class="text-slate-600">Multilingual access across 20 functional ledger modules.</span>
                  </div>
                </div>

                <!-- Regulatory Callout -->
                {render_disclaimer_box("regulatory", "Non-Custodial Software Notice", "Dila is a strictly non-custodial software infrastructure tool. Dila is NOT a licensed bank, payment service provider (PSP), lender, or deposit-taking institution. All financial transactions route directly through Central Bank of Nigeria (CBN)-licensed commercial banks and regulated payment providers.")}

                <div class="mt-6 flex flex-wrap items-center gap-4">
                  <a href="/products#dila" class="inline-flex items-center px-5 py-2.5 text-sm font-semibold text-white bg-[#0D2B4E] hover:bg-[#0A192F] rounded-lg shadow-sm transition-all">
                    <span>Inspect Dila Specifications</span>
                    <svg class="w-4 h-4 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                  </a>
                  <a href="https://dila-pilot.asabiyyah.com" target="_blank" rel="noopener noreferrer" class="inline-flex items-center px-5 py-2.5 text-sm font-semibold text-slate-700 bg-white hover:bg-slate-50 border border-slate-300 rounded-lg transition-all">
                    <span>Request Pilot Access</span>
                    <svg class="w-4 h-4 ml-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                  </a>
                </div>
              </div>

              <!-- Product Graphic / Visual Lockup -->
              <div class="lg:col-span-4 bg-white rounded-xl p-6 border border-slate-200/90 shadow-sm flex flex-col items-center justify-center text-center">
                <img src="/assets/products/dila/dila_product_lockup_asabiyyah.svg" alt="Dila Product Lockup" class="w-full max-w-[220px] h-auto mb-4">
                <div class="text-xs font-bold text-[#0A192F]">Asabiyyah Adashe Platform</div>
                <div class="text-[11px] text-slate-500 mt-1">Closed-Cohort Validation Stage · Kano &amp; Jigawa</div>
              </div>
            </div>
          </div>

          <!-- Spotlights Grid: AMANA SHIELD & ClassGPT-N -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <!-- AMANA SHIELD -->
            <div class="bg-white rounded-2xl border border-slate-200/90 p-8 shadow-sm hover:shadow-md transition-all flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between mb-4">
                  <div class="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-emerald-100 text-emerald-900 text-xs font-bold border border-emerald-300">
                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-600"></span>
                    <span>Civic AI · Functional Backend API</span>
                  </div>
                  <span class="text-xs text-slate-500 font-mono">AI4Elections 2026</span>
                </div>
                <h3 class="text-xl font-extrabold text-[#0A192F] font-display mb-2">AMANA SHIELD</h3>
                <p class="text-xs font-semibold text-emerald-800 uppercase tracking-wider mb-3">Scam &amp; Phishing Detection Engine</p>
                <p class="text-sm text-slate-600 leading-relaxed mb-6">
                  Intelligent threat detection engine protecting citizens from fraudulent government schemes and phishing links. Combines WhatsApp Cloud API intake, procedural RAG against official registries, and DNS/RDAP risk scoring with bilingual English and Hausa advisories.
                </p>
              </div>
              <div>
                <div class="p-3 bg-slate-50 rounded-lg border border-slate-200 text-xs text-slate-600 mb-6 font-mono">
                  Grounded Uncertainty Abstention: Unverified claims are strictly returned as UNVERIFIED rather than guessing.
                </div>
                <a href="/products#amana-shield" class="inline-flex items-center text-sm font-semibold text-[#0D2B4E] hover:text-blue-700">
                  <span>Explore AMANA SHIELD Architecture</span>
                  <svg class="w-4 h-4 ml-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                </a>
              </div>
            </div>

            <!-- ClassGPT-N -->
            <div class="bg-white rounded-2xl border border-slate-200/90 p-8 shadow-sm hover:shadow-md transition-all flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between mb-4">
                  <div class="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-sky-100 text-sky-900 text-xs font-bold border border-sky-300">
                    <span class="w-1.5 h-1.5 rounded-full bg-sky-600"></span>
                    <span>Applied AI · Research Prototype</span>
                  </div>
                  <span class="text-xs text-slate-500 font-mono">Lab Prototype</span>
                </div>
                <h3 class="text-xl font-extrabold text-[#0A192F] font-display mb-2">ClassGPT-N Framework</h3>
                <p class="text-xs font-semibold text-sky-800 uppercase tracking-wider mb-3">Offline Multilingual AI Tutoring</p>
                <p class="text-sm text-slate-600 leading-relaxed mb-6">
                  Democratizing intelligent tutoring for resource-constrained classrooms by running quantized Qwen 2.5B models locally on standard consumer hardware. Integrates N-ATLAS speech recognition for voice-first Hausa queries grounded in Nigerian curricula.
                </p>
              </div>
              <div>
                <div class="p-3 bg-slate-50 rounded-lg border border-slate-200 text-xs text-slate-600 mb-6 font-mono">
                  Zero Cloud GPU Requirement: Local 4-bit inference eliminates continuous broadband expenditure.
                </div>
                <a href="/products#classgpt-n" class="inline-flex items-center text-sm font-semibold text-[#0D2B4E] hover:text-blue-700">
                  <span>Read Research Framework</span>
                  <svg class="w-4 h-4 ml-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ENGINEERING PRINCIPLES SECTION -->
    <section class="py-20 bg-[#0A192F] text-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="max-w-3xl mb-14">
          <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">Architectural Standard</span>
          <h2 class="text-3xl sm:text-4xl font-extrabold text-white font-display tracking-tight">
            How We Engineer Reliable Systems
          </h2>
          <p class="text-base text-slate-300 mt-4 leading-relaxed">
            In African environments, infrastructure assumptions made by Western frameworks frequently collapse. We engineer for harsh operating environments from the ground up.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="bg-slate-900/90 rounded-2xl p-7 border border-slate-800">
            <div class="text-xs font-mono font-bold text-[#C8960C] mb-3">01 / PERSISTENCE</div>
            <h3 class="text-xl font-bold text-white mb-2 font-display">Offline-First Edge Sync</h3>
            <p class="text-sm text-slate-400 leading-relaxed">
              Every client operates a local SQLite database that records transactions immediately. Monotonic sync counters replicate state to PostgreSQL when connectivity is restored without data collision.
            </p>
          </div>

          <div class="bg-slate-900/90 rounded-2xl p-7 border border-slate-800">
            <div class="text-xs font-mono font-bold text-[#C8960C] mb-3">02 / INTEGRITY</div>
            <h3 class="text-xl font-bold text-white mb-2 font-display">Zero-Hallucination AI</h3>
            <p class="text-sm text-slate-400 leading-relaxed">
              Our intelligence pipelines bind language models to deterministic tsvector retrieval indices and enforce cryptographically guarded prompt nonces. If evidence is missing, the system abstains.
            </p>
          </div>

          <div class="bg-slate-900/90 rounded-2xl p-7 border border-slate-800">
            <div class="text-xs font-mono font-bold text-[#C8960C] mb-3">03 / ACCOUNTABILITY</div>
            <h3 class="text-xl font-bold text-white mb-2 font-display">Double-Entry Ledger Rules</h3>
            <p class="text-sm text-slate-400 leading-relaxed">
              Financial and inventory states are strictly modeled as balanced credit and debit ledger entries. Modifying historical rows is cryptographically forbidden; corrections require compensatory reversals.
            </p>
          </div>
        </div>

        <div class="mt-12 text-center">
          <a href="/engineering" class="inline-flex items-center text-sm font-semibold text-white hover:text-[#C8A951] transition-colors">
            <span>Read complete System Architecture Specifications</span>
            <svg class="w-4 h-4 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>
          </a>
        </div>
      </div>
    </section>

    <!-- LEADERSHIP & GOVERNANCE STRIP -->
    <section class="py-20 bg-white border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col md:flex-row md:items-end justify-between mb-12">
          <div>
            <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">Corporate Governance</span>
            <h2 class="text-3xl sm:text-4xl font-extrabold text-[#0A192F] font-display tracking-tight">
              Founding Leadership Team
            </h2>
            <p class="text-sm text-slate-600 max-w-xl mt-2">
              Equal co-founders holding 33.33% statutory equity each, combining verified computer science degrees with deep field operations expertise.
            </p>
          </div>
          <div class="mt-4 md:mt-0">
            <a href="/about#leadership" class="inline-flex items-center text-sm font-semibold text-[#0D2B4E] hover:text-blue-700">
              <span>View full leadership profiles</span>
              <svg class="w-4 h-4 ml-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </a>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <!-- Muhammad Auwal Aliyu -->
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="flex items-center gap-3 mb-4">
              <div class="w-12 h-12 rounded-xl bg-[#0A192F] text-white flex items-center justify-center font-display font-extrabold text-base border border-amber-400/40">
                MAA
              </div>
              <div>
                <h3 class="font-extrabold text-base text-[#0A192F]">Muhammad Auwal Aliyu</h3>
                <div class="text-xs font-semibold text-[#C8960C]">Co-Founder &amp; CEO</div>
              </div>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed mb-4">
              First-Class Computer Science graduate (FUTB, CGPA 4.79/5.00) and certified DataCamp Data Scientist. Directs corporate vision and core AI system architectures.
            </p>
            <div class="text-[11px] font-mono text-slate-500 pt-3 border-t border-slate-200">
              PSC · 33.33% Equity (1,666,667 Shares)
            </div>
          </div>

          <!-- Sulaiman Sabo -->
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="flex items-center gap-3 mb-4">
              <div class="w-12 h-12 rounded-xl bg-[#0A192F] text-white flex items-center justify-center font-display font-extrabold text-base border border-amber-400/40">
                SS
              </div>
              <div>
                <h3 class="font-extrabold text-base text-[#0A192F]">Sulaiman Sabo</h3>
                <div class="text-xs font-semibold text-[#C8960C]">Co-Founder &amp; CTO</div>
              </div>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed mb-4">
              Full-Stack Software Architect directing mobile client engineering, backend service scalability, cybersecurity protocols, and edge synchronization engines.
            </p>
            <div class="text-[11px] font-mono text-slate-500 pt-3 border-t border-slate-200">
              PSC · 33.33% Equity (1,666,666 Shares)
            </div>
          </div>

          <!-- Mahmud Rabiu Zakariyya -->
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80">
            <div class="flex items-center gap-3 mb-4">
              <div class="w-12 h-12 rounded-xl bg-[#0A192F] text-white flex items-center justify-center font-display font-extrabold text-base border border-amber-400/40">
                MRZ
              </div>
              <div>
                <h3 class="font-extrabold text-base text-[#0A192F]">Mahmud Rabiu Zakariyya</h3>
                <div class="text-xs font-semibold text-[#C8960C]">Co-Founder &amp; COO</div>
              </div>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed mb-4">
              Operations Director leading corporate compliance, regulatory liaison, and community cooperative network deployment across northern regional hubs.
            </p>
            <div class="text-[11px] font-mono text-slate-500 pt-3 border-t border-slate-200">
              PSC · 33.33% Equity (1,666,667 Shares)
            </div>
          </div>
        </div>
      </div>
    </section>

    {faq_html}

    <!-- FINAL CONVERSION BANNER -->
    <section class="py-20 bg-gradient-to-br from-[#0A192F] via-[#0D2B4E] to-[#1B2A4A] text-white">
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-3">Institutional Engagement</span>
        <h2 class="text-3xl sm:text-5xl font-extrabold text-white font-display tracking-tight mb-6">
          Ready to Build Resilient Systems?
        </h2>
        <p class="text-base sm:text-lg text-slate-300 max-w-2xl mx-auto mb-10 leading-relaxed">
          Whether you require bespoke enterprise software, applied AI integration with verifiable guardrails, or participation in the Dila platform pilot, our engineering team is ready.
        </p>
        <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
          <a href="/contact" class="w-full sm:w-auto inline-flex items-center justify-center px-8 py-4 text-base font-semibold text-[#0A192F] bg-white hover:bg-slate-100 rounded-xl shadow-lg transition-all focus:outline-none focus:ring-2 focus:ring-white">
            Initiate a Project Conversation
          </a>
          <a href="mailto:info@asabiyyah.com" class="w-full sm:w-auto inline-flex items-center justify-center px-8 py-4 text-base font-semibold text-white bg-slate-800/80 hover:bg-slate-800 border border-slate-700 rounded-xl transition-all font-mono text-sm">
            info@asabiyyah.com
          </a>
        </div>
      </div>
    </section>
  </main>

  {footer_html}
</body>
</html>"""
