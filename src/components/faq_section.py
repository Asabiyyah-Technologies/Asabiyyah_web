"""
Accessible Direct-Answer FAQ Section Component (AEO + SEO)
Renders always-visible semantic <article> FAQ cards matching Schema.org FAQPage JSON-LD 1:1.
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
    subtitle="Clear, evidence-backed answers for enterprise buyers, partners, and answer engines.",
    section_bg="bg-[#F7F8FA]"
):
    if not faq_items:
        return ""

    items_html = []
    for item in faq_items:
        q = html_lib.escape(item["question"])
        a = html_lib.escape(item["answer"])

        action_link_html = ""
        if item.get("action_url") and item.get("action_label"):
            url = html_lib.escape(item["action_url"])
            label = html_lib.escape(item["action_label"])
            is_ext = url.startswith("http")
            ext_attrs = ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
            action_link_html = f"""
            <div class="mt-3">
              <a href="{url}"{ext_attrs} class="inline-flex items-center gap-1.5 text-xs font-semibold text-[#1B2A4A] hover:text-blue-700 underline underline-offset-2">
                <span>{label}</span>
                <svg class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
              </a>
            </div>"""

        items_html.append(f"""
        <article class="bg-white rounded-2xl border border-slate-200/90 shadow-sm p-6 sm:p-7 hover:border-slate-300 transition-colors">
          <h3 class="font-bold text-base sm:text-lg text-[#0D1B3E] font-display mb-2.5">{q}</h3>
          <p class="text-sm text-slate-600 leading-relaxed" data-speakable="true">{a}</p>
          {action_link_html}
        </article>""")

    return f"""
    <!-- DIRECT ANSWERS / AEO FAQ SECTION (Always Visible Initial HTML) -->
    <section id="faq" aria-labelledby="faq-heading" class="scroll-mt-24 py-20 {section_bg} border-b border-slate-100">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="mb-10">
          <span class="text-xs font-bold text-[#C8960C] uppercase tracking-wider block mb-2">{html_lib.escape(eyebrow)}</span>
          <h2 id="faq-heading" class="text-2xl sm:text-3xl font-extrabold text-[#0D1B3E] font-display tracking-tight">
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
