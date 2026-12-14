"""SVG illustration generator for Jornal Coprel articles."""

def svg_art(theme, label=""):
    """Generate a themed SVG illustration for articles."""
    svgs = {
        # Corporate / branding event
        "corporate-event": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="ge1" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1B1464"/><stop offset="100%" stop-color="#2d2399"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#ge1)"/>
<rect x="80" y="60" width="640" height="330" rx="12" fill="#fff" opacity=".08"/>
<circle cx="400" cy="160" r="60" fill="#C5E505" opacity=".2"/><circle cx="400" cy="160" r="40" fill="#C5E505" opacity=".3"/>
<text x="400" y="170" fill="#C5E505" font-size="36" font-family="sans-serif" text-anchor="middle" font-weight="bold">C</text>
<rect x="200" y="250" width="400" height="4" rx="2" fill="#C5E505" opacity=".5"/>
<rect x="250" y="270" width="300" height="3" rx="1.5" fill="#fff" opacity=".15"/>
<rect x="280" y="285" width="240" height="3" rx="1.5" fill="#fff" opacity=".1"/>
<circle cx="180" cy="350" r="8" fill="#C5E505" opacity=".3"/><circle cx="400" cy="350" r="8" fill="#C5E505" opacity=".3"/><circle cx="620" cy="350" r="8" fill="#C5E505" opacity=".3"/>
<rect x="160" y="346" width="480" height="1" fill="#C5E505" opacity=".15"/>
</svg>''',

        # Energy / power lines
        "energy-lines": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="ge2" x1="0" y1="1" x2="1" y2="0"><stop offset="0%" stop-color="#0d0b3e"/><stop offset="60%" stop-color="#1B1464"/><stop offset="100%" stop-color="#2d2399"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#ge2)"/>
<rect x="0" y="350" width="800" height="100" fill="#0a0832"/>
<path d="M0 360 Q200 340 400 355 Q600 370 800 350 L800 450 L0 450Z" fill="#0d0b3e"/>
<g stroke="#C5E505" stroke-width="2" fill="none" opacity=".6">
<line x1="200" y1="80" x2="200" y2="350"/><line x1="600" y1="80" x2="600" y2="350"/>
<line x1="180" y1="80" x2="220" y2="80"/><line x1="580" y1="80" x2="620" y2="80"/>
<line x1="170" y1="120" x2="230" y2="120"/><line x1="570" y1="120" x2="630" y2="120"/>
<path d="M200 100 Q400 70 600 100" stroke-width="3"/><path d="M200 140 Q400 110 600 140" stroke-width="2"/>
<path d="M200 180 Q400 150 600 180" stroke-width="1.5"/>
</g>
<circle cx="400" cy="85" r="20" fill="#C5E505" opacity=".15"/>
<g fill="#C5E505" opacity=".4"><circle cx="150" cy="400" r="2"/><circle cx="300" cy="390" r="2"/><circle cx="500" cy="395" r="2"/><circle cx="650" cy="405" r="2"/><circle cx="750" cy="398" r="2"/></g>
</svg>''',

        # Investment / finance
        "finance": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g opacity=".15" fill="#C5E505"><rect x="100" y="280" width="60" height="120" rx="4"/><rect x="200" y="220" width="60" height="180" rx="4"/><rect x="300" y="160" width="60" height="240" rx="4"/><rect x="400" y="120" width="60" height="280" rx="4"/><rect x="500" y="90" width="60" height="310" rx="4"/><rect x="600" y="60" width="60" height="340" rx="4"/></g>
<polyline points="130,270 230,210 330,150 430,110 530,80 630,50" stroke="#C5E505" stroke-width="3" fill="none" opacity=".7"/>
<g fill="#C5E505" opacity=".8"><circle cx="130" cy="270" r="5"/><circle cx="230" cy="210" r="5"/><circle cx="330" cy="150" r="5"/><circle cx="430" cy="110" r="5"/><circle cx="530" cy="80" r="5"/><circle cx="630" cy="50" r="5"/></g>
<text x="400" y="420" fill="#fff" font-size="14" font-family="sans-serif" text-anchor="middle" opacity=".3">R$ 193,5 milhões em investimentos</text>
</svg>''',

        # Solar panels / renewable
        "solar": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="gs1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a237e"/><stop offset="100%" stop-color="#0d0b3e"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#gs1)"/>
<circle cx="650" cy="80" r="50" fill="#C5E505" opacity=".2"/><circle cx="650" cy="80" r="30" fill="#C5E505" opacity=".3"/>
<g transform="translate(150,150)" fill="#1B1464" stroke="#C5E505" stroke-width="1.5" opacity=".7">
<rect x="0" y="0" width="120" height="80" rx="3"/><rect x="130" y="0" width="120" height="80" rx="3"/><rect x="260" y="0" width="120" height="80" rx="3"/>
<rect x="0" y="90" width="120" height="80" rx="3"/><rect x="130" y="90" width="120" height="80" rx="3"/><rect x="260" y="90" width="120" height="80" rx="3"/>
<line x1="60" y1="0" x2="60" y2="80"/><line x1="190" y1="0" x2="190" y2="80"/><line x1="320" y1="0" x2="320" y2="80"/>
<line x1="60" y1="90" x2="60" y2="170"/><line x1="190" y1="90" x2="190" y2="170"/><line x1="320" y1="90" x2="320" y2="170"/>
</g>
<g stroke="#C5E505" stroke-width="1" opacity=".3"><line x1="650" y1="80" x2="600" y2="150"/><line x1="650" y1="80" x2="550" y2="200"/><line x1="650" y1="80" x2="500" y2="250"/></g>
<rect x="0" y="380" width="800" height="70" fill="#0a0832" opacity=".5"/>
</svg>''',

        # Hydroelectric / dam
        "hydro": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<path d="M0 200 Q200 180 400 200 Q600 220 800 190 L800 450 L0 450Z" fill="#1B1464" opacity=".5"/>
<path d="M0 250 Q200 230 400 250 Q600 270 800 240 L800 450 L0 450Z" fill="#1B1464" opacity=".8"/>
<rect x="250" y="120" width="300" height="200" fill="#1B1464" stroke="#C5E505" stroke-width="2" opacity=".6"/>
<rect x="260" y="130" width="80" height="50" rx="4" fill="#0d0b3e" stroke="#C5E505" stroke-width="1" opacity=".5"/>
<rect x="360" y="130" width="80" height="50" rx="4" fill="#0d0b3e" stroke="#C5E505" stroke-width="1" opacity=".5"/>
<rect x="460" y="130" width="80" height="50" rx="4" fill="#0d0b3e" stroke="#C5E505" stroke-width="1" opacity=".5"/>
<path d="M300 320 Q350 360 400 320 Q450 280 500 320" stroke="#C5E505" stroke-width="2" fill="none" opacity=".4"/>
<path d="M280 340 Q350 380 420 340 Q490 300 560 340" stroke="#C5E505" stroke-width="1.5" fill="none" opacity=".3"/>
<g fill="#C5E505" opacity=".2"><circle cx="150" cy="300" r="30"/><circle cx="650" cy="280" r="25"/></g>
</svg>''',

        # Wind / green energy
        "wind-energy": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="gw1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a237e"/><stop offset="70%" stop-color="#1B1464"/><stop offset="100%" stop-color="#0d0b3e"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#gw1)"/>
<rect x="0" y="380" width="800" height="70" fill="#0a0832" opacity=".6"/>
<g stroke="#C5E505" stroke-width="2" fill="none" opacity=".6">
<line x1="250" y1="100" x2="250" y2="380"/><line x1="550" y1="120" x2="550" y2="380"/>
<path d="M250 100 L200 40 Q250 60 280 50" stroke-width="2.5"/><path d="M250 100 L310 50 Q260 70 290 80" stroke-width="2.5"/><path d="M250 100 L230 170 Q245 130 220 120" stroke-width="2.5"/>
<path d="M550 120 L500 60 Q550 80 580 70" stroke-width="2"/><path d="M550 120 L610 70 Q560 90 590 100" stroke-width="2"/><path d="M550 120 L530 190 Q545 150 520 140" stroke-width="2"/>
</g>
<circle cx="250" cy="100" r="6" fill="#C5E505" opacity=".5"/><circle cx="550" cy="120" r="5" fill="#C5E505" opacity=".5"/>
<path d="M0 390 Q100 370 200 385 Q300 400 400 388 Q500 376 600 390 Q700 404 800 392" stroke="#C5E505" stroke-width="1" fill="none" opacity=".2"/>
</svg>''',

        # Fiber optic / network
        "fiber-optic": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<g stroke-width="2" fill="none" opacity=".5">
<path d="M0 225 Q200 100 400 225 Q600 350 800 225" stroke="#00b4d8"/><path d="M0 200 Q200 150 400 200 Q600 250 800 200" stroke="#C5E505"/><path d="M0 250 Q200 300 400 250 Q600 200 800 250" stroke="#00b4d8" opacity=".3"/>
</g>
<g fill="#C5E505" opacity=".6"><circle cx="100" cy="215" r="4"/><circle cx="250" cy="175" r="4"/><circle cx="400" cy="225" r="6"/><circle cx="550" cy="275" r="4"/><circle cx="700" cy="235" r="4"/></g>
<g fill="#00b4d8" opacity=".3"><circle cx="175" cy="190" r="3"/><circle cx="325" cy="200" r="3"/><circle cx="475" cy="245" r="3"/><circle cx="625" cy="255" r="3"/></g>
<rect x="350" y="175" width="100" height="100" rx="8" fill="#1B1464" stroke="#C5E505" stroke-width="1.5" opacity=".6"/>
<text x="400" y="232" fill="#C5E505" font-size="28" font-family="sans-serif" text-anchor="middle" opacity=".6">⚡</text>
</svg>''',

        # Network partnership
        "network-partner": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g stroke="#00b4d8" stroke-width="1.5" fill="none" opacity=".3">
<circle cx="250" cy="200" r="80"/><circle cx="550" cy="200" r="80"/><circle cx="400" cy="200" r="60" stroke="#C5E505"/>
</g>
<line x1="250" y1="200" x2="550" y2="200" stroke="#C5E505" stroke-width="2" opacity=".4" stroke-dasharray="8 4"/>
<circle cx="250" cy="200" r="12" fill="#00b4d8" opacity=".6"/><circle cx="550" cy="200" r="12" fill="#00b4d8" opacity=".6"/><circle cx="400" cy="200" r="8" fill="#C5E505" opacity=".6"/>
<g fill="#fff" opacity=".1"><rect x="150" y="320" width="200" height="60" rx="6"/><rect x="450" y="320" width="200" height="60" rx="6"/></g>
</svg>''',

        # Digital inclusion / education
        "digital-inclusion": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g opacity=".15" fill="#C5E505"><rect x="50" y="350" width="120" height="80" rx="4"/><rect x="200" y="320" width="120" height="110" rx="4"/><rect x="350" y="290" width="120" height="140" rx="4"/><rect x="500" y="260" width="120" height="170" rx="4"/><rect x="650" y="230" width="120" height="200" rx="4"/></g>
<g fill="none" stroke="#00b4d8" stroke-width="1" opacity=".4"><rect x="300" y="80" width="200" height="130" rx="8"/><line x1="320" y1="120" x2="480" y2="120"/><line x1="320" y1="145" x2="460" y2="145"/><line x1="320" y1="170" x2="440" y2="170"/></g>
<circle cx="400" cy="300" r="30" fill="#C5E505" opacity=".15"/><text x="400" y="308" fill="#C5E505" font-size="20" font-family="sans-serif" text-anchor="middle" opacity=".5">WiFi</text>
</svg>''',

        # TV / streaming
        "tv-streaming": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<rect x="150" y="60" width="500" height="300" rx="12" fill="#1B1464" stroke="#C5E505" stroke-width="2" opacity=".6"/>
<rect x="170" y="80" width="460" height="260" rx="6" fill="#0a0832"/>
<polygon points="350,160 350,260 440,210" fill="#C5E505" opacity=".4"/>
<rect x="300" y="370" width="200" height="8" rx="4" fill="#C5E505" opacity=".2"/>
<g fill="#C5E505" opacity=".3"><circle cx="250" cy="400" r="4"/><circle cx="400" cy="400" r="4"/><circle cx="550" cy="400" r="4"/></g>
</svg>''',

        # Solidarity / community
        "solidarity": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g opacity=".15" fill="#C5E505">
<circle cx="300" cy="200" r="60"/><circle cx="500" cy="200" r="60"/><circle cx="400" cy="150" r="50"/>
</g>
<g fill="none" stroke="#C5E505" stroke-width="2" opacity=".4">
<path d="M350 180 Q400 120 450 180 Q500 240 400 300 Q300 240 350 180"/>
</g>
<g fill="#C5E505" opacity=".2"><circle cx="150" cy="350" r="20"/><circle cx="250" cy="370" r="15"/><circle cx="550" cy="370" r="15"/><circle cx="650" cy="350" r="20"/></g>
<line x1="150" y1="350" x2="250" y2="370" stroke="#C5E505" stroke-width="1" opacity=".2"/>
<line x1="550" y1="370" x2="650" y2="350" stroke="#C5E505" stroke-width="1" opacity=".2"/>
</svg>''',

        # Governance / meeting
        "governance": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<ellipse cx="400" cy="250" rx="250" ry="80" fill="#0d0b3e" stroke="#C5E505" stroke-width="1.5" opacity=".4"/>
<g fill="#C5E505" opacity=".3">
<circle cx="200" cy="230" r="12"/><circle cx="280" cy="195" r="12"/><circle cx="380" cy="185" r="12"/><circle cx="480" cy="195" r="12"/><circle cx="560" cy="230" r="12"/>
<circle cx="230" cy="290" r="12"/><circle cx="350" cy="310" r="12"/><circle cx="470" cy="310" r="12"/><circle cx="570" cy="280" r="12"/>
</g>
<rect x="340" y="100" width="120" height="60" rx="6" fill="#0d0b3e" stroke="#C5E505" stroke-width="1.5" opacity=".5"/>
<text x="400" y="137" fill="#C5E505" font-size="14" font-family="sans-serif" text-anchor="middle" opacity=".5">COPREL</text>
</svg>''',

        # Promotion / black friday
        "promotion": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0a0832"/>
<rect x="150" y="80" width="500" height="290" rx="16" fill="#1B1464" stroke="#C5E505" stroke-width="2" opacity=".6"/>
<text x="400" y="180" fill="#C5E505" font-size="48" font-family="sans-serif" text-anchor="middle" font-weight="bold" opacity=".5">%</text>
<rect x="250" y="220" width="300" height="4" rx="2" fill="#C5E505" opacity=".3"/>
<rect x="280" y="240" width="240" height="3" rx="1.5" fill="#fff" opacity=".1"/>
<g fill="#C5E505" opacity=".2"><circle cx="200" cy="120" r="8"/><circle cx="600" cy="120" r="8"/><circle cx="200" cy="330" r="8"/><circle cx="600" cy="330" r="8"/></g>
</svg>''',

        # Celebration / end of year
        "celebration": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g fill="#C5E505" opacity=".15"><circle cx="200" cy="100" r="40"/><circle cx="600" cy="80" r="30"/><circle cx="400" cy="60" r="25"/></g>
<g stroke="#C5E505" stroke-width="1.5" opacity=".3" fill="none">
<path d="M300 350 Q350 200 400 350"/><path d="M400 350 Q450 200 500 350"/><path d="M200 350 Q250 250 300 350"/><path d="M500 350 Q550 250 600 350"/>
</g>
<g fill="#C5E505" opacity=".5"><circle cx="300" cy="350" r="3"/><circle cx="400" cy="350" r="3"/><circle cx="500" cy="350" r="3"/><circle cx="200" cy="350" r="3"/><circle cx="600" cy="350" r="3"/></g>
<text x="400" y="250" fill="#C5E505" font-size="24" font-family="sans-serif" text-anchor="middle" opacity=".3">★</text>
</svg>''',

        # Handshake / cooperation
        "cooperation": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g stroke="#C5E505" stroke-width="2" fill="none" opacity=".4">
<path d="M250 250 Q325 180 400 250 Q475 320 550 250"/>
<circle cx="250" cy="250" r="40"/><circle cx="550" cy="250" r="40"/>
</g>
<circle cx="250" cy="250" r="15" fill="#C5E505" opacity=".2"/><circle cx="550" cy="250" r="15" fill="#C5E505" opacity=".2"/>
<line x1="250" y1="250" x2="550" y2="250" stroke="#C5E505" stroke-width="1.5" stroke-dasharray="6 4" opacity=".3"/>
<g fill="#C5E505" opacity=".1"><rect x="150" y="100" width="200" height="80" rx="8"/><rect x="450" y="100" width="200" height="80" rx="8"/></g>
</svg>''',

        # Data / dashboard
        "dashboard": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<rect x="80" y="40" width="640" height="370" rx="8" fill="#1B1464" stroke="#C5E505" stroke-width="1" opacity=".4"/>
<g fill="#C5E505" opacity=".15"><rect x="110" y="70" width="180" height="100" rx="4"/><rect x="310" y="70" width="180" height="100" rx="4"/><rect x="510" y="70" width="180" height="100" rx="4"/></g>
<g fill="#C5E505" opacity=".2"><rect x="110" y="190" width="580" height="4" rx="2"/><rect x="110" y="210" width="420" height="4" rx="2"/><rect x="110" y="230" width="500" height="4" rx="2"/></g>
<g fill="#00b4d8" opacity=".2"><rect x="110" y="270" width="60" height="110" rx="3"/><rect x="190" y="300" width="60" height="80" rx="3"/><rect x="270" y="260" width="60" height="120" rx="3"/><rect x="350" y="290" width="60" height="90" rx="3"/><rect x="430" y="250" width="60" height="130" rx="3"/><rect x="510" y="310" width="60" height="70" rx="3"/></g>
</svg>''',

        # ERP / digital transformation
        "erp-transform": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<g fill="none" stroke="#C5E505" stroke-width="1.5" opacity=".3">
<rect x="300" y="150" width="200" height="150" rx="8"/>
<rect x="80" y="80" width="140" height="90" rx="6"/><rect x="580" y="80" width="140" height="90" rx="6"/>
<rect x="80" y="280" width="140" height="90" rx="6"/><rect x="580" y="280" width="140" height="90" rx="6"/>
<line x1="220" y1="125" x2="300" y2="200"/><line x1="580" y1="125" x2="500" y2="200"/>
<line x1="220" y1="325" x2="300" y2="250"/><line x1="580" y1="325" x2="500" y2="250"/>
</g>
<circle cx="400" cy="225" r="20" fill="#C5E505" opacity=".2"/>
<text x="400" y="232" fill="#C5E505" font-size="16" font-family="sans-serif" text-anchor="middle" opacity=".5">SAP</text>
</svg>''',

        # Event / conference
        "conference": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<rect x="200" y="50" width="400" height="250" rx="8" fill="#1B1464" stroke="#C5E505" stroke-width="1.5" opacity=".5"/>
<rect x="350" y="310" width="100" height="30" rx="4" fill="#C5E505" opacity=".15"/>
<g fill="#C5E505" opacity=".2"><circle cx="250" cy="380" r="10"/><circle cx="310" cy="390" r="10"/><circle cx="370" cy="385" r="10"/><circle cx="430" cy="390" r="10"/><circle cx="490" cy="385" r="10"/><circle cx="550" cy="380" r="10"/></g>
<rect x="250" y="100" width="300" height="4" rx="2" fill="#C5E505" opacity=".3"/>
<rect x="280" y="120" width="240" height="3" rx="1.5" fill="#fff" opacity=".1"/>
<rect x="300" y="150" width="200" height="100" rx="4" fill="#0a0832" opacity=".5"/>
</svg>''',

        # Security / lock
        "security": f'''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<rect x="310" y="180" width="180" height="150" rx="10" fill="#0d0b3e" stroke="#C5E505" stroke-width="2" opacity=".5"/>
<path d="M340 180 L340 140 Q340 90 400 90 Q460 90 460 140 L460 180" fill="none" stroke="#C5E505" stroke-width="3" opacity=".4"/>
<circle cx="400" cy="255" r="15" fill="#C5E505" opacity=".3"/><rect x="396" y="265" width="8" height="25" rx="4" fill="#C5E505" opacity=".3"/>
<g stroke="#C5E505" stroke-width="1" opacity=".15" fill="none"><circle cx="400" cy="225" r="100"/><circle cx="400" cy="225" r="150"/><circle cx="400" cy="225" r="200"/></g>
</svg>''',
    }
    return svgs.get(theme, svgs["corporate-event"])

# Map article IDs to SVG themes
ARTICLE_SVG_MAP = {
    "nova-marca": "corporate-event",
    "leilao-energia": "energy-lines",
    "investimentos": "finance",
    "cooperativas-711mw": "solar",
    "pch-jacui": "hydro",
    "transicao-energetica": "wind-energy",
    "cooperativas-infraestrutura": "energy-lines",
    "tapejara-fibra": "fiber-optic",
    "algar-parceria": "network-partner",
    "bndes-fust": "digital-inclusion",
    "nao-me-toque": "fiber-optic",
    "watch-tv": "tv-streaming",
    "conexao-do-bem": "solidarity",
    "governanca-cooperativa": "governance",
    "flash-black": "promotion",
    "virada-prime": "celebration",
    "intercooperacao-cerfox": "cooperation",
    "power-bi": "dashboard",
    "linka-sap": "erp-transform",
    "coprel-evento-infra": "conference",
    "dicas-seguranca": "security",
}
