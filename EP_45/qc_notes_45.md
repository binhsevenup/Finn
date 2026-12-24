# EP_45 — QC & Post-Production Notes (v7.9-FWW)

- **Episode:** `EP_45` — *Fin Jammed the Ice Cream Lever! A GIANT 150cm Ice Cream Tower Almost Fell!*
- **Status:** **`15/15 USABLE_CLEAN` (`100% PASS`)** — Zero defective clips, **14/14 pixel-chained seams (`M_k_end.png -> M_{k+1}`)**.
- **Total Runtime:** **`310.79s`** (`5m 10s`), `1280x720 @ 24fps`, `16:9`.
- **Post-Production Applied:** Lossless video (`-c:v copy` preserving 100% exact seam frames) + broadcast `-16 LUFS` `loudnorm` (`TP=-1.5`, `LRA=11`) + `0.03s` micro audio fade-in/out; raw pre-post backups archived in `EP_45/archive/pre_post/`.
- **Continuity & Visual Truth Locks Verified:**
  - Fin (`85 cm`, golden-blonde curls, green frog romper), Ruby (`115 cm`, pink bow on anatomical LEFT / viewer-right), Alex (`130 cm`), Emma (`167 cm`), Ben (`180 cm`).
  - Giant `150 cm` soft-serve 4-layer order locked bottom-to-top: **Pink Strawberry -> Sunny Vanilla -> Fresh Mint-Aqua -> Blueberry-Lavender** (ZERO sprinkles on tower; sprinkles appear only in `M12` Sundae Party).
  - Physical layer reduction verified (`M11 -> M12`: after lavender peak scooped into Ruby's bowl, Ben holds 3 remaining layers!).
  - `M15` `FLAGGED_WARN` (`ocr: ['ICE CREAM']`) confirmed benign diegetic stand roof sign.

| Clip | Duration | Size | Seam Anchor | Verdict | Whisper ASR Transcript |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `M01.mp4` | `22.04s` | `6178 KB` | Opening | **`USABLE_CLEAN`** | Whoa, push it down. Oh, up, up, up. Uh-oh, it is so tall. Whoa, hold it straight, Finn. fun! |
| `M02.mp4` | `22.00s` | `10921 KB` | `← M01_end.png` | **`USABLE_CLEAN`** | Finn, I asked for one ice cream. It is a super tall ice cream. Oh no, it is going to melt. Let's balance it to the shade. See ya. |
| `M03.mp4` | `22.00s` | `10300 KB` | `← M02_end.png` | **`USABLE_CLEAN`** | Careful, Daddy. Balance, balance. Whoa, steady. Easy now. Left, right. Hold it carefully. Hey, look at that silly bird. |
| `M04.mp4` | `22.04s` | `5746 KB` | `← M03_end.png` | **`USABLE_CLEAN`** | Duck low. Watch the top. Shoo bird, not your ice cream. I got us a sunny spot. Hey, is that a rainbow cloud? Come on, come on, come on, come on. |
| `M05.mp4` | `22.04s` | `6493 KB` | `← M04_end.png` | **`USABLE_CLEAN`** | Hold it straight! It is tall! It is going to fall! Gotta drip! Keep going, Dad! Over here! Come to the shade! |
| `M06.mp4` | `22.00s` | `6284 KB` | `← M05_end.png` | **`USABLE_CLEAN`** | No peeking sneaky seagulls? Look over there, silly birds. Hurry, it is going to melt. My arms are shaking. Big rest. Ah! Ah! |
| `M07.mp4` | `20.00s` | `4859 KB` | `← M06_end.png` | **`USABLE_CLEAN`** | Whoa, so tall and wobbly! Wait, is that one ice cream? Look, a cozy cone holder! |
| `M08.mp4` | `20.00s` | `5674 KB` | `← M07_end.png` | **`USABLE_CLEAN`** | One second, need big towels. Finn, that hole is for the umbrella. Trust me, hold it straight. |
| `M09.mp4` | `12.00s` | `3308 KB` | `← M08_end.png` | **`USABLE_CLEAN`** | Okay, let go slowly. Whoa, wait, stop spinning. Ha! Ha! |
| `M10.mp4` | `22.00s` | `5223 KB` | `← M09_end.png` | **`USABLE_CLEAN`** | Ha ha ha, strawberry on your nose! It is melting fast in the sun! Team, stop balancing. Time to scoop. Four big bowls ready! Over here! |
| `M11.mp4` | `16.62s` | `4299 KB` | `← M10_end.png` | **`USABLE_CLEAN`** | Whoa! Big tilt! Watch out! Hold it straight! Do not fall! Got it! Safe, Scoop! |
| `M12.mp4` | `22.00s` | `6064 KB` | `← M11_end.png` | **`USABLE_CLEAN`** | So cool, my bowl is full. Now I can balance it. One big scoop for you, Finn. We saved the giant ice cream. hahaha |
| `M13.mp4` | `22.00s` | `10579 KB` | `← M12_end.png` | **`USABLE_CLEAN`** | Rainbow Sunday party time. All clean, sweet helper. Sharing beats one giant cone. Mmm, sweet rainbow ice cream. I'll see you next time. Hehehe. |
| `M14.mp4` | `22.00s` | `5504 KB` | `← M13_end.png` | **`USABLE_CLEAN`** | Great teamwork, everyone. Nice and tidy, Finn. Haha, bye-bye, silly seagull. Slow down and hold it straight. Thanks for watching! |
| `M15.mp4` | `22.04s` | `5244 KB` | `← M14_end.png` | **`USABLE_CLEAN`** | Look, Daddy, a little one. Uh-oh, not again. Now we match, Captain. Bye-bye. Hold it carefully. See you next time. |
