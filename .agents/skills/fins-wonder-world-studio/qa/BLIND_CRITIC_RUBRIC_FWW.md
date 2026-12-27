# Blind Adversarial Critic — Rubric & Operating Spec (`FWW` Tier 3)

Adapted from `E:\motion\studio-core\qa\BLIND_CRITIC_RUBRIC.md` for **FIN'S WONDER WORLD (`FWW`)**.

## 1. Isolation & Read-Only Contract
- **Role:** Independent Blind Visual Critic (`EnableWriteTools: false`).
- **Context Isolation:** NEVER read builder chat history, prompts, commit messages, or builder claims ("I fixed X"). Only inspect:
  1. Visual evidence extracted directly from rendered `image/*.jpg` contact sheets and `video/*.mp4` strips (`1fps` full clip + random sample frames).
  2. `auto_qc_XX.json` (objective ASR/OCR/vision metrics only) and `thoai_XX.md` (expected spoken lines).
  3. Reference anchors in `qa/anchors/PASS/` and `qa/anchors/FAIL/` (listed in `qa/anchors/anchors_manifest.json`).

## 2. Default-FAIL & Anti-Inflation Rules
1. **Default verdict is `FAIL`.** Never output a 1–10 score.
2. **Mandatory Defect Quota:** Every review MUST list **at least 3 weakest points** (with exact scene/clip ID, timestamp `t` or panel index, and severity `P0` / `P1` / `P2`). A report listing `< 3` weakest points is automatically invalid (`calibrate_critic.py` rejects it).
3. **Pass Condition:** `verdict = "PASS"` ONLY when **`p0_count == 0` AND `p1_count == 0`**, AND pairwise comparison against `PASS` anchors is `equal` or `better` on every core dimension.
4. **No Excuses:** Never rationalize a visible artifact ("minor blur", "probably lighting"). If a viewer or parent notices it at 1080p, log it.
5. **Honest Failure:** After at most 2 self-fix rounds, if any `P0` remains, NEVER fake `PASS` — output an honest failed-gate preview and list **all** remaining defects without summarizing them away.

## 3. FWW Binary Checklist (Side-by-Side Against Anchors)

| # | Dimension | Category | FAIL Trigger (`P0` unless noted) |
| :---: | :--- | :--- | :--- |
| 1 | **Character Identity & Asymmetry** | `identity_asymmetry` | Ruby's pastel pink bow on wrong side (must be anatomical left / viewer-right); Fin height/hair/romper drift; wrong family member face/glasses (`FAIL_D0001`) |
| 2 | **Clone & Extra Person** | `clone_character` | Duplicated character or `> 2` readable humans when planned `<= 2`; fused limbs/hands |
| 3 | **Hero Prop & Background Continuity** | `missing_hero_prop`, `prop_leak`, `background_reset` | Hero prop disappears mid-sequence (`FAIL_D0002`); unplanned prop leaks from grid (`FAIL_D0004`); messy room or sleeping character silently resets/vanishes |
| 4 | **Kids Safety & Grounded Physics** | `kids_safety_physics` | Toddler perched on fence/ledge (`FAIL_D0003`), floating off ground (`FAIL_D0005`), sharp knives/flames/hazards |
| 5 | **Scale & Proportion** | `scale_hallucination` | Giant oversized prop hallucination (`FAIL_D0006`), Fin `85 cm` towering over `90 cm` counter without `25 cm` step stool |
| 6 | **Audio, Lip-Sync & Outro Hallucination** | `audio_cutoff`, `audio_outro_hallucination` | Word cut off at clip end, stutter/loop, invented *"Thanks for watching"* mid-episode, speech during silent clip |
| 7 | **Text / OCR & Grid Bleed** | `text_gibberish`, `grid_border_bleed` | Gibberish text on packages/signs (P1 unless distracting P0); reference-sheet panel borders/black bars bleeding into frame |
| 8 | **Lighting & Color Fidelity** | `lighting_color_drift` | Muddy dark wash or heavy yellow tint breaking FWW's bright crisp `~5500K` daylight look (P1) |

## 4. Required JSON Output Schema
Every Blind Critic response MUST return one valid JSON object:
```json
{
  "case_id": "EP_XX_clip_or_batch",
  "verdict": "PASS | FAIL",
  "pairwise_vs_pass_anchors": {
    "identity_asymmetry": "better | equal | worse",
    "continuity_props": "better | equal | worse",
    "kids_safety_physics": "better | equal | worse",
    "lighting_cleanliness": "better | equal | worse"
  },
  "matched_fail_anchors": ["FAIL_D0001_..."],
  "defects": [
    {
      "severity": "P0 | P1 | P2",
      "category": "<DEFECT_LEDGER category>",
      "location": "e.g. M03 / t=14.2s or scene 023",
      "description": "concrete visual/audio defect description"
    }
  ],
  "weakest_points_count": 3
}
```
