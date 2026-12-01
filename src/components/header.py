"""
Header Component
Renders the fixed top navigation bar and accessible mobile drawer.
"""

def render_header(active_route="/", company_data=None):
    routes = [
        {"name": "About", "href": "/about"},
        {"name": "Services", "href": "/services"},
        {"name": "Products", "href": "/products"},
        {"name": "Engineering", "href": "/engineering"},
        {"name": "Contact", "href": "/contact"},
    ]

    desktop_links = []
    mobile_links = []

    for r in routes:
        is_active = (active_route == r["href"])
        active_class = "text-[#0D2B4E] font-bold border-b-2 border-[#C8960C] pb-1" if is_active else "text-slate-700 hover:text-[#0D2B4E] font-medium"
        desktop_links.append(f'<a href="{r["href"]}" class="text-sm transition-colors duration-150 {active_class}">{r["name"]}</a>')
        
        mobile_active = "text-[#0D2B4E] font-bold bg-amber-50/60 border-l-4 border-[#C8960C] pl-3" if is_active else "text-slate-800 hover:text-[#0D2B4E] pl-4"
        mobile_links.append(f'<a href="{r["href"]}" class="py-3 text-lg transition-colors {mobile_active}">{r["name"]}</a>')

    desktop_nav_html = "\n".join(desktop_links)
    mobile_nav_html = "\n".join(mobile_links)

    return f"""
    <!-- Global Sticky Header -->
    <header class="sticky top-0 z-50 w-full bg-white/95 backdrop-blur-md border-b border-slate-200 transition-all duration-200">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
        <!-- Brandmark (Refined Original Identity) -->
        <a href="/" class="flex items-center gap-3 group focus:outline-none focus:ring-2 focus:ring-blue-600 rounded-lg p-1" aria-label="Asabiyyah Technologies Ltd Home">
          <img src="/assets/brand/asabiyyah-mark.png" alt="Asabiyyah Technologies Ltd Emblem" width="44" height="44" class="w-10 h-10 sm:w-11 sm:h-11 object-contain transition-transform duration-200 group-hover:scale-105 shrink-0">
          <div class="flex flex-col justify-center">
            <img src="/assets/brand/asabiyyah-wordmark.png" alt="ASABIYYAH" width="152" height="19" class="h-[17px] sm:h-[19px] w-auto object-contain object-left">
            <span class="text-[9.5px] sm:text-[10px] tracking-[0.22em] font-bold uppercase leading-none mt-1">
              <span class="text-[#C8960C]">TECHNOLOGIES</span> <span class="text-[#0A192F]">LTD</span>
            </span>
            <span class="sr-only">Asabiyyah Technologies Ltd</span>
          </div>
        </a>

        <!-- Desktop Navigation Links -->
        <nav class="hidden md:flex items-center gap-8" aria-label="Main Navigation">
          {desktop_nav_html}
        </nav>

        <!-- Primary Conversion CTA -->
        <div class="hidden md:flex items-center gap-4">
          <a href="/contact" class="inline-flex items-center justify-center px-5 py-2.5 text-sm font-semibold text-white bg-[#0D2B4E] hover:bg-[#0A192F] rounded-lg shadow-sm hover:shadow transition-all border border-[#1B2A4A] focus:outline-none focus:ring-2 focus:ring-blue-600 focus:ring-offset-2">
            Start a Conversation
          </a>
        </div>

        <!-- Mobile Drawer Trigger -->
        <div class="md:hidden flex items-center">
          <button type="button" onclick="toggleMobileMenu()" class="p-2.5 rounded-lg text-slate-700 hover:bg-slate-100 focus:outline-none focus:ring-2 focus:ring-blue-600" aria-label="Toggle navigation menu" id="mobile-menu-btn" aria-expanded="false">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
          </button>
        </div>
      </div>

      <!-- Mobile Navigation Drawer -->
      <div id="mobile-menu" class="hidden fixed inset-0 z-50 md:hidden bg-slate-900/60 backdrop-blur-sm transition-opacity" onclick="toggleMobileMenu()">
        <div class="fixed inset-y-0 right-0 w-full max-w-xs bg-white shadow-2xl flex flex-col justify-between p-6 overflow-y-auto" onclick="event.stopPropagation()">
          <div>
            <div class="flex items-center justify-between pb-6 border-b border-slate-200">
              <div class="flex items-center gap-2.5">
                <img src="/assets/brand/asabiyyah-mark.png" alt="Asabiyyah Emblem" width="32" height="32" class="w-8 h-8 object-contain shrink-0">
                <div class="flex flex-col">
                  <img src="/assets/brand/asabiyyah-wordmark.png" alt="ASABIYYAH" width="112" height="14" class="h-3.5 w-auto object-contain object-left">
                  <span class="text-[8.5px] font-bold uppercase tracking-[0.2em] mt-0.5 leading-none">
                    <span class="text-[#C8960C]">TECHNOLOGIES</span> <span class="text-[#0A192F]">LTD</span>
                  </span>
                </div>
              </div>
              <button type="button" onclick="toggleMobileMenu()" class="p-2 text-slate-500 hover:text-slate-800 rounded-lg hover:bg-slate-100 focus:outline-none focus:ring-2 focus:ring-blue-600" aria-label="Close menu">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
              </button>
            </div>
            <nav class="flex flex-col pt-6 space-y-1">
              {mobile_nav_html}
            </nav>
          </div>
          <div class="pt-6 border-t border-slate-200">
            <a href="/contact" class="w-full inline-flex items-center justify-center px-6 py-3.5 text-base font-semibold text-white bg-[#0D2B4E] hover:bg-[#0A192F] rounded-xl shadow-sm text-center">
              Start a Conversation
            </a>
            <div class="mt-4 text-center text-xs text-slate-500">
              RC 9918400 · Jigawa, Nigeria
            </div>
          </div>
        </div>
      </div>
    </header>
    <script>
      function toggleMobileMenu() {{
        const menu = document.getElementById('mobile-menu');
        const btn = document.getElementById('mobile-menu-btn');
        const isHidden = menu.classList.contains('hidden');
        if (isHidden) {{
          menu.classList.remove('hidden');
          btn.setAttribute('aria-expanded', 'true');
          document.body.style.overflow = 'hidden';
        }} else {{
          menu.classList.add('hidden');
          btn.setAttribute('aria-expanded', 'false');
          document.body.style.overflow = '';
        }}
      }}
      document.addEventListener('keydown', function(e) {{
        if (e.key === 'Escape') {{
          const menu = document.getElementById('mobile-menu');
          if (!menu.classList.contains('hidden')) {{
            toggleMobileMenu();
          }}
        }}
      }});
    </script>
    """
