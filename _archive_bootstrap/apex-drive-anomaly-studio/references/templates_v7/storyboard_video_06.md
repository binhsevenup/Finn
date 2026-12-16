# EP_06 — Video prompts from storyboard sheets (v7.2 template)

001 |
{
  "duration": "10 seconds",
  "references": " @001sb @char_mara @char_teo @env_06_ridge @props_ep06_grid",
  "kb_trace": "KB re-read: kb_06.md lines 0003–0006 | kb location: env_06_ridge cell 4",
  "offscreen_entities": [],
  "storyboard_panels": 4,
  "reference_use": "001sb.png is the storyboard sheet for this clip: follow its four panels for composition, staging and timing only; never render panel borders, captions, gutters or a grid. Mara, Teo, ridge and prop references lock identity, wardrobe, architecture and materials.",
  "camera": {"framing": "low oblique close shots beside the granite crack", "movement": "slow push toward the bolt, then a gentle tilt down the rope", "lens": "28mm, 65mm, 35mm", "true_background": "cloud sea and snow patches below the ridge"},
  "subjects_and_staging": {"cast_positions": "Mara kneels high on Screen-Left at the crack; Teo climbs three metres lower on Screen-Right on the diagonal.", "opening_frame": "At 0s, matching panel 01 of the sheet: Mara's hammer is raised over the bolt head while Teo feeds rope from below."},
  "shots": [
    {"start": 0, "end": 3, "framing": "28mm low oblique", "action": "Mara strikes the bolt twice; the head sinks flush with the granite.", "transition_out": "Straight cut.", "readable_characters": ["char_mara", "char_teo"], "background_only": [], "storyboard_panel": 1, "viewer_purpose": "show the anchor is being built and where both climbers are", "set_zone_note": "env_06_ridge cell 4 (row 2, column 1)"},
    {"start": 3, "end": 5, "framing": "65mm close-up on the hanger", "action": "Mara snaps the rope through the hanger; focus racks from the gate to her eyes.", "transition_out": "Straight cut.", "readable_characters": ["char_mara"], "background_only": ["char_teo"], "storyboard_panel": 2, "viewer_purpose": "make the rope clip readable", "set_zone_note": "env_06_ridge cell 4 (row 2, column 1)"},
    {"start": 5, "end": 10, "framing": "35mm medium from below the anchor, widening slightly", "action": "Teo hauls slack upward; Mara leans back with full weight and the rope pulls taut as Teo climbs two steps higher.", "transition_out": "end of clip", "readable_characters": ["char_mara", "char_teo"], "background_only": [], "storyboard_panel": [3, 4], "viewer_purpose": "prove the anchor holds before the slip in clip 002", "set_zone_note": "env_06_ridge cell 4 (row 2, column 1)"}
  ],
  "lighting_lock": "Low 5800K sun from upper-left, long shadows to lower-right, no flicker.",
  "dialogue": {"speech": "No spoken words", "lip_sync": "No lip movement from Mara or Teo."},
  "audio": {"on_set_sound": "Steel ringing on steel, wind across the ridge, rope zipping through the hanger."},
  "end_frame": "At 10s, matching panel 04 of the sheet: Mara hangs back on the taut rope while Teo looks up at her from two steps closer.",
  "negative_prompt": "panel borders, captions, storyboard grid, split screen, lineup, frontal ensemble portrait, reference-sheet pose, wipes, dissolves, tripod, camera rig, film crew, morphing between shots, plastic skin, text overlays, watermark",
  "render_lock": "Photorealistic live-action, 16:9, natural skin and material textures.",
  "timed_beats": [
    {"start": 0, "end": 2, "action": "Mara swings the hammer down; the bolt head bites into the crack.", "storyboard_panel": 1},
    {"start": 2, "end": 4, "action": "A second strike drives the bolt flush; Mara pushes the rope toward the hanger gate.", "storyboard_panel": 2},
    {"start": 4, "end": 6, "action": "The gate clicks shut; Teo hauls slack and the rope slides through the hanger.", "storyboard_panel": 3},
    {"start": 6, "end": 8, "action": "Mara sits back on the rope; it snaps taut down the slab.", "storyboard_panel": 4},
    {"start": 8, "end": 10, "action": "Teo steps up the slab and lifts his face toward Mara.", "storyboard_panel": 4}
  ]
}

002 |
{
  "duration": "10 seconds",
  "references": " @002sb @001end @char_mara @char_teo @env_06_ridge",
  "kb_trace": "KB re-read: kb_06.md lines 0007–0009 | kb location: env_06_ridge cell 7",
  "offscreen_entities": [],
  "storyboard_panels": 5,
  "reference_use": "002sb.png is the storyboard sheet for this clip (composition and timing only — no panel borders, captions or grid). 001end.png is the true final frame of clip 001 and sets the opening continuity. Character and ridge references lock identity and architecture.",
  "camera": {"framing": "boot-level oblique, then medium and high oblique", "movement": "fast low tracking with the skid, then static", "lens": "24mm, 50mm, 40mm", "true_background": "steep grit gully and the ridge crest above"},
  "subjects_and_staging": {"cast_positions": "Teo low in the foreground on Screen-Right; Mara high in the background on Screen-Left with the rope across her hip.", "opening_frame": "At 0s, matching 001end.png and panel 01: Teo's left boot starts to skid on loose grit."},
  "shots": [
    {"start": 0, "end": 3, "framing": "24mm low oblique at boot level", "action": "Teo's boot skids; grit sprays downhill past the lens.", "transition_out": "Straight cut.", "readable_characters": ["char_teo"], "background_only": ["char_mara"], "storyboard_panel": [1, 2], "viewer_purpose": "the danger: loose grit under Teo's boot", "set_zone_note": "env_06_ridge cell 7 (row 3, column 1)"},
    {"start": 3, "end": 6, "framing": "50mm oblique medium", "action": "Mara drops her hips and locks the rope across her waist; her heels plough the grit.", "transition_out": "Straight cut.", "readable_characters": ["char_mara"], "background_only": [], "storyboard_panel": 3, "viewer_purpose": "Mara reacts because she feels the rope jerk", "set_zone_note": "env_06_ridge cell 7 (row 3, column 1)"},
    {"start": 6, "end": 10, "framing": "40mm high oblique over Mara's boots", "action": "Teo stops on the taut rope, palm flat on the granite, and looks up the line.", "transition_out": "end of clip", "readable_characters": ["char_teo", "char_mara"], "background_only": [], "storyboard_panel": [4, 5], "viewer_purpose": "consequence: Teo is safe, dust and a scrape remain", "set_zone_note": "env_06_ridge cell 7 (row 3, column 1)"}
  ],
  "lighting_lock": "Low 5800K sun from upper-left; the gully floor sits half a stop darker, no flicker.",
  "dialogue": {"speech": "Mara: \"Hold the rope!\"", "lip_sync": "Mara's mouth articulates the line at t=3.4s, then locks closed for the rest of the clip; Teo's mouth stays closed."},
  "audio": {"on_set_sound": "Grit hiss under the boot, rope creak, Mara's sharp call, wind gust."},
  "end_frame": "At 10s, matching panel 05 of the sheet: Teo is stopped against the granite with the rope taut above him, grit dust on his left sleeve.",
  "negative_prompt": "panel borders, captions, storyboard grid, split screen, lineup, frontal ensemble portrait, reference-sheet pose, wipes, dissolves, tripod, camera rig, film crew, morphing between shots, plastic skin, text overlays, watermark",
  "render_lock": "Photorealistic live-action, 16:9, natural skin and material textures.",
  "timed_beats": [
    {"start": 0, "end": 2, "action": "Teo's left boot slides off a grit ledge; pebbles spray downhill.", "storyboard_panel": 1},
    {"start": 2, "end": 4, "action": "Mara's rope hand snaps closed as the line jerks toward the gully.", "storyboard_panel": 2},
    {"start": 4, "end": 6, "action": "Mara digs both heels into the grit and drags to a stop.", "storyboard_panel": 3},
    {"start": 6, "end": 8, "action": "Teo slams his left palm onto the granite and catches his weight.", "storyboard_panel": 4},
    {"start": 8, "end": 10, "action": "Teo lifts his face up the taut line toward Mara.", "storyboard_panel": 5}
  ]
}
