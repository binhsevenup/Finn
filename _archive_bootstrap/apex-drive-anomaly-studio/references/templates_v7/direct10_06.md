# EP_06 — Direct 10s video prompt (v7.0 template, no storyboard frames)

003 |
{
  "duration": "10 seconds",
  "references": " @char_mara @env_06_hut @props_ep06_grid",
  "kb_trace": "KB re-read: kb_06.md lines 0010–0012 | kb location: env_06_hut sub_2",
  "offscreen_entities": [],
  "camera": {"framing": "oblique medium through the hut doorway", "movement": "slow push in", "lens": "35mm", "true_background": "stone wall with a rope rack under a small window"},
  "subjects_and_staging": {"cast_positions": "Mara works at the bench on Screen-Left, half occluded by the door frame.", "opening_frame": "At 0s, Mara drops a coil of rope onto the bench."},
  "shots": [
    {"start": 0, "end": 5, "framing": "35mm oblique medium through the doorway", "action": "Mara uncoils the rope and runs it through her palms, checking for frays.", "transition_out": "Straight cut.", "readable_characters": ["char_mara"], "background_only": [], "environment_reference": "env_06_hut sub_2"},
    {"start": 5, "end": 10, "framing": "65mm close-up on her hands", "action": "She finds a flat spot, cuts the rope there and tapes the end.", "transition_out": "end of clip", "readable_characters": ["char_mara"], "background_only": [], "environment_reference": "env_06_hut sub_2"}
  ],
  "lighting_lock": "Warm 3200K lamp over the bench mixed with cool 6500K window light from Screen-Right.",
  "dialogue": {"speech": "No spoken words", "lip_sync": "No lip movement from Mara."},
  "audio": {"on_set_sound": "Rope rasping through gloves, knife snick, tape tearing, wind on the window."},
  "end_frame": "At 10s, Mara holds up the taped rope end under the lamp.",
  "negative_prompt": "lineup, frontal ensemble portrait, reference-sheet pose, wipes, dissolves, tripod, camera rig, film crew, morphing, plastic skin, text overlays, watermark",
  "timed_beats": [
    {"start": 0, "end": 2, "action": "Mara drops the rope coil onto the bench; dust lifts off the wood.", "environment_reference": "env_06_hut sub_2"},
    {"start": 2, "end": 4, "action": "She pulls a long loop through her gloved palms toward the lamp."},
    {"start": 4, "end": 6, "action": "Her thumb stops on a flattened section of rope."},
    {"start": 6, "end": 8, "action": "She slices through the rope just above the flat spot."},
    {"start": 8, "end": 10, "action": "She wraps tape around the cut end and lifts it under the lamp."}
  ]
}
