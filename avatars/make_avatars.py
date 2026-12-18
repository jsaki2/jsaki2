#!/usr/bin/env python3
"""Original anime-style avatars for the jsaki2 profile — hand-authored SVG, dark/tech palette.

No third-party artwork, so no licence or attribution questions.
Run: python3 make_avatars.py   → avatar-a/b/c.svg
"""
import pathlib

OUT = pathlib.Path(__file__).parent

BASE = """<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460" viewBox="0 0 460 460">
  <defs>
    <radialGradient id="bg" cx="50%" cy="30%" r="76%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="58%" stop-color="{bg2}"/>
      <stop offset="100%" stop-color="{bg3}"/>
    </radialGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="vig" cx="50%" cy="46%" r="62%">
      <stop offset="60%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0.62"/>
    </radialGradient>
    <linearGradient id="skin" x1="0.15" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="#ffe9d9"/>
      <stop offset="62%" stop-color="#f7d6c1"/>
      <stop offset="100%" stop-color="#e6b9a2"/>
    </linearGradient>
    <linearGradient id="hair" x1="0.1" y1="0" x2="0.9" y2="1">
      <stop offset="0%" stop-color="{hair1}"/>
      <stop offset="50%" stop-color="{hair2}"/>
      <stop offset="100%" stop-color="{hair3}"/>
    </linearGradient>
    <linearGradient id="hairBack" x1="0.2" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{hair2}"/>
      <stop offset="100%" stop-color="{hair3}"/>
    </linearGradient>
    <linearGradient id="iris" x1="0.5" y1="0" x2="0.5" y2="1">
      <stop offset="0%" stop-color="{iris1}"/>
      <stop offset="42%" stop-color="{iris2}"/>
      <stop offset="100%" stop-color="{iris3}"/>
    </linearGradient>
    <linearGradient id="hood" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="#1f3252"/>
      <stop offset="100%" stop-color="#0a1120"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{gridc}" stroke-width="1" stroke-opacity="0.5"/>
    </pattern>
    <clipPath id="clip"><circle cx="230" cy="230" r="228"/></clipPath>
  </defs>

  <g clip-path="url(#clip)">
    <rect width="460" height="460" fill="url(#bg)"/>
    <rect width="460" height="460" fill="url(#grid)"/>
    <circle cx="112" cy="104" r="200" fill="url(#glow)"/>
    <circle cx="352" cy="372" r="170" fill="url(#glow)" opacity="0.45"/>

    <g font-family="ui-monospace, Menlo, monospace" font-size="10.5" fill="{accent}" opacity="0.3">
      {rain}
    </g>

    <!-- ═══ character (zoom 1.16 about the head) ═══ -->
    <g transform="translate(230,222) scale(1.16) translate(-230,-240)">

      <!-- shoulders / hoodie -->
      <path d="M70 470 C80 382 132 342 178 330 L282 330 C328 342 380 382 390 470 Z" fill="url(#hood)"/>
      <path d="M178 330 C198 366 262 366 282 330" fill="#070c16"/>
      <path d="M188 338 C212 374 248 374 272 338" fill="none" stroke="{accent}" stroke-opacity="0.6" stroke-width="2.6"/>
      <path d="M108 418 C146 398 206 392 230 392 C254 392 314 398 352 418" fill="none" stroke="#2a3f5e" stroke-width="2"/>
      <path d="M230 392 v78" stroke="#2a3f5e" stroke-width="2.6"/>
      <path d="M230 392 v78" stroke="{accent}" stroke-opacity="0.28" stroke-width="1.2"/>
      <rect x="298" y="410" width="34" height="18" rx="4" fill="none" stroke="{accent}" stroke-opacity="0.5" stroke-width="1.8"/>
      <path d="M304 419 h22" stroke="{accent}" stroke-opacity="0.5" stroke-width="1.6"/>

      <!-- neck -->
      <path d="M206 292 h48 v40 c0 12 -12 18 -24 18 c-12 0 -24 -6 -24 -18 Z" fill="#e9bda6"/>
      <path d="M206 292 h48 v18 c-16 12 -32 12 -48 0 Z" fill="#d3a08b" opacity="0.85"/>

      {backhair}

      <path d="M96 470 C104 400 142 344 190 326" fill="none" stroke="{accent}" stroke-opacity="0.28" stroke-width="5" stroke-linecap="round"/>
      <path d="M364 470 C356 400 318 344 270 326" fill="none" stroke="{accent2}" stroke-opacity="0.16" stroke-width="5" stroke-linecap="round"/>

      <!-- headband sits behind the hair -->
      <path d="M150 228 C144 144 186 108 230 108 C274 108 316 144 310 228" fill="none" stroke="#16233a" stroke-width="17" stroke-linecap="round"/>
      <path d="M150 228 C144 144 186 108 230 108 C274 108 316 144 310 228" fill="none" stroke="{accent}" stroke-width="2.4" stroke-opacity="0.65" stroke-linecap="round"/>

      <!-- face -->
      <path d="M164 210 C164 170 194 150 230 150 C266 150 296 170 296 210
               C296 258 280 302 230 326 C180 302 164 258 164 210 Z" fill="url(#skin)"/>
      <path d="M230 326 C204 316 189 292 181 264 C193 294 210 310 230 316
               C250 310 267 294 279 264 C271 292 256 316 230 326 Z" fill="#dfb29b" opacity="0.45"/>
      <ellipse cx="164" cy="236" rx="9" ry="14" fill="#f4ccb6"/>
      <ellipse cx="296" cy="236" rx="9" ry="14" fill="#e8bfa9"/>

      <!-- eyes -->
      <ellipse cx="199" cy="238" rx="18" ry="21" fill="#ffffff"/>
      <ellipse cx="261" cy="238" rx="18" ry="21" fill="#ffffff"/>
      <circle cx="200" cy="241" r="13" fill="url(#iris)"/>
      <circle cx="260" cy="241" r="13" fill="url(#iris)"/>
      <circle cx="200" cy="242" r="6" fill="#06121b"/>
      <circle cx="260" cy="242" r="6" fill="#06121b"/>
      <circle cx="205" cy="234" r="5" fill="#ffffff"/>
      <circle cx="265" cy="234" r="5" fill="#ffffff"/>
      <circle cx="196" cy="248" r="2.4" fill="#ffffff" opacity="0.9"/>
      <circle cx="256" cy="248" r="2.4" fill="#ffffff" opacity="0.9"/>
      <path d="M190 226 C186 234 186 242 190 250" fill="none" stroke="{iris3}" stroke-opacity="0.35" stroke-width="2"/>
      <path d="M270 226 C274 234 274 242 270 250" fill="none" stroke="{iris3}" stroke-opacity="0.35" stroke-width="2"/>
      <!-- lash line + tips -->
      <path d="M180 224 C188 212 210 211 218 223" fill="none" stroke="#161d2e" stroke-width="5.6" stroke-linecap="round"/>
      <path d="M242 223 C250 211 272 212 280 224" fill="none" stroke="#161d2e" stroke-width="5.6" stroke-linecap="round"/>
      <path d="M180 224 l-7 -5" stroke="#161d2e" stroke-width="3" stroke-linecap="round"/>
      <path d="M280 224 l7 -5" stroke="#161d2e" stroke-width="3" stroke-linecap="round"/>
      <!-- brows (visible: fringe parts at the centre) -->
      <path d="M184 211 C191 205 205 205 213 210" fill="none" stroke="#33405c" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M247 210 C255 205 269 205 276 211" fill="none" stroke="#33405c" stroke-width="2.6" stroke-linecap="round"/>

      <!-- blush · nose · mouth -->
      <ellipse cx="179" cy="268" rx="13" ry="5.6" fill="#f19b9b" opacity="0.28"/>
      <ellipse cx="281" cy="268" rx="13" ry="5.6" fill="#f19b9b" opacity="0.28"/>
      <path d="M230 264 l4 6" stroke="#d99f88" stroke-width="2.3" stroke-linecap="round"/>
      <path d="M222 286 C226 291 234 291 238 286" fill="none" stroke="#b4705f" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M228 291 C229 293 231 293 232 291" fill="none" stroke="#b4705f" stroke-width="1.8" stroke-linecap="round"/>

      {fronthair}
      <path d="M186 168 C204 146 256 146 274 168" fill="none" stroke="{hair1}" stroke-width="7" stroke-opacity="0.55" stroke-linecap="round"/>

      <rect x="126" y="218" width="36" height="56" rx="17" fill="#101a2c" stroke="#2b4a6f" stroke-width="2"/>
      <rect x="298" y="218" width="36" height="56" rx="17" fill="#101a2c" stroke="#2b4a6f" stroke-width="2"/>
      <circle cx="144" cy="246" r="7.4" fill="none" stroke="{accent}" stroke-width="2.4"/>
      <circle cx="316" cy="246" r="7.4" fill="none" stroke="{accent}" stroke-width="2.4"/>
      {glasses}
    </g>

    <!-- rim light along the silhouette -->
    <rect width="460" height="460" fill="url(#vig)"/>
  </g>

  <circle cx="230" cy="230" r="227" fill="none" stroke="#26364a" stroke-width="2"/>
</svg>
"""

HAIR_LONG = """      <path d="M144 240 C130 156 172 92 230 90 C288 92 330 156 316 240
               C324 300 312 344 292 362 C288 320 284 290 280 272
               C256 292 204 292 180 272 C176 290 172 320 168 362
               C148 344 136 300 144 240 Z" fill="url(#hairBack)"/>
      <path d="M146 246 C136 300 142 344 158 370 C164 330 166 294 166 268 Z" fill="url(#hairBack)"/>"""

HAIR_SHORT = """      <path d="M150 244 C138 162 176 94 230 92 C284 94 322 162 310 244
               C309 272 300 292 292 302 C290 274 286 254 282 240
               C258 258 202 258 178 240 C174 254 170 274 168 302
               C160 292 151 272 150 244 Z" fill="url(#hairBack)"/>"""

HAIR_TWIN = """      <path d="M146 238 C132 154 174 92 230 90 C286 92 328 154 314 238
               C320 292 310 334 292 350 C288 312 284 284 280 268
               C256 288 204 288 180 268 C176 284 172 312 168 350
               C150 334 140 292 146 238 Z" fill="url(#hairBack)"/>
      <path d="M152 262 C112 282 94 332 104 388 C128 370 144 342 150 312 Z" fill="url(#hairBack)"/>
      <path d="M308 262 C348 282 366 332 356 388 C332 370 316 342 310 312 Z" fill="url(#hairBack)"/>
      <circle cx="140" cy="292" r="9" fill="{accent2}" opacity="0.85"/>
      <circle cx="320" cy="292" r="9" fill="{accent2}" opacity="0.85"/>"""

# centre-parted fringe: leaves the middle of the forehead (and the brows) visible
FRINGE_LONG = """      <!-- fringe: centre part, two swept bangs -->
      <path d="M158 226 C150 176 176 136 212 130
               C219 143 225 150 230 151 C235 150 241 143 248 130
               C284 136 310 176 302 226
               C296 202 288 190 280 184 C272 202 262 212 250 216
               C254 198 250 186 244 178 C232 198 212 208 192 210
               C188 200 182 192 176 188 C168 198 161 212 158 226 Z" fill="url(#hair)"/>
      <path d="M196 206 C208 200 220 197 230 197 C240 197 252 200 264 206" fill="none" stroke="{hair1}" stroke-width="2.2" opacity="0.85"/>
      <path d="M170 190 C178 170 196 152 218 146" fill="none" stroke="{accent}" stroke-width="2.8" stroke-opacity="0.5" stroke-linecap="round"/>
      <path d="M158 222 C150 258 152 292 162 316 C168 296 172 274 174 254 C172 240 165 228 158 222 Z" fill="url(#hair)"/>
      <path d="M302 222 C310 258 308 292 298 316 C292 296 288 274 286 254 C288 240 295 228 302 222 Z" fill="url(#hair)"/>
      <path d="M232 130 C230 120 234 112 242 108" fill="none" stroke="url(#hair)" stroke-width="6" stroke-linecap="round"/>
      <path d="M240 112 C246 109 251 112 252 117" fill="none" stroke="{accent}" stroke-width="2.4" stroke-opacity="0.6" stroke-linecap="round"/>"""

FRINGE_SHORT = """      <!-- fringe: short spiky, centre part -->
      <path d="M156 226 C148 172 176 132 214 126
               C220 141 225 148 230 149 C235 148 240 141 246 126
               C284 132 312 172 304 226
               C298 202 290 190 282 184 C274 200 264 210 252 214
               C256 196 252 184 246 176 C234 196 212 206 194 208
               C190 198 184 190 178 186 C170 196 162 212 156 226 Z" fill="url(#hair)"/>
      <path d="M176 186 C188 166 206 152 230 148 C254 146 276 156 288 174" fill="none" stroke="{hair1}" stroke-width="2.4" opacity="0.85"/>
      <path d="M168 182 C178 162 196 146 220 142" fill="none" stroke="{accent}" stroke-width="2.8" stroke-opacity="0.5" stroke-linecap="round"/>
      <path d="M156 220 C150 242 152 264 160 282 C164 266 168 252 170 240 Z" fill="url(#hair)"/>
      <path d="M304 220 C310 242 308 264 300 282 C296 266 292 252 290 240 Z" fill="url(#hair)"/>
      <path d="M220 126 C224 116 232 110 240 112" fill="none" stroke="url(#hair)" stroke-width="5.4" stroke-linecap="round"/>"""

FRINGE_TWIN = """      <!-- fringe: long centre-part with a swept right bang -->
      <path d="M156 224 C148 172 176 130 212 124
               C219 143 225 150 230 151 C235 150 241 143 246 124
               C286 130 312 172 304 224
               C300 200 292 186 282 180 C272 202 258 214 242 218
               C246 196 242 182 236 174 C222 200 198 210 182 210
               C178 198 174 192 170 188 C162 196 158 210 156 224 Z" fill="url(#hair)"/>
      <path d="M198 206 C210 199 222 196 232 196 C244 196 256 200 268 206" fill="none" stroke="{hair1}" stroke-width="2.2" opacity="0.8"/>
      <path d="M168 186 C176 168 194 152 216 146" fill="none" stroke="{accent}" stroke-width="2.8" stroke-opacity="0.5" stroke-linecap="round"/>
      <path d="M156 220 C148 256 150 294 160 320 C166 298 170 276 172 256 C170 242 163 226 156 220 Z" fill="url(#hair)"/>
      <path d="M304 220 C312 256 310 294 300 320 C294 298 290 276 288 256 C290 242 297 226 304 220 Z" fill="url(#hair)"/>
      <path d="M268 152 C282 144 294 150 296 162" fill="none" stroke="{accent2}" stroke-width="3" stroke-opacity="0.8" stroke-linecap="round"/>"""

RAIN = ("""<text x="30" y="146">0x1f</text><text x="398" y="192">11</text>
      <text x="46" y="316">10</text><text x="392" y="342">01</text>
      <text x="60" y="86">np</text><text x="380" y="98">kv</text>""")

GLASSES = """      <g fill="none" stroke="{accent}" stroke-width="2" stroke-opacity="0.8">
        <rect x="177" y="220" width="45" height="37" rx="10"/>
        <rect x="238" y="220" width="45" height="37" rx="10"/>
        <path d="M222 236 h16"/><path d="M177 230 l-17 -7"/><path d="M283 230 l17 -7"/>
      </g>
      <rect x="179" y="222" width="41" height="33" rx="9" fill="{accent}" opacity="0.06"/>
      <rect x="240" y="222" width="41" height="33" rx="9" fill="{accent}" opacity="0.06"/>"""

VARIANTS = {
    "avatar-a": dict(  # cyan · long hair · headset
        accent="#5ee7ff", accent2="#4ade80",
        bg1="#13253f", bg2="#0a1120", bg3="#05070d", gridc="#1a2b46",
        hair1="#3f5b8c", hair2="#22304e", hair3="#121a2c",
        iris1="#0b3f52", iris2="#1e9fc4", iris3="#8ef2ff",
        backhair=HAIR_LONG, fronthair=FRINGE_LONG, glasses=""),

    "avatar-b": dict(  # green · short hair · glasses
        accent="#4ade80", accent2="#5ee7ff",
        bg1="#102b27", bg2="#08150f", bg3="#040a08", gridc="#1b3a2f",
        hair1="#4c6150", hair2="#263528", hair3="#141c17",
        iris1="#0d3f24", iris2="#28a05a", iris3="#9bf5b6",
        backhair=HAIR_SHORT, fronthair=FRINGE_SHORT, glasses=GLASSES),

    "avatar-c": dict(  # violet · twin tails
        accent="#8b7cff", accent2="#ff5ecb",
        bg1="#1e1740", bg2="#0c0a1c", bg3="#05040c", gridc="#2a2350",
        hair1="#5b4d94", hair2="#2f2657", hair3="#171233",
        iris1="#241a5c", iris2="#6a4fd8", iris3="#c9bcff",
        backhair=HAIR_TWIN, fronthair=FRINGE_TWIN, glasses=""),
}

for name, cfg in VARIANTS.items():
    svg = BASE
    for key, val in cfg.items():
        svg = svg.replace("{" + key + "}", val)
    svg = svg.replace("{rain}", RAIN)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print("wrote", name + ".svg")
