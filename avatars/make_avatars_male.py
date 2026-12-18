#!/usr/bin/env python3
"""Male, colder-palette anime avatars — original SVG art for the jsaki2 profile.

Run: python3 make_avatars_male.py  → m-*.svg
"""
import pathlib

OUT = pathlib.Path(__file__).parent

BASE = """<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460" viewBox="0 0 460 460">
  <defs>
    <radialGradient id="bg" cx="46%" cy="26%" r="80%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="56%" stop-color="{bg2}"/>
      <stop offset="100%" stop-color="{bg3}"/>
    </radialGradient>
    <radialGradient id="cold" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="vig" cx="50%" cy="44%" r="64%">
      <stop offset="56%" stop-color="#000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#000" stop-opacity="0.70"/>
    </radialGradient>
    <linearGradient id="skin" x1="0.2" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#f6e2d4"/>
      <stop offset="60%" stop-color="#e8cbb8"/>
      <stop offset="100%" stop-color="#cfae9b"/>
    </linearGradient>
    <linearGradient id="hair" x1="0.1" y1="0" x2="0.9" y2="1">
      <stop offset="0%" stop-color="{hair1}"/>
      <stop offset="52%" stop-color="{hair2}"/>
      <stop offset="100%" stop-color="{hair3}"/>
    </linearGradient>
    <linearGradient id="hairBack" x1="0.2" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{hair2}"/>
      <stop offset="100%" stop-color="{hair3}"/>
    </linearGradient>
    <linearGradient id="iris" x1="0.5" y1="0" x2="0.5" y2="1">
      <stop offset="0%" stop-color="{iris1}"/>
      <stop offset="40%" stop-color="{iris2}"/>
      <stop offset="100%" stop-color="{iris3}"/>
    </linearGradient>
    <linearGradient id="coat" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0%" stop-color="{coat1}"/>
      <stop offset="100%" stop-color="{coat2}"/>
    </linearGradient>
    <pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse">
      <path d="M34 0H0V34" fill="none" stroke="{gridc}" stroke-width="1" stroke-opacity="0.55"/>
    </pattern>
    <clipPath id="clip"><circle cx="230" cy="230" r="228"/></clipPath>
  </defs>

  <g clip-path="url(#clip)">
    <rect width="460" height="460" fill="url(#bg)"/>
    <rect width="460" height="460" fill="url(#grid)"/>
    <circle cx="96" cy="86" r="210" fill="url(#cold)"/>
    <circle cx="372" cy="392" r="150" fill="url(#cold)" opacity="0.4"/>

    <g font-family="ui-monospace, Menlo, monospace" font-size="10" fill="{accent}" opacity="0.26">
      {rain}
    </g>

    <g transform="translate(230,220) scale(1.18) translate(-230,-240)">

      <!-- jacket + high collar -->
      <path d="M64 470 C74 380 130 336 178 324 L282 324 C330 336 386 380 396 470 Z" fill="url(#coat)"/>
      <path d="M178 324 C198 360 262 360 282 324 L296 344 C270 384 190 384 164 344 Z" fill="{coat2}"/>
      <path d="M182 330 C204 364 256 364 278 330" fill="none" stroke="{accent}" stroke-opacity="0.55" stroke-width="2.2"/>
      <path d="M230 348 v120" stroke="{accent}" stroke-opacity="0.22" stroke-width="2"/>
      <path d="M150 470 C146 412 160 372 186 350" fill="none" stroke="{accent}" stroke-opacity="0.16" stroke-width="3"/>
      <path d="M310 470 C314 412 300 372 274 350" fill="none" stroke="{accent2}" stroke-opacity="0.10" stroke-width="3"/>
      <rect x="300" y="404" width="30" height="16" rx="3" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.6"/>
      <path d="M306 412 h18" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.4"/>

      <!-- neck -->
      <path d="M202 288 h56 v44 c0 13 -13 20 -28 20 c-15 0 -28 -7 -28 -20 Z" fill="#dcb9a6"/>
      <path d="M202 288 h56 v18 c-18 13 -38 13 -56 0 Z" fill="#c39c89" opacity="0.9"/>

      {backhair}

      <!-- face: longer, angular jaw -->
      <path d="M164 204 C164 160 194 138 230 138 C266 138 296 160 296 204
               C296 244 287 278 270 300 L251 320 C243 328 236 332 230 332
               C224 332 217 328 209 320 L190 300 C173 278 164 244 164 204 Z" fill="url(#skin)"/>
      <path d="M230 332 C217 326 207 316 197 300 C187 284 178 260 174 238
               C178 270 193 298 213 312 C219 316 225 319 230 320
               C235 319 241 316 247 312 C267 298 282 270 286 238
               C282 260 273 284 263 300 C253 316 243 326 230 332 Z" fill="#c9a292" opacity="0.35"/>
      <path d="M230 306 v14" stroke="#c9a292" stroke-width="1.6" opacity="0.5"/>
      <ellipse cx="164" cy="234" rx="8" ry="13" fill="#e5c1ad"/>
      <ellipse cx="296" cy="234" rx="8" ry="13" fill="#d8b39f"/>

      <!-- eyes: narrow, heavy upper lid, iris touching the lid (cool male read) -->
      <g>
        <path d="M183 237 C188 227 212 226 220 233 C213 245 190 247 183 237 Z" fill="#eef5fb"/>
        <path d="M277 237 C272 227 248 226 240 233 C247 245 270 247 277 237 Z" fill="#eef5fb"/>
        <circle cx="203" cy="234" r="10.4" fill="url(#iris)"/>
        <circle cx="257" cy="234" r="10.4" fill="url(#iris)"/>
        <circle cx="203" cy="235" r="4.6" fill="#050f16"/>
        <circle cx="257" cy="235" r="4.6" fill="#050f16"/>
        <circle cx="207" cy="229.5" r="3.2" fill="#ffffff" opacity="0.95"/>
        <circle cx="261" cy="229.5" r="3.2" fill="#ffffff" opacity="0.95"/>
        <circle cx="199" cy="239" r="1.5" fill="{iris3}" opacity="0.75"/>
        <circle cx="253" cy="239" r="1.5" fill="{iris3}" opacity="0.75"/>
        <path d="M183 237 C188 245 213 244 220 233" fill="none" stroke="{iris3}" stroke-opacity="0.35" stroke-width="1.6"/>
        <path d="M277 237 C272 245 247 244 240 233" fill="none" stroke="{iris3}" stroke-opacity="0.35" stroke-width="1.6"/>
        <!-- upper lid + outer flick -->
        <path d="M181 236 C187 226 213 224 221 232" fill="none" stroke="#0e121a" stroke-width="5.2" stroke-linecap="round"/>
        <path d="M279 236 C273 226 247 224 239 232" fill="none" stroke="#0e121a" stroke-width="5.2" stroke-linecap="round"/>
        <path d="M181 236 l-9 -2.5" stroke="#0e121a" stroke-width="3" stroke-linecap="round"/>
        <path d="M279 236 l9 -2.5" stroke="#0e121a" stroke-width="3" stroke-linecap="round"/>
        <!-- straight low brows -->
        <path d="M182 219 C192 215 205 216 213 220" fill="none" stroke="#262f3d" stroke-width="3" stroke-linecap="round"/>
        <path d="M247 220 C255 216 268 215 278 219" fill="none" stroke="#262f3d" stroke-width="3" stroke-linecap="round"/>
      </g>

      <!-- nose · mouth (flat, cool) -->
      <path d="M232 260 l-5 9 h7" fill="none" stroke="#c08f7c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M222 287 C228 290 234 290 239 286" fill="none" stroke="#8e5a4c" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M229 291 C230 292.5 232 292.5 233 291" fill="none" stroke="#8e5a4c" stroke-width="1.6" stroke-linecap="round"/>

      {fronthair}

      <!-- ear piece (single, subtle) -->
      <rect x="292" y="226" width="22" height="34" rx="10" fill="#131924" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.8"/>
      <circle cx="303" cy="243" r="4" fill="none" stroke="{accent}" stroke-width="1.6" stroke-opacity="0.8"/>
    </g>

    <rect width="460" height="460" fill="url(#vig)"/>
  </g>

  <circle cx="230" cy="230" r="227" fill="none" stroke="#1e2634" stroke-width="2"/>
</svg>
"""

HAIR_BACK = """      <path d="M152 234 C140 150 182 90 230 90 C278 90 320 150 308 234
               C306 266 298 288 290 300 C288 270 284 250 280 236
               C254 256 206 256 180 236 C176 250 172 270 170 300
               C162 288 154 266 152 234 Z" fill="url(#hairBack)"/>"""

# skull cap + asymmetric swept fringe; forehead stays open on the left
FRINGE = """      <path d="M152 234 C140 148 182 88 230 88 C278 88 320 148 308 234
               C303 210 299 196 295 188
               C288 205 276 214 264 217
               C253 197 240 183 227 176
               C216 192 201 202 187 205
               C179 198 172 191 166 188
               C160 200 155 216 152 234 Z" fill="url(#hair)"/>
      <path d="M227 176 C218 196 203 210 186 214 C194 198 200 186 204 174 Z" fill="url(#hair)"/>
      <path d="M264 217 C254 201 242 187 230 179 C238 197 246 209 254 217 Z" fill="url(#hair)"/>
      <path d="M186 205 C204 199 220 199 236 203 C252 207 266 212 276 218" fill="none" stroke="{hair1}" stroke-width="2" opacity="0.6"/>
      <path d="M164 184 C174 158 194 134 216 122" fill="none" stroke="{accent}" stroke-width="2.6" stroke-opacity="0.42" stroke-linecap="round"/>
      <path d="M152 226 C146 254 148 280 156 300 C160 282 164 262 166 246 Z" fill="url(#hair)"/>
      <path d="M308 224 C314 252 312 278 304 298 C300 280 296 260 294 244 Z" fill="url(#hair)"/>
      <path d="M222 104 C232 92 246 88 258 92" fill="none" stroke="url(#hair)" stroke-width="7" stroke-linecap="round"/>"""

RAIN = """<text x="26" y="140">0x2f</text><text x="400" y="186">11</text>
      <text x="40" y="324">10</text><text x="394" y="346">01</text>
      <text x="56" y="80">np</text><text x="384" y="96">kv</text>"""

VARIANTS = {
    "m-ice": dict(
        accent="#8fc9ff", accent2="#6ee7ff",
        bg1="#0a1626", bg2="#060b14", bg3="#03050a", gridc="#182c46",
        hair1="#3c4d68", hair2="#232d40", hair3="#121722",
        iris1="#0d2a44", iris2="#2f7fb8", iris3="#a8e2ff",
        coat1="#151d2b", coat2="#0a0e16"),
    "m-graphite": dict(
        accent="#b7c4d2", accent2="#8fc9ff",
        bg1="#0d0e11", bg2="#08090b", bg3="#040506", gridc="#22262c",
        hair1="#43474f", hair2="#262a31", hair3="#13161b",
        iris1="#1a2129", iris2="#5d7285", iris3="#c8d8e4",
        coat1="#191b1f", coat2="#0b0d10"),
    "m-teal": dict(
        accent="#7fe3d4", accent2="#9ff0ff",
        bg1="#06161a", bg2="#040c0e", bg3="#020607", gridc="#163036",
        hair1="#37514f", hair2="#1f302f", hair3="#101a1a",
        iris1="#0a3230", iris2="#2b9c92", iris3="#a9f5ea",
        coat1="#121d1d", coat2="#080f10"),
}

for name, cfg in VARIANTS.items():
    svg = BASE
    for k, v in cfg.items():
        svg = svg.replace("{" + k + "}", v)
    svg = svg.replace("{rain}", RAIN)
    svg = svg.replace("{backhair}", HAIR_BACK).replace("{fronthair}", FRINGE)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print("wrote", name + ".svg")
