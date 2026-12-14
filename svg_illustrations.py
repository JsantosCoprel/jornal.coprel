"""SVG illustration generator for Jornal Coprel articles - Editorial style."""

def _grad(gid, c1, c2, c3=None, angle="x1='0' y1='0' x2='1' y2='1'"):
    stops = f'<stop offset="0%" stop-color="{c1}"/><stop offset="50%" stop-color="{c2}"/>'
    if c3:
        stops += f'<stop offset="100%" stop-color="{c3}"/>'
    else:
        stops += f'<stop offset="100%" stop-color="{c2}"/>'
    return f'<linearGradient id="{gid}" {angle}>{stops}</linearGradient>'

def svg_art(theme, label=""):
    svgs = {

"corporate-event": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="bg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1B1464"/><stop offset="100%" stop-color="#0f0a3a"/></linearGradient>
<radialGradient id="glow1" cx=".5" cy=".4" r=".5"><stop offset="0%" stop-color="#C5E505" stop-opacity=".15"/><stop offset="100%" stop-color="#C5E505" stop-opacity="0"/></radialGradient>
</defs>
<rect width="800" height="450" fill="url(#bg1)"/>
<rect width="800" height="450" fill="url(#glow1)"/>
<!-- Audience silhouettes -->
<g fill="#0d0942" opacity=".8">
<ellipse cx="100" cy="420" rx="35" ry="50"/><ellipse cx="160" cy="415" rx="30" ry="55"/>
<ellipse cx="230" cy="420" rx="35" ry="50"/><ellipse cx="300" cy="410" rx="32" ry="60"/>
<ellipse cx="370" cy="418" rx="38" ry="52"/><ellipse cx="440" cy="412" rx="30" ry="58"/>
<ellipse cx="510" cy="420" rx="35" ry="50"/><ellipse cx="580" cy="415" rx="32" ry="55"/>
<ellipse cx="650" cy="418" rx="36" ry="52"/><ellipse cx="720" cy="420" rx="34" ry="50"/>
</g>
<!-- Stage/screen -->
<rect x="180" y="40" width="440" height="260" rx="6" fill="#100c38" stroke="#C5E505" stroke-width="1" opacity=".5"/>
<rect x="195" y="55" width="410" height="230" rx="3" fill="#0d0942"/>
<!-- Logo on screen -->
<circle cx="400" cy="140" r="45" fill="none" stroke="#C5E505" stroke-width="2" opacity=".6"/>
<circle cx="400" cy="140" r="35" fill="#C5E505" opacity=".08"/>
<text x="400" y="150" fill="#C5E505" font-size="30" font-family="Georgia,serif" text-anchor="middle" font-weight="bold" opacity=".7">C</text>
<!-- Screen content lines -->
<rect x="300" y="210" width="200" height="3" rx="1.5" fill="#C5E505" opacity=".25"/>
<rect x="320" y="225" width="160" height="2" rx="1" fill="#fff" opacity=".08"/>
<rect x="340" y="238" width="120" height="2" rx="1" fill="#fff" opacity=".06"/>
<!-- Podium light -->
<polygon points="380,300 420,300 500,55 300,55" fill="#C5E505" opacity=".03"/>
<!-- Stage lights -->
<circle cx="250" cy="30" r="8" fill="#C5E505" opacity=".2"/><circle cx="400" cy="25" r="8" fill="#C5E505" opacity=".25"/><circle cx="550" cy="30" r="8" fill="#C5E505" opacity=".2"/>
<line x1="250" y1="38" x2="300" y2="100" stroke="#C5E505" stroke-width=".5" opacity=".1"/>
<line x1="400" y1="33" x2="400" y2="55" stroke="#C5E505" stroke-width=".5" opacity=".15"/>
<line x1="550" y1="38" x2="500" y2="100" stroke="#C5E505" stroke-width=".5" opacity=".1"/>
</svg>''',

"energy-lines": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="sky1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a1060"/><stop offset="40%" stop-color="#1B1464"/><stop offset="100%" stop-color="#0d0b3e"/></linearGradient>
</defs>
<rect width="800" height="450" fill="url(#sky1)"/>
<!-- Horizon glow -->
<ellipse cx="400" cy="420" rx="500" ry="80" fill="#C5E505" opacity=".04"/>
<!-- Ground -->
<path d="M0 380 Q200 365 400 375 Q600 385 800 370 L800 450 L0 450Z" fill="#0a0832"/>
<path d="M0 400 Q200 390 400 395 Q600 400 800 392 L800 450 L0 450Z" fill="#080628"/>
<!-- Power towers -->
<g stroke="#C5E505" fill="none" opacity=".55">
<!-- Tower 1 -->
<line x1="150" y1="100" x2="150" y2="380" stroke-width="3"/>
<line x1="130" y1="100" x2="170" y2="100" stroke-width="3"/><line x1="120" y1="140" x2="180" y2="140" stroke-width="2.5"/>
<line x1="135" y1="180" x2="165" y2="180" stroke-width="2"/>
<line x1="130" y1="100" x2="140" y2="140" stroke-width="1.5"/><line x1="170" y1="100" x2="160" y2="140" stroke-width="1.5"/>
<line x1="140" y1="200" x2="150" y2="380" stroke-width="1.5"/><line x1="160" y1="200" x2="150" y2="380" stroke-width="1.5"/>
<!-- Tower 2 -->
<line x1="400" y1="60" x2="400" y2="375" stroke-width="3.5"/>
<line x1="375" y1="60" x2="425" y2="60" stroke-width="3.5"/><line x1="365" y1="100" x2="435" y2="100" stroke-width="3"/>
<line x1="378" y1="145" x2="422" y2="145" stroke-width="2.5"/>
<line x1="375" y1="60" x2="385" y2="100" stroke-width="2"/><line x1="425" y1="60" x2="415" y2="100" stroke-width="2"/>
<line x1="385" y1="160" x2="400" y2="375" stroke-width="2"/><line x1="415" y1="160" x2="400" y2="375" stroke-width="2"/>
<!-- Tower 3 -->
<line x1="650" y1="120" x2="650" y2="370" stroke-width="2.5"/>
<line x1="633" y1="120" x2="667" y2="120" stroke-width="2.5"/><line x1="625" y1="155" x2="675" y2="155" stroke-width="2"/>
<line x1="638" y1="190" x2="662" y2="190" stroke-width="1.5"/>
<line x1="640" y1="210" x2="650" y2="370" stroke-width="1.5"/><line x1="660" y1="210" x2="650" y2="370" stroke-width="1.5"/>
</g>
<!-- Power lines - catenary curves -->
<g stroke="#C5E505" fill="none" stroke-width="1.5" opacity=".35">
<path d="M150 80 Q275 130 400 75"/><path d="M400 75 Q525 120 650 100"/>
<path d="M150 120 Q275 165 400 115"/><path d="M400 115 Q525 155 650 135"/>
<path d="M150 160 Q275 195 400 155"/><path d="M400 155 Q525 185 650 170"/>
</g>
<!-- Insulators -->
<g fill="#C5E505" opacity=".4"><circle cx="150" cy="80" r="3"/><circle cx="150" cy="120" r="3"/><circle cx="400" cy="75" r="4"/><circle cx="400" cy="115" r="4"/><circle cx="650" cy="100" r="3"/><circle cx="650" cy="135" r="3"/></g>
<!-- Stars -->
<g fill="#fff" opacity=".3"><circle cx="50" cy="40" r="1"/><circle cx="250" cy="20" r="1.2"/><circle cx="500" cy="35" r="1"/><circle cx="700" cy="15" r="1.5"/><circle cx="750" cy="60" r="1"/></g>
</svg>''',

"finance": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="fbg" x1="0" y1="1" x2="0" y2="0"><stop offset="0%" stop-color="#0d0b3e"/><stop offset="100%" stop-color="#1B1464"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#fbg)"/>
<!-- Grid lines -->
<g stroke="#fff" stroke-width=".3" opacity=".06"><line x1="100" y1="0" x2="100" y2="450"/><line x1="220" y1="0" x2="220" y2="450"/><line x1="340" y1="0" x2="340" y2="450"/><line x1="460" y1="0" x2="460" y2="450"/><line x1="580" y1="0" x2="580" y2="450"/><line x1="700" y1="0" x2="700" y2="450"/>
<line x1="0" y1="80" x2="800" y2="80"/><line x1="0" y1="160" x2="800" y2="160"/><line x1="0" y1="240" x2="800" y2="240"/><line x1="0" y1="320" x2="800" y2="320"/></g>
<!-- Bar chart -->
<g opacity=".8">
<rect x="120" y="280" width="50" height="120" rx="3" fill="#C5E505" opacity=".12"/><rect x="120" y="310" width="50" height="90" rx="3" fill="#C5E505" opacity=".2"/>
<rect x="240" y="230" width="50" height="170" rx="3" fill="#C5E505" opacity=".12"/><rect x="240" y="260" width="50" height="140" rx="3" fill="#C5E505" opacity=".25"/>
<rect x="360" y="180" width="50" height="220" rx="3" fill="#C5E505" opacity=".12"/><rect x="360" y="200" width="50" height="200" rx="3" fill="#C5E505" opacity=".3"/>
<rect x="480" y="130" width="50" height="270" rx="3" fill="#C5E505" opacity=".12"/><rect x="480" y="150" width="50" height="250" rx="3" fill="#C5E505" opacity=".35"/>
<rect x="600" y="80" width="50" height="320" rx="3" fill="#C5E505" opacity=".12"/><rect x="600" y="90" width="50" height="310" rx="3" fill="#C5E505" opacity=".4"/>
</g>
<!-- Trend line -->
<polyline points="145,275 265,225 385,175 505,125 625,75" stroke="#C5E505" stroke-width="2.5" fill="none" opacity=".6"/>
<g fill="#C5E505"><circle cx="145" cy="275" r="4" opacity=".7"/><circle cx="265" cy="225" r="4" opacity=".7"/><circle cx="385" cy="175" r="4" opacity=".7"/><circle cx="505" cy="125" r="5" opacity=".7"/><circle cx="625" cy="75" r="5" opacity=".8"/></g>
<!-- Arrow up -->
<path d="M680 90 L700 55 L720 90" stroke="#C5E505" stroke-width="2" fill="none" opacity=".5"/>
<line x1="700" y1="55" x2="700" y2="130" stroke="#C5E505" stroke-width="2" opacity=".3"/>
<!-- Value label -->
<rect x="560" y="42" width="130" height="28" rx="4" fill="#C5E505" opacity=".1"/>
<text x="625" y="62" fill="#C5E505" font-size="13" font-family="monospace" text-anchor="middle" opacity=".5">R$ 193,5 Mi</text>
</svg>''',

"solar": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="sbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a237e"/><stop offset="60%" stop-color="#1B1464"/><stop offset="100%" stop-color="#0d0b3e"/></linearGradient>
<radialGradient id="sun" cx=".8" cy=".15" r=".3"><stop offset="0%" stop-color="#C5E505" stop-opacity=".25"/><stop offset="100%" stop-color="#C5E505" stop-opacity="0"/></radialGradient>
</defs>
<rect width="800" height="450" fill="url(#sbg)"/>
<rect width="800" height="450" fill="url(#sun)"/>
<!-- Sun -->
<circle cx="660" cy="70" r="40" fill="#C5E505" opacity=".15"/><circle cx="660" cy="70" r="25" fill="#C5E505" opacity=".2"/>
<!-- Sun rays -->
<g stroke="#C5E505" stroke-width="1" opacity=".12"><line x1="660" y1="15" x2="660" y2="0"/><line x1="700" y1="30" x2="720" y2="10"/><line x1="715" y1="70" x2="740" y2="70"/><line x1="700" y1="110" x2="720" y2="130"/><line x1="620" y1="30" x2="600" y2="10"/></g>
<!-- Ground -->
<path d="M0 350 Q200 340 400 348 Q600 356 800 345 L800 450 L0 450Z" fill="#0a0832"/>
<!-- Solar panel array - perspective -->
<g fill="#100c40" stroke="#C5E505" stroke-width="1" opacity=".6">
<!-- Row 1 -->
<path d="M100 220 L220 220 L240 270 L80 270Z"/><path d="M230 220 L350 220 L370 270 L210 270Z"/><path d="M360 220 L480 220 L500 270 L340 270Z"/>
<!-- Row 2 -->
<path d="M120 280 L240 280 L260 330 L100 330Z"/><path d="M250 280 L370 280 L390 330 L230 330Z"/><path d="M380 280 L500 280 L520 330 L360 330Z"/>
</g>
<!-- Panel grid lines -->
<g stroke="#C5E505" stroke-width=".5" opacity=".25">
<line x1="150" y1="220" x2="130" y2="270"/><line x1="190" y1="220" x2="170" y2="270"/>
<line x1="280" y1="220" x2="260" y2="270"/><line x1="320" y1="220" x2="300" y2="270"/>
<line x1="410" y1="220" x2="390" y2="270"/><line x1="450" y1="220" x2="430" y2="270"/>
<line x1="100" y1="245" x2="240" y2="245"/><line x1="210" y1="245" x2="370" y2="245"/><line x1="340" y1="245" x2="500" y2="245"/>
</g>
<!-- Sun rays hitting panels -->
<g stroke="#C5E505" stroke-width=".5" opacity=".08"><line x1="660" y1="70" x2="150" y2="220"/><line x1="660" y1="70" x2="300" y2="220"/><line x1="660" y1="70" x2="430" y2="220"/></g>
<!-- Turbine in distance -->
<g stroke="#C5E505" stroke-width="1.5" fill="none" opacity=".2"><line x1="650" y1="200" x2="650" y2="345"/><path d="M650 200 L630 160 Q650 170 660 165"/><path d="M650 200 L670 165 Q655 175 660 180"/><path d="M650 200 L640 240 Q648 215 635 210"/></g>
</svg>''',

"hydro": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="hbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0d0b3e"/><stop offset="100%" stop-color="#070520"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#hbg)"/>
<!-- Mountains -->
<path d="M0 200 L150 100 L300 180 L450 80 L600 160 L750 90 L800 130 L800 300 L0 300Z" fill="#100c40" opacity=".5"/>
<!-- Dam structure -->
<path d="M200 150 L200 320 L600 320 L600 150 Q500 180 400 160 Q300 140 200 150Z" fill="#1B1464" stroke="#C5E505" stroke-width="1.5" opacity=".5"/>
<!-- Dam face details -->
<g stroke="#C5E505" stroke-width=".8" opacity=".2"><line x1="250" y1="170" x2="250" y2="320"/><line x1="330" y1="160" x2="330" y2="320"/><line x1="400" y1="155" x2="400" y2="320"/><line x1="470" y1="160" x2="470" y2="320"/><line x1="550" y1="170" x2="550" y2="320"/>
<line x1="200" y1="220" x2="600" y2="220"/><line x1="200" y1="270" x2="600" y2="270"/></g>
<!-- Water reservoir -->
<path d="M0 200 Q100 190 200 150 L200 300 L0 300Z" fill="#1B1464" opacity=".3"/>
<path d="M0 210 Q50 200 100 205 Q150 210 200 170 L200 180 Q150 215 100 210 Q50 205 0 215Z" fill="#C5E505" opacity=".06"/>
<!-- Water spill -->
<path d="M300 320 Q350 360 400 380 Q450 400 500 420" stroke="#00b4d8" stroke-width="3" fill="none" opacity=".2"/>
<path d="M350 320 Q390 355 430 375 Q470 395 510 415" stroke="#00b4d8" stroke-width="2" fill="none" opacity=".15"/>
<!-- Turbine house -->
<rect x="350" y="290" width="100" height="30" rx="3" fill="#0d0b3e" stroke="#C5E505" stroke-width="1" opacity=".4"/>
<circle cx="380" cy="305" r="8" fill="none" stroke="#C5E505" stroke-width="1" opacity=".3"/><circle cx="420" cy="305" r="8" fill="none" stroke="#C5E505" stroke-width="1" opacity=".3"/>
<!-- River below -->
<path d="M0 400 Q200 380 400 395 Q600 410 800 390 L800 450 L0 450Z" fill="#0a0832"/>
<path d="M300 400 Q400 390 500 400 Q550 405 600 395" stroke="#00b4d8" stroke-width="1" fill="none" opacity=".15"/>
</svg>''',

"wind-energy": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="wbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a1060"/><stop offset="100%" stop-color="#0d0b3e"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#wbg)"/>
<!-- Hills -->
<path d="M0 380 Q150 350 300 365 Q500 380 650 355 Q750 345 800 360 L800 450 L0 450Z" fill="#0a0832"/>
<!-- Turbine 1 (main) -->
<line x1="300" y1="130" x2="300" y2="370" stroke="#C5E505" stroke-width="3" opacity=".5"/>
<g stroke="#C5E505" stroke-width="2.5" fill="none" opacity=".45">
<path d="M300 130 C290 90 270 50 260 20"/><path d="M300 130 C330 100 360 85 380 70"/><path d="M300 130 C280 160 275 195 270 220"/>
</g>
<circle cx="300" cy="130" r="6" fill="#C5E505" opacity=".3"/>
<!-- Turbine 2 -->
<line x1="520" y1="160" x2="520" y2="358" stroke="#C5E505" stroke-width="2.5" opacity=".35"/>
<g stroke="#C5E505" stroke-width="2" fill="none" opacity=".3">
<path d="M520 160 C510 125 495 95 488 70"/><path d="M520 160 C545 135 568 122 585 110"/><path d="M520 160 C505 185 500 215 497 240"/>
</g>
<circle cx="520" cy="160" r="5" fill="#C5E505" opacity=".2"/>
<!-- Turbine 3 (distant) -->
<line x1="680" y1="200" x2="680" y2="350" stroke="#C5E505" stroke-width="1.5" opacity=".2"/>
<g stroke="#C5E505" stroke-width="1.5" fill="none" opacity=".15">
<path d="M680 200 C673 175 665 155 660 140"/><path d="M680 200 C695 182 710 172 720 165"/><path d="M680 200 C672 220 668 240 666 255"/>
</g>
<!-- Clouds -->
<g fill="#fff" opacity=".04"><ellipse cx="200" cy="60" rx="80" ry="20"/><ellipse cx="600" cy="40" rx="60" ry="15"/></g>
<!-- Stars -->
<g fill="#fff" opacity=".25"><circle cx="100" cy="30" r="1"/><circle cx="450" cy="25" r="1.2"/><circle cx="750" cy="50" r="1"/></g>
</svg>''',

"fiber-optic": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="fg1" cx=".5" cy=".5" r=".5"><stop offset="0%" stop-color="#1B1464"/><stop offset="100%" stop-color="#070520"/></radialGradient></defs>
<rect width="800" height="450" fill="url(#fg1)"/>
<!-- Fiber strands -->
<g fill="none" stroke-width="2" opacity=".4">
<path d="M0 200 Q200 100 400 225 Q600 350 800 200" stroke="#00b4d8"/>
<path d="M0 230 Q200 130 400 225 Q600 320 800 230" stroke="#C5E505"/>
<path d="M0 250 Q200 180 400 225 Q600 270 800 220" stroke="#00d4aa" opacity=".3"/>
</g>
<!-- Data pulses on fibers -->
<g fill="#00b4d8" opacity=".7"><circle cx="120" cy="193" r="3"><animate attributeName="cx" values="120;680" dur="3s" repeatCount="indefinite"/><animate attributeName="cy" values="193;210" dur="3s" repeatCount="indefinite"/></circle></g>
<g fill="#C5E505" opacity=".7"><circle cx="300" cy="170" r="3"><animate attributeName="cx" values="300;750" dur="2.5s" repeatCount="indefinite"/></circle></g>
<!-- Network nodes -->
<g fill="none" stroke-width="1.5" opacity=".5">
<circle cx="150" cy="195" r="15" stroke="#00b4d8"/><circle cx="400" cy="225" r="20" stroke="#C5E505"/><circle cx="650" cy="210" r="15" stroke="#00b4d8"/>
</g>
<g fill="#C5E505" opacity=".5"><circle cx="150" cy="195" r="4"/><circle cx="400" cy="225" r="6"/><circle cx="650" cy="210" r="4"/></g>
<!-- Connections -->
<g stroke="#C5E505" stroke-width=".5" opacity=".15">
<line x1="150" y1="195" x2="250" y2="130"/><line x1="150" y1="195" x2="200" y2="300"/>
<line x1="400" y1="225" x2="350" y2="130"/><line x1="400" y1="225" x2="450" y2="320"/>
<line x1="650" y1="210" x2="600" y2="130"/><line x1="650" y1="210" x2="700" y2="310"/>
</g>
<!-- Rural houses (small) -->
<g fill="#C5E505" opacity=".15">
<path d="M200 310 L215 295 L230 310 L230 330 L200 330Z"/><path d="M550 300 L565 285 L580 300 L580 320 L550 320Z"/>
<path d="M700 320 L712 308 L724 320 L724 340 L700 340Z"/>
</g>
<!-- Speed indicator -->
<text x="400" y="400" fill="#00b4d8" font-size="11" font-family="monospace" text-anchor="middle" opacity=".25">187.37 Mbps</text>
</svg>''',

"network-partner": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Abstract network map -->
<g stroke="#00b4d8" stroke-width=".5" opacity=".1"><line x1="0" y1="0" x2="800" y2="450"/><line x1="800" y1="0" x2="0" y2="450"/><line x1="400" y1="0" x2="400" y2="450"/><line x1="0" y1="225" x2="800" y2="225"/></g>
<!-- Two network hubs -->
<circle cx="260" cy="210" r="70" fill="none" stroke="#C5E505" stroke-width="1.5" opacity=".2"/><circle cx="260" cy="210" r="45" fill="none" stroke="#C5E505" stroke-width="1" opacity=".15"/>
<circle cx="540" cy="240" r="70" fill="none" stroke="#00b4d8" stroke-width="1.5" opacity=".2"/><circle cx="540" cy="240" r="45" fill="none" stroke="#00b4d8" stroke-width="1" opacity=".15"/>
<!-- Central connection -->
<line x1="305" y1="220" x2="495" y2="235" stroke="#C5E505" stroke-width="2" stroke-dasharray="6 4" opacity=".35"/>
<circle cx="400" cy="227" r="10" fill="#C5E505" opacity=".15"/><circle cx="400" cy="227" r="4" fill="#C5E505" opacity=".4"/>
<!-- Hub centers -->
<circle cx="260" cy="210" r="18" fill="#C5E505" opacity=".12"/><circle cx="260" cy="210" r="6" fill="#C5E505" opacity=".5"/>
<circle cx="540" cy="240" r="18" fill="#00b4d8" opacity=".12"/><circle cx="540" cy="240" r="6" fill="#00b4d8" opacity=".5"/>
<!-- Satellite nodes -->
<g fill="#C5E505" opacity=".25"><circle cx="200" cy="150" r="4"/><circle cx="310" cy="145" r="3"/><circle cx="195" cy="270" r="3"/><circle cx="325" cy="260" r="4"/></g>
<g fill="#00b4d8" opacity=".25"><circle cx="480" cy="180" r="3"/><circle cx="610" cy="175" r="4"/><circle cx="490" cy="310" r="4"/><circle cx="605" cy="300" r="3"/></g>
<!-- Labels -->
<rect x="200" y="330" width="120" height="30" rx="4" fill="#C5E505" opacity=".06"/><rect x="480" y="330" width="120" height="30" rx="4" fill="#00b4d8" opacity=".06"/>
</svg>''',

"digital-inclusion": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Rural landscape -->
<path d="M0 320 Q100 300 200 310 Q400 330 600 305 Q700 295 800 310 L800 450 L0 450Z" fill="#0d0942"/>
<!-- School building -->
<rect x="280" y="200" width="240" height="120" rx="4" fill="#100c40" stroke="#C5E505" stroke-width="1" opacity=".5"/>
<path d="M270 200 L400 150 L530 200Z" fill="#100c40" stroke="#C5E505" stroke-width="1" opacity=".4"/>
<!-- Windows (lit) -->
<g fill="#C5E505" opacity=".15"><rect x="300" y="225" width="30" height="25" rx="2"/><rect x="345" y="225" width="30" height="25" rx="2"/><rect x="425" y="225" width="30" height="25" rx="2"/><rect x="470" y="225" width="30" height="25" rx="2"/></g>
<!-- Door -->
<rect x="385" y="275" width="30" height="45" rx="2" fill="#C5E505" opacity=".1"/>
<!-- WiFi signal -->
<g fill="none" stroke="#00b4d8" stroke-width="2" opacity=".3">
<path d="M400 170 Q370 155 400 140"/><path d="M400 170 Q430 155 400 140"/>
<path d="M400 155 Q360 135 400 115"/><path d="M400 155 Q440 135 400 115"/>
<path d="M400 140 Q350 115 400 90"/><path d="M400 140 Q450 115 400 90"/>
</g>
<circle cx="400" cy="175" r="4" fill="#00b4d8" opacity=".4"/>
<!-- Students count -->
<text x="400" y="410" fill="#00b4d8" font-size="12" font-family="monospace" text-anchor="middle" opacity=".2">4.700+ alunos conectados</text>
<!-- Connection line from tower -->
<line x1="100" y1="100" x2="400" y2="175" stroke="#00b4d8" stroke-width="1" stroke-dasharray="4 3" opacity=".15"/>
<line x1="100" y1="100" x2="100" y2="310" stroke="#C5E505" stroke-width="2" opacity=".2"/>
</svg>''',

"tv-streaming": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<!-- Living room ambiance -->
<rect x="0" y="380" width="800" height="70" fill="#080628"/>
<!-- TV Screen -->
<rect x="175" y="55" width="450" height="265" rx="6" fill="#100c40" stroke="#C5E505" stroke-width="1.5" opacity=".5"/>
<rect x="190" y="70" width="420" height="235" rx="3" fill="#0a0832"/>
<!-- Content on screen -->
<rect x="210" y="90" width="180" height="100" rx="3" fill="#C5E505" opacity=".06"/>
<rect x="410" y="90" width="180" height="30" rx="2" fill="#fff" opacity=".04"/><rect x="410" y="130" width="150" height="3" rx="1" fill="#fff" opacity=".04"/><rect x="410" y="145" width="130" height="3" rx="1" fill="#fff" opacity=".03"/><rect x="410" y="160" width="160" height="3" rx="1" fill="#fff" opacity=".03"/>
<!-- Play button on thumbnail -->
<polygon points="280,125 280,155 305,140" fill="#C5E505" opacity=".2"/>
<!-- Progress bar -->
<rect x="210" y="275" width="380" height="3" rx="1.5" fill="#fff" opacity=".06"/><rect x="210" y="275" width="150" height="3" rx="1.5" fill="#C5E505" opacity=".2"/>
<!-- TV stand -->
<rect x="350" y="325" width="100" height="8" rx="3" fill="#C5E505" opacity=".1"/>
<rect x="320" y="333" width="160" height="4" rx="2" fill="#C5E505" opacity=".08"/>
<!-- Remote control -->
<rect x="560" y="390" width="20" height="45" rx="8" fill="#1B1464" stroke="#C5E505" stroke-width="1" opacity=".3" transform="rotate(-15 570 412)"/>
<!-- Channel dots -->
<g fill="#C5E505" opacity=".2"><circle cx="250" y="210" r="4"/><circle cx="310" y="210" r="4"/><circle cx="370" y="210" r="4"/><circle cx="430" y="210" r="4"/></g>
</svg>''',

"solidarity": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="sg1" cx=".5" cy=".4" r=".5"><stop offset="0%" stop-color="#2d2399" stop-opacity=".3"/><stop offset="100%" stop-color="#1B1464" stop-opacity="0"/></radialGradient></defs>
<rect width="800" height="450" fill="#1B1464"/>
<rect width="800" height="450" fill="url(#sg1)"/>
<!-- Hands reaching -->
<g fill="none" stroke="#C5E505" stroke-width="2" opacity=".3">
<path d="M250 300 Q300 200 400 180 Q500 200 550 300"/>
<path d="M280 310 Q340 230 400 215 Q460 230 520 310"/>
</g>
<!-- Heart -->
<path d="M370 180 Q370 150 400 150 Q430 150 430 180 Q430 210 400 240 Q370 210 370 180Z" fill="#C5E505" opacity=".12" stroke="#C5E505" stroke-width="1.5" opacity=".3"/>
<!-- People silhouettes in circle -->
<g fill="#C5E505" opacity=".15">
<circle cx="250" cy="310" r="12"/><rect x="243" y="322" width="14" height="20" rx="4"/>
<circle cx="320" cy="330" r="12"/><rect x="313" y="342" width="14" height="20" rx="4"/>
<circle cx="400" cy="340" r="12"/><rect x="393" y="352" width="14" height="20" rx="4"/>
<circle cx="480" cy="330" r="12"/><rect x="473" y="342" width="14" height="20" rx="4"/>
<circle cx="550" cy="310" r="12"/><rect x="543" y="322" width="14" height="20" rx="4"/>
</g>
<!-- Connection arcs -->
<g stroke="#C5E505" stroke-width=".5" opacity=".15" fill="none">
<path d="M250 310 Q300 280 320 330"/><path d="M320 330 Q360 300 400 340"/>
<path d="M400 340 Q440 300 480 330"/><path d="M480 330 Q510 280 550 310"/>
</g>
<!-- 8a edition badge -->
<circle cx="680" cy="80" r="30" fill="#C5E505" opacity=".08" stroke="#C5E505" stroke-width="1" opacity=".2"/>
<text x="680" y="87" fill="#C5E505" font-size="16" font-family="sans-serif" text-anchor="middle" opacity=".3">8ª</text>
</svg>''',

"governance": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Table (ellipse) -->
<ellipse cx="400" cy="260" rx="250" ry="70" fill="#0d0942" stroke="#C5E505" stroke-width="1" opacity=".3"/>
<!-- Chairs/people around table -->
<g fill="#C5E505" opacity=".2">
<circle cx="200" cy="230" r="10"/><circle cx="260" cy="205" r="10"/><circle cx="340" cy="195" r="10"/><circle cx="420" cy="192" r="10"/><circle cx="500" cy="195" r="10"/><circle cx="560" cy="210" r="10"/><circle cx="600" cy="235" r="10"/>
<circle cx="230" cy="300" r="10"/><circle cx="320" cy="318" r="10"/><circle cx="420" cy="325" r="10"/><circle cx="510" cy="316" r="10"/><circle cx="580" cy="295" r="10"/>
</g>
<!-- Central document -->
<rect x="370" y="240" width="60" height="40" rx="3" fill="#0d0942" stroke="#C5E505" stroke-width="1" opacity=".3"/>
<rect x="378" y="250" width="44" height="2" rx="1" fill="#C5E505" opacity=".15"/><rect x="378" y="258" width="38" height="2" rx="1" fill="#C5E505" opacity=".1"/><rect x="378" y="266" width="42" height="2" rx="1" fill="#C5E505" opacity=".1"/>
<!-- Header -->
<rect x="250" y="60" width="300" height="60" rx="6" fill="#0d0942" stroke="#C5E505" stroke-width="1" opacity=".25"/>
<text x="400" y="97" fill="#C5E505" font-size="14" font-family="sans-serif" text-anchor="middle" opacity=".3">ASSEMBLEIA GERAL</text>
<!-- Vote marks -->
<g fill="#C5E505" opacity=".15"><text x="300" y="150" font-size="18">✓</text><text x="370" y="145" font-size="18">✓</text><text x="440" y="150" font-size="18">✓</text><text x="510" y="148" font-size="18">✓</text></g>
</svg>''',

"promotion": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0a0832"/>
<!-- Flash effect -->
<polygon points="400,50 420,180 500,200 420,220 440,350 380,240 300,260 380,200 360,100" fill="#C5E505" opacity=".08"/>
<!-- Banner -->
<rect x="150" y="100" width="500" height="250" rx="12" fill="#1B1464" stroke="#C5E505" stroke-width="2" opacity=".4"/>
<!-- Starburst -->
<g stroke="#C5E505" stroke-width="1" opacity=".1"><line x1="400" y1="150" x2="400" y2="80"/><line x1="400" y1="150" x2="460" y2="90"/><line x1="400" y1="150" x2="340" y2="90"/><line x1="400" y1="150" x2="490" y2="130"/><line x1="400" y1="150" x2="310" y2="130"/></g>
<!-- Percentage -->
<text x="400" y="220" fill="#C5E505" font-size="72" font-family="sans-serif" text-anchor="middle" font-weight="bold" opacity=".2">%</text>
<!-- Tag -->
<path d="M310 270 L490 270 L510 290 L490 310 L310 310 L290 290Z" fill="#C5E505" opacity=".08" stroke="#C5E505" stroke-width="1" opacity=".2"/>
<rect x="330" y="282" width="140" height="3" rx="1.5" fill="#fff" opacity=".08"/>
<!-- Confetti dots -->
<g fill="#C5E505" opacity=".15"><circle cx="180" cy="130" r="4"/><circle cx="620" cy="140" r="3"/><circle cx="200" cy="300" r="3"/><circle cx="600" cy="310" r="4"/></g>
<g fill="#00b4d8" opacity=".1"><circle cx="250" cy="120" r="3"/><circle cx="550" cy="130" r="4"/></g>
</svg>''',

"celebration": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="cbg" cx=".5" cy=".6" r=".6"><stop offset="0%" stop-color="#1B1464"/><stop offset="100%" stop-color="#0a0832"/></radialGradient></defs>
<rect width="800" height="450" fill="url(#cbg)"/>
<!-- Fireworks -->
<g stroke="#C5E505" stroke-width="1.5" opacity=".25">
<line x1="200" y1="150" x2="200" y2="80"/><line x1="200" y1="150" x2="160" y2="100"/><line x1="200" y1="150" x2="240" y2="100"/><line x1="200" y1="150" x2="150" y2="140"/><line x1="200" y1="150" x2="250" y2="140"/>
<line x1="600" y1="120" x2="600" y2="50"/><line x1="600" y1="120" x2="560" y2="70"/><line x1="600" y1="120" x2="640" y2="70"/><line x1="600" y1="120" x2="550" y2="110"/><line x1="600" y1="120" x2="650" y2="110"/>
</g>
<g fill="#C5E505" opacity=".3"><circle cx="200" cy="80" r="2"/><circle cx="160" cy="100" r="2"/><circle cx="240" cy="100" r="2"/><circle cx="600" cy="50" r="2"/><circle cx="560" cy="70" r="2"/><circle cx="640" cy="70" r="2"/></g>
<!-- Family silhouettes -->
<g fill="#C5E505" opacity=".1">
<circle cx="300" cy="300" r="15"/><rect x="290" y="315" width="20" height="30" rx="5"/>
<circle cx="350" cy="295" r="17"/><rect x="338" y="312" width="24" height="35" rx="6"/>
<circle cx="410" cy="310" r="12"/><rect x="402" y="322" width="16" height="24" rx="4"/>
<circle cx="460" cy="295" r="17"/><rect x="448" y="312" width="24" height="35" rx="6"/>
<circle cx="510" cy="300" r="15"/><rect x="500" y="315" width="20" height="30" rx="5"/>
</g>
<!-- Star -->
<text x="400" y="200" fill="#C5E505" font-size="30" text-anchor="middle" opacity=".15">★</text>
<!-- Connection waves -->
<g stroke="#C5E505" stroke-width="1" fill="none" opacity=".1">
<path d="M250 390 Q400 360 550 390"/><path d="M200 410 Q400 380 600 410"/>
</g>
</svg>''',

"cooperation": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Two overlapping circles (Venn) -->
<circle cx="310" cy="225" r="100" fill="none" stroke="#C5E505" stroke-width="2" opacity=".2"/>
<circle cx="490" cy="225" r="100" fill="none" stroke="#00b4d8" stroke-width="2" opacity=".2"/>
<!-- Overlap area fill -->
<clipPath id="clip1"><circle cx="310" cy="225" r="100"/></clipPath>
<circle cx="490" cy="225" r="100" fill="#C5E505" opacity=".05" clip-path="url(#clip1)"/>
<!-- Handshake in center -->
<g stroke="#C5E505" stroke-width="2" fill="none" opacity=".3" transform="translate(370,210)">
<path d="M0 20 Q15 0 30 10 L50 20 Q60 25 55 35 L30 45 Q20 50 10 40Z"/>
<path d="M60 20 Q45 0 30 10" stroke="#00b4d8"/>
</g>
<!-- Labels -->
<text x="250" y="230" fill="#C5E505" font-size="12" font-family="sans-serif" text-anchor="middle" opacity=".2">COPREL</text>
<text x="550" y="230" fill="#00b4d8" font-size="12" font-family="sans-serif" text-anchor="middle" opacity=".2">CERFOX</text>
<!-- Network lines -->
<g stroke="#C5E505" stroke-width=".5" opacity=".1">
<line x1="210" y1="225" x2="100" y2="150"/><line x1="210" y1="225" x2="100" y2="300"/>
<line x1="310" y1="125" x2="310" y2="60"/>
</g>
<g stroke="#00b4d8" stroke-width=".5" opacity=".1">
<line x1="590" y1="225" x2="700" y2="150"/><line x1="590" y1="225" x2="700" y2="300"/>
<line x1="490" y1="125" x2="490" y2="60"/>
</g>
</svg>''',

"dashboard": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<!-- Monitor frame -->
<rect x="100" y="30" width="600" height="360" rx="8" fill="#100c40" stroke="#C5E505" stroke-width="1" opacity=".35"/>
<!-- Top bar -->
<rect x="100" y="30" width="600" height="35" rx="8" fill="#0a0832"/>
<g fill="#C5E505" opacity=".2"><circle cx="130" cy="48" r="5"/><circle cx="150" cy="48" r="5"/><circle cx="170" cy="48" r="5"/></g>
<!-- KPI cards -->
<rect x="130" y="80" width="170" height="70" rx="4" fill="#C5E505" opacity=".06"/><rect x="315" y="80" width="170" height="70" rx="4" fill="#00b4d8" opacity=".06"/><rect x="500" y="80" width="170" height="70" rx="4" fill="#C5E505" opacity=".06"/>
<rect x="145" y="95" width="60" height="4" rx="2" fill="#C5E505" opacity=".15"/><rect x="145" y="110" width="100" height="8" rx="2" fill="#C5E505" opacity=".2"/>
<rect x="330" y="95" width="60" height="4" rx="2" fill="#00b4d8" opacity=".15"/><rect x="330" y="110" width="100" height="8" rx="2" fill="#00b4d8" opacity=".2"/>
<rect x="515" y="95" width="60" height="4" rx="2" fill="#C5E505" opacity=".15"/><rect x="515" y="110" width="100" height="8" rx="2" fill="#C5E505" opacity=".2"/>
<!-- Chart area -->
<rect x="130" y="170" width="350" height="180" rx="4" fill="#0a0832" opacity=".5"/>
<polyline points="150,320 200,290 250,310 300,260 350,280 400,230 450,250" stroke="#C5E505" stroke-width="2" fill="none" opacity=".4"/>
<path d="M150 320 L200 290 L250 310 L300 260 L350 280 L400 230 L450 250 L450 340 L150 340Z" fill="#C5E505" opacity=".04"/>
<!-- Side chart -->
<rect x="500" y="170" width="170" height="180" rx="4" fill="#0a0832" opacity=".5"/>
<g fill="#C5E505" opacity=".15"><rect x="520" y="250" width="30" height="80" rx="2"/><rect x="560" y="220" width="30" height="110" rx="2"/><rect x="600" y="270" width="30" height="60" rx="2"/><rect x="640" y="200" width="30" height="130" rx="2"/></g>
</svg>''',

"erp-transform": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Central hub -->
<rect x="310" y="160" width="180" height="130" rx="10" fill="#0d0942" stroke="#C5E505" stroke-width="1.5" opacity=".4"/>
<text x="400" y="215" fill="#C5E505" font-size="22" font-family="sans-serif" text-anchor="middle" font-weight="bold" opacity=".3">LINKA</text>
<text x="400" y="240" fill="#C5E505" font-size="11" font-family="monospace" text-anchor="middle" opacity=".2">SAP S/4HANA</text>
<!-- Connected modules -->
<g fill="#0d0942" stroke="#C5E505" stroke-width="1" opacity=".3">
<rect x="80" y="60" width="120" height="60" rx="6"/><rect x="600" y="60" width="120" height="60" rx="6"/>
<rect x="80" y="330" width="120" height="60" rx="6"/><rect x="600" y="330" width="120" height="60" rx="6"/>
<rect x="80" y="195" width="120" height="60" rx="6"/><rect x="600" y="195" width="120" height="60" rx="6"/>
</g>
<!-- Labels -->
<g fill="#C5E505" font-size="9" font-family="sans-serif" text-anchor="middle" opacity=".2">
<text x="140" y="95">Financeiro</text><text x="660" y="95">Compras</text>
<text x="140" y="230">RH</text><text x="660" y="230">Estoque</text>
<text x="140" y="365">Faturamento</text><text x="660" y="365">Projetos</text>
</g>
<!-- Connection lines -->
<g stroke="#C5E505" stroke-width="1" opacity=".15">
<line x1="200" y1="90" x2="310" y2="190"/><line x1="600" y1="90" x2="490" y2="190"/>
<line x1="200" y1="225" x2="310" y2="225"/><line x1="600" y1="225" x2="490" y2="225"/>
<line x1="200" y1="360" x2="310" y2="260"/><line x1="600" y1="360" x2="490" y2="260"/>
</g>
<!-- Data flow dots -->
<g fill="#C5E505" opacity=".3"><circle cx="255" cy="140" r="2"><animate attributeName="cx" values="200;310" dur="2s" repeatCount="indefinite"/></circle></g>
</svg>''',

"conference": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#0d0b3e"/>
<!-- Stage -->
<rect x="100" y="40" width="600" height="250" rx="6" fill="#100c40" stroke="#C5E505" stroke-width="1" opacity=".35"/>
<!-- Presentation screen -->
<rect x="200" y="60" width="400" height="200" rx="4" fill="#0a0832" stroke="#C5E505" stroke-width=".5" opacity=".3"/>
<!-- Screen content -->
<rect x="220" y="80" width="160" height="90" rx="3" fill="#C5E505" opacity=".04"/>
<rect x="400" y="80" width="180" height="10" rx="2" fill="#fff" opacity=".04"/><rect x="400" y="100" width="150" height="3" rx="1" fill="#fff" opacity=".03"/><rect x="400" y="112" width="170" height="3" rx="1" fill="#fff" opacity=".03"/>
<rect x="400" y="135" width="100" height="30" rx="3" fill="#C5E505" opacity=".06"/>
<!-- Podium -->
<rect x="370" y="270" width="60" height="40" rx="3" fill="#C5E505" opacity=".08"/>
<!-- Speaker -->
<circle cx="400" cy="300" r="6" fill="#C5E505" opacity=".15"/>
<!-- Audience rows -->
<g fill="#0d0942" opacity=".8">
<ellipse cx="150" cy="400" rx="30" ry="40"/><ellipse cx="220" cy="395" rx="28" ry="45"/><ellipse cx="290" cy="400" rx="30" ry="40"/><ellipse cx="360" cy="398" rx="28" ry="42"/>
<ellipse cx="440" cy="398" rx="28" ry="42"/><ellipse cx="510" cy="400" rx="30" ry="40"/><ellipse cx="580" cy="395" rx="28" ry="45"/><ellipse cx="650" cy="400" rx="30" ry="40"/>
</g>
<!-- Stage lights -->
<g fill="#C5E505" opacity=".15"><circle cx="200" cy="35" r="5"/><circle cx="400" cy="30" r="6"/><circle cx="600" cy="35" r="5"/></g>
</svg>''',

"security": '''<svg viewBox="0 0 800 450" xmlns="http://www.w3.org/2000/svg">
<rect width="800" height="450" fill="#1B1464"/>
<!-- Shield -->
<path d="M400 80 L500 120 L500 250 Q500 320 400 360 Q300 320 300 250 L300 120Z" fill="#0d0942" stroke="#C5E505" stroke-width="2" opacity=".35"/>
<!-- Lock inside shield -->
<rect x="365" y="200" width="70" height="55" rx="6" fill="#100c40" stroke="#C5E505" stroke-width="1.5" opacity=".35"/>
<path d="M380 200 L380 180 Q380 155 400 155 Q420 155 420 180 L420 200" fill="none" stroke="#C5E505" stroke-width="2" opacity=".3"/>
<circle cx="400" cy="225" r="8" fill="#C5E505" opacity=".2"/><rect x="397" y="230" width="6" height="12" rx="3" fill="#C5E505" opacity=".2"/>
<!-- Concentric security rings -->
<g fill="none" stroke="#C5E505" stroke-width=".5" opacity=".1">
<circle cx="400" cy="225" r="120"/><circle cx="400" cy="225" r="160"/><circle cx="400" cy="225" r="200"/>
</g>
<!-- Digital particles -->
<g fill="#C5E505" opacity=".15">
<text x="150" y="150" font-size="10" font-family="monospace">01001</text><text x="600" y="180" font-size="10" font-family="monospace">11010</text>
<text x="120" y="350" font-size="10" font-family="monospace">10110</text><text x="620" y="330" font-size="10" font-family="monospace">01101</text>
</g>
<!-- Check marks -->
<g fill="#C5E505" opacity=".2"><text x="350" y="140" font-size="16">✓</text><text x="440" y="140" font-size="16">✓</text></g>
</svg>''',

    }
    return svgs.get(theme, svgs["corporate-event"])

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
