"""
404 Not Found Page Generator
Renders a branded error page excluded from search indexing (noindex, follow).
"""
from src.components.seo import render_head
from src.components.header import render_header
from src.components.footer import render_footer


def render_404_page(company_data):
    head_html = render_head(
        title="Page Not Found (404) | Asabiyyah Technologies Ltd",
        description="The requested page could not be located. Navigate back to Asabiyyah Technologies Ltd home, services, products, architecture, or contact pages.",
        canonical_path="/404.html",
        page_type="WebPage",
        noindex=True
    )

    header_html = render_header(active_route="", company_data=company_data)
    footer_html = render_footer(company_data=company_data)

    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
{head_html}
<body class="bg-white text-slate-900 antialiased selection:bg-amber-100 selection:text-amber-900">
  {header_html}

  <main id="main-content">
    <section class="py-24 sm:py-32 bg-gradient-to-b from-[#F7F8FA] to-white border-b border-slate-100">
      <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <div class="inline-flex items-center gap-2 px-3.5 py-1 rounded-full bg-slate-100 text-[#0D1B3E] text-xs font-mono font-bold mb-6 border border-slate-200">
          HTTP 404
        </div>
        <h1 class="text-4xl sm:text-5xl font-extrabold text-[#0D1B3E] font-display tracking-tight mb-4">
          Page Not Found
        </h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed mb-10">
          The requested URL does not exist or may have moved. Use one of our verified corporate routes below to continue exploring Asabiyyah Technologies Ltd.
        </p>

        <div class="flex flex-wrap items-center justify-center gap-3 mb-10">
          <a href="/" class="px-6 py-3 text-sm font-semibold text-white bg-[#1B2A4A] hover:bg-[#0D1B3E] rounded-xl shadow-sm transition-all">Return Home</a>
          <a href="/services" class="px-5 py-3 text-sm font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 rounded-xl transition-all">Commercial Services</a>
          <a href="/products" class="px-5 py-3 text-sm font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 rounded-xl transition-all">Products &amp; Dila</a>
          <a href="/engineering" class="px-5 py-3 text-sm font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 rounded-xl transition-all">Architecture</a>
          <a href="/contact" class="px-5 py-3 text-sm font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 rounded-xl transition-all">Contact Desk</a>
        </div>

        <p class="text-xs text-slate-500">
          Looking for the Dila Cooperative Pilot? Apply directly at <a href="https://dila-pilot.asabiyyah.com" target="_blank" rel="noopener noreferrer" class="font-semibold text-[#0D1B3E] underline">dila-pilot.asabiyyah.com</a>.
        </p>
      </div>
    </section>
  </main>

  {footer_html}
</body>
</html>"""
