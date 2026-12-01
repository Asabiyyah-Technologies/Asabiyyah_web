"""
Accessible Direct-Answer FAQ Section Component (AEO + SEO)
Renders semantic <details> FAQs with speakable answer text and matching Schema.org FAQPage JSON-LD.
"""
import html as html_lib


def build_faq_schema(faq_items):
    """Build Schema.org FAQPage node matching visible HTML Q&As 1:1."""
    if not faq_items:
        return None
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["question"],
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": item["answer"]
                }
            }
            for item in faq_items
        ]
    }


def render_faq_section(
    faq_items,
    eyebrow="Direct Answers & Institutional FAQ",
    title="Frequently Asked Questions",
    subtitle="Clear, factual answers engineered for decision-makers, partners, and search answer engines.",
    section_bg="bg-slate-50/70"
):
    if not faq_items:
        return ""

    items_html = []
    for idx, item in enumerate(faq_items):
        q = html_lib.escape(item["question"])
        a = html_lib.escape(item["answer"])
        is_open = " open" if idx < 2 else ""

        action_link_html = ""
        if item.get("action_url") and item.get("action_label"):
            url = html_lib.escape(item["action_url"])
            label = html_lib.escape(item["action_label"])
            is_ext = url.startswith("http")
            ext_attrs = ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
            action_link_html = f"""
            <div class="mt-3">
              <a href="{url}"{ext_attrs} class="inline-flex items-center gap-1.5 text-xs font-semibold text-[#0D2B4E] hover:text-blue-700 underline underline-offset-2">
                <span>{label}</span>
                <svg class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
              </a>
            </div>"""

        items_html.append(f"""
        <details class="group bg-white rounded-2xl border border-slate-200/90 shadow-sm hover:border-slate-300 transition-colors"{is_open}>
          <summary class="flex items-center justify-between gap-4 cursor-pointer list-none px-6 py-5 text-left font-bold text-sm sm:text-base text-[#0A192F] font-display select-none focus:outline-none focus:ring-2 focus:ring-blue-600 rounded-2xl">
            <span>{q}</span>
            <span class="w-7 h-7 rounded-lg bg-slate-100 text-[#0D2B4E] flex items-center justify-center shrink-0 transition-transform duration-200 group-open:rotate-180">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </span>
          </summary>
          <div class="px-6 pb-6 pt-1 border-t border-slate-100">
            <p class="text-sm text-slate-600 leading-relaxed" data-speakable="true">{a}</p>
            {action_link_html}
          </div>
        </details>""")

    return f"""
    <!-- DIRECT ANSWERS / AEO FAQ SECTION -->
    <section id="faq" aria-labelledby="faq-heading" class="scroll-mt-24 py-20 {section_bg} border-b border-slate-100">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="mb-10">
          <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">{html_lib.escape(eyebrow)}</span>
          <h2 id="faq-heading" class="text-2xl sm:text-3xl font-extrabold text-[#0A192F] font-display tracking-tight">
            {html_lib.escape(title)}
          </h2>
          <p class="text-sm sm:text-base text-slate-600 mt-2">
            {html_lib.escape(subtitle)}
          </p>
        </div>

        <div class="space-y-4">
          {"".join(items_html)}
        </div>
      </div>
    </section>
    """
