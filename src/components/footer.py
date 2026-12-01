"""
Footer Component
Renders the comprehensive institutional footer with statutory CAC profile, sitemap,
non-custodial disclaimers, and accessible sequential heading hierarchy.
"""

def render_footer(company_data=None):
    return """
    <!-- Global Institutional Footer -->
    <footer class="bg-[#0A192F] text-slate-300 border-t border-slate-800 pt-16 pb-12 transition-colors">
      <h2 class="sr-only">Site Footer Navigation and Statutory Disclosures</h2>
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-12 pb-14 border-b border-slate-800">
          
          <!-- Column 1: Brand & Philosophy (2 Cols wide on desktop) -->
          <div class="lg:col-span-2">
            <div class="flex items-center gap-3.5 mb-4">
              <div class="w-11 h-11 rounded-full bg-white p-1.5 shadow-sm ring-1 ring-white/20 flex items-center justify-center shrink-0">
                <img src="/assets/brand/asabiyyah-mark.png" alt="Asabiyyah Technologies Ltd Emblem" width="36" height="36" class="w-full h-full object-contain">
              </div>
              <div>
                <span class="font-extrabold text-lg text-white tracking-[0.18em] block font-display leading-tight">ASABIYYAH</span>
                <span class="text-[10px] tracking-[0.22em] font-bold uppercase block mt-0.5">
                  <span class="text-[#C8A951]">TECHNOLOGIES</span> <span class="text-slate-200">LTD</span>
                </span>
              </div>
            </div>
            
            <p class="text-sm text-slate-400 max-w-sm mb-6 leading-relaxed">
              An African technology company engineering high-integrity software, applied artificial intelligence systems, process automation, data analytics, and offline-first digital infrastructure.
            </p>

            <div class="flex items-center gap-2 mb-4">
              <span class="h-px w-8 bg-[#C8A951]"></span>
              <span class="w-1.5 h-1.5 bg-[#C8A951] rotate-45"></span>
              <span class="text-xs font-semibold tracking-wider uppercase text-[#C8A951]">Building Technology That Matters.</span>
            </div>

            <!-- Statutory CAC Registration Callout -->
            <div class="bg-slate-900/80 rounded-xl p-4 border border-slate-800 text-xs text-slate-400 space-y-1">
              <div class="font-bold text-slate-200">FEDERAL REPUBLIC OF NIGERIA</div>
              <div>CAMA 2020 Registration No: <span class="font-mono text-[#C8A951] font-semibold">RC 9918400</span></div>
              <div>Tax Identification Number (TIN): <span class="font-mono text-slate-300">2621713612761</span></div>
              <div>Authorized Share Capital: <span class="text-slate-300">₦5,000,000.00 (Active Status)</span></div>
            </div>
          </div>

          <!-- Column 2: Commercial Services -->
          <div>
            <h3 class="text-xs font-bold uppercase tracking-wider text-white mb-4">Commercial Practices</h3>
            <ul class="space-y-2.5 text-sm">
              <li><a href="/services#custom-software" class="text-slate-400 hover:text-white transition-colors">Custom Software Engineering</a></li>
              <li><a href="/services#applied-ai" class="text-slate-400 hover:text-white transition-colors">Applied AI &amp; Intelligent Systems</a></li>
              <li><a href="/services#process-automation" class="text-slate-400 hover:text-white transition-colors">Process Automation &amp; Ledgers</a></li>
              <li><a href="/services#digital-infrastructure" class="text-slate-400 hover:text-white transition-colors">Data Engineering &amp; Analytics</a></li>
              <li><a href="/engineering" class="text-slate-400 hover:text-white transition-colors">Offline-First Architecture</a></li>
            </ul>
          </div>

          <!-- Column 3: Products & Initiatives -->
          <div>
            <h3 class="text-xs font-bold uppercase tracking-wider text-white mb-4">Products &amp; Projects</h3>
            <ul class="space-y-2.5 text-sm">
              <li><a href="/products#dila" class="text-slate-400 hover:text-white transition-colors flex items-center justify-between">Dila Platform <span class="text-[10px] bg-amber-950/80 text-amber-300 border border-amber-800 px-1.5 py-0.5 rounded">Pilot</span></a></li>
              <li><a href="https://dila-pilot.asabiyyah.com" target="_blank" rel="noopener noreferrer" class="text-amber-300 hover:text-amber-200 transition-colors flex items-center gap-1.5 font-medium"><span>Dila Pilot Portal</span><svg class="w-3 h-3 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg></a></li>
              <li><a href="/products#amana-shield" class="text-slate-400 hover:text-white transition-colors flex items-center justify-between">AMANA SHIELD <span class="text-[10px] bg-emerald-950/80 text-emerald-300 border border-emerald-800 px-1.5 py-0.5 rounded">API</span></a></li>
              <li><a href="/products#classgpt-n" class="text-slate-400 hover:text-white transition-colors flex items-center justify-between">ClassGPT-N <span class="text-[10px] bg-blue-950/80 text-blue-300 border border-blue-800 px-1.5 py-0.5 rounded">R&amp;D</span></a></li>
              <li><a href="/engineering" class="text-slate-400 hover:text-white transition-colors">System Architecture Specs</a></li>
            </ul>
          </div>

          <!-- Column 4: Contact & Operations -->
          <div>
            <h3 class="text-xs font-bold uppercase tracking-wider text-white mb-4">Registered Office</h3>
            <div class="text-sm text-slate-400 space-y-2.5">
              <p class="leading-relaxed">
                2, Kunya-B Mutum Road,<br>
                Babura Town, Jigawa State,<br>
                Nigeria (732104)
              </p>
              <div class="pt-2 border-t border-slate-800">
                <a href="mailto:info@asabiyyah.com" class="block text-slate-300 hover:text-[#C8A951] font-mono text-xs transition-colors">info@asabiyyah.com</a>
                <a href="tel:+2348064753943" class="block text-slate-300 hover:text-[#C8A951] font-mono text-xs transition-colors mt-1">+234 806 475 3943</a>
              </div>
              <div class="pt-2">
                <span class="inline-block px-2.5 py-1 rounded bg-slate-800/80 text-[11px] text-slate-300 font-medium">Mon to Fri: 08:00 to 17:00 WAT</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Institutional Disclaimer Banner -->
        <div class="py-6 border-b border-slate-800/80 text-[11px] text-slate-400 leading-relaxed">
          <span class="font-bold text-slate-300">Regulatory Disclaimer:</span> Asabiyyah Technologies Ltd is a technology and software engineering enterprise. Dila operates strictly as a non-custodial software infrastructure tool providing offline-first, English and Hausa double-entry ledger automation for independent group organizers and registered cooperatives. Dila is NOT a licensed bank, payment service provider (PSP), lender, or deposit-taking institution. All financial transactions route directly through Central Bank of Nigeria (CBN)-licensed commercial banks and regulated payment providers.
        </div>

        <!-- Bottom Copyright & Policy Links -->
        <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
          <div>
            &copy; 2026 Asabiyyah Technologies Ltd. All rights reserved.
          </div>
          <div class="flex items-center gap-6">
            <a href="/legal#privacy" class="hover:text-slate-300 transition-colors">Privacy Policy</a>
            <a href="/legal#terms" class="hover:text-slate-300 transition-colors">Terms of Service</a>
            <a href="/legal#regulatory" class="hover:text-slate-300 transition-colors">Financial Disclaimer</a>
            <a href="/legal" class="hover:text-slate-300 transition-colors">CAC Legal Disclosures</a>
          </div>
        </div>
      </div>
    </footer>
    """
