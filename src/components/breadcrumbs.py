"""
Accessible Breadcrumb Component (SEO + Navigation Clarity)
Generates accessible <nav aria-label="Breadcrumb"> markup and Schema.org BreadcrumbList JSON-LD.
"""
import html as html_lib


def build_breadcrumb_schema(items, canonical_path=""):
    """Build Schema.org BreadcrumbList node matching page trail."""
    base_url = "https://www.asabiyyah.com"
    list_elements = []
    for pos, item in enumerate(items, start=1):
        href = item.get("href", canonical_path)
        full_item_url = f"{base_url}{href}" if href.startswith("/") else href
        list_elements.append({
            "@type": "ListItem",
            "position": pos,
            "name": item["name"],
            "item": full_item_url
        })
    return {
        "@type": "BreadcrumbList",
        "itemListElement": list_elements
    }


def render_breadcrumbs(items):
    """Render visible accessible breadcrumb trail inside hero sections."""
    if not items:
        return ""

    crumbs = []
    last_idx = len(items) - 1
    for i, item in enumerate(items):
        name = html_lib.escape(item["name"])
        href = item.get("href")
        if i == last_idx or not href:
            crumbs.append(f'<li aria-current="page" class="text-slate-700 font-semibold">{name}</li>')
        else:
            crumbs.append(
                f'<li><a href="{html_lib.escape(href)}" class="text-slate-500 hover:text-[#0D2B4E] transition-colors">{name}</a></li>'
            )
            crumbs.append('<li aria-hidden="true" class="text-slate-400">/</li>')

    return f"""
    <nav aria-label="Breadcrumb" class="mb-5">
      <ol class="flex flex-wrap items-center gap-2 text-xs font-medium">
        {"".join(crumbs)}
      </ol>
    </nav>
    """
