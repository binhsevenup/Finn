# 00 VISUAL TRUTH — EP_50 (`v7.9` Reverse Visual Truth Sync · 2026-12-28 Overhaul)

## 1. QC PASS — Objective Color, Resolution & Metric Scale Verification
- **Color Neutrality (`~5600K` Bright Midday Daylight, Zero Yellow Cast):**
  - `env_45_backyard_rocket_launch_pad.png`: `2048x1152`, `white(R-B)=-1.35`, `lum=128.8` (bright blue sky, crisp emerald grass, pure white 150 cm picket fence, `220 cm` flat pale-grey circular pad, `65 cm` pale silver-birch craft workbench, `210 cm` teal shed).
  - `env_46_cardboard_moon_landing_set.png`: `2048x1152`, `white(R-B)=+7.07`, `lum=120.0` (clean ON FIRST PASS: **ZERO mini rocket**, **ZERO corner numbers 1..9**, crisp empty coral gingham blanket, `175x240 cm` vibrant cerulean-teal starry moon board with rear wood A-frame legs, empty `240 cm` grey crater mat, `50 cm` Saturn, `45 cm` teal/yellow planet props).
  - `props_ep50_grid.png`: `2048x1152`, `white(R-B)=+6.33`, `lum=225.3` (**ZERO mini rocket**; `#1` is teal craft caddy toolbox, `#2` spare arched door panel, `#3` wide kraft cloth hinge tape + stars, `#4` wood splints + teal sandbag, `#5` 85 cm telescope, `#6/#7` planets, `#8` washable paint kit + cloth, `#9` gold stars + star cookies, `#10` visual clipboard + star flag).
  - `props_ep50_cardboard_rocket_hero.png`: `2048x1152`, `white(R-B)=+3.27`, `lum=228.2`.
  - `props_ep50_rocket_door_open_ep50.png`: `2048x1152`, `white(R-B)=+2.63`, `lum=236.4` (100% locked match with front arched door swung `90 deg` outward carrying its 2 door stars).
  - `char_fin_astronaut_ep50.png`: `2048x1152`, `white(R-B)=+4.95`, `lum=225.5` (seeded cleanly from `EP_00` `char_fin.png`: open-head snowy-white padded suit, teal shoulder/collar/cuff bands, blue & coral chest buttons, yellow gold star on upper back).
  - `props_scale_ep50.png`: `2048x1152`, `white(R-B)=+4.96`, `lum=224.1` (review-only chart; rocket-relative body landmarks verified directly on pixels: Fin `85 cm` clears `75 cm` fin top & fits inside `105 cm` door; Ruby `115 cm` clears door; Alex `130 cm` aligns with `125 cm` porthole; Emma `167 cm` clears `155 cm` cone base; Ben `180 cm` sits `10 cm` below `190 cm` coral-red nose cone tip).

## 2. Locked Immutable Specifications & Physical Anchors
- **Cast Canon:** `Fin astronaut 85 cm` (open-head suit, zero glass dome), `Ruby 115 cm` (pink bow anatomical LEFT / viewer-RIGHT), `Alex 130 cm`, `Emma 167 cm`, `Ben 180 cm`.
- **Rocket Hero (`props_ep50_cardboard_rocket_hero`):** Porcelain off-white matte cardboard (`#F3F5F8`, pale beige kraft seams), `190 cm` tall × `95 cm` body diameter × `125 cm` fin span; 3 pastel-teal tail fins (`0–75 cm`); arched hinged cutout door (`0–105 cm`); round teal-framed porthole centered at `125 cm`; 6 ascending cream stars diagonally bottom-left to top-right; coral-red cone nose (`155–190 cm`).
- **Stage Scope & Zero-Attach:** Always reference `@env_46_cardboard_moon_landing_set` directly (legacy `_clean_ep50` eliminated); `props_scale_ep50` is review-only and NEVER attached to scene prompts; off-rocket closeups (`005, 011, 013, 019, 045, 049, 052, 055–056`) omit foreground rocket hero lock to eliminate miniature rocket hallucinations.
