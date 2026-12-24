# RE-RENDER PROMPTS CHỐNG NHÂN BẢN — `EP_31` (`6` CLIP LỖI → `7` CLIP SẠCH KHÓA KHUNG ĐẦU `@NNN:start`)

> **Chiến lược tiết kiệm credit & triệt tiêu 100% lỗi nhân bản nhân vật:**
> - **Cắt giữ Shot 1 sạch** của `043-044.mp4` (`0:00–0:04.5` = `043`) và `052-053.mp4` (`0:00–0:04.5` = `052`, chim cuckoo bật ra) → chỉ render lại riêng **`044` (`[6s]`)** và **`053` (`[6s]`)** có khóa khung đầu `@044:start`, `@053:start`.
> - **Tách `036-037` thành 2 clip đơn `036` (`[6s]`) + `037` (`[6s]`)** để mỗi cảnh 5 người đều được neo trực tiếp vào ảnh đầu `@036:start` và `@037:start` (triệt tiêu hoàn toàn lỗi đẻ 2 Alex / 2 Emma / 2 Ben khi AI tự bịa Shot 2).
> - Dùng cú pháp `"duration": "[Ns]"` theo đúng chuẩn đã khóa cho `EP_31`.

---

002-003 |
```json
{
  "scene_type": "REAL",
  "duration": "[10s]",
  "references": " @002:start @003 @char_fin @char_ruby @char_alex @env_08_sunny_craft_sunroom @props_ep31_grid",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @002:start (Shot 1) and @003 (Shot 2). STRICT CHARACTER COUNT & POSITION LOCK: exactly THREE children total (one Fin 85 cm in kelly-green frog romper, one Ruby 115 cm with pastel-pink bow on anatomical left in pink daisy pinafore, one Alex 130 cm in denim jacket over green T-Rex tee) — ZERO duplicate children, ZERO teleporting, ZERO vanishing characters. Shot 1 (0s-5s, matching @002:start): Low 65 cm angle across the round cream-mint rug; Fin stands on Screen-Left with hands behind his back nodding happily, Alex kneels at Center smiling warmly, Ruby kneels on Screen-Right gently raising her right index finger near the first pastel mini domino of prop #1 (no one walks through the dominos). Straight hard cut at t=5.0s. Shot 2 (5s-10s, matching @003): TRUE 180-degree reverse wide looking toward the open white glass French doors beneath the wooden cuckoo wall clock; Fin stands in foreground Screen-Left waving his right hand warmly toward the doorway, while Alex stands on the left side of the open doorway holding the door handle and Ruby stands beside him on the right side waving back as both step OUTWARD through the open French doors into the house (never walking inward, never cloning Alex, Ruby stays clearly visible beside Alex). Lighting: crisp ~5500K midday sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Ruby (0.4s-4.4s): \"Don't push yet! Wait for us to get the ribbon!\" | Fin (5.4s-8.3s): \"Okay, Ruby! I will wait right here!\" (Ruby speaks cleanly t=0.4s-4.4s while Fin and Alex keep lips closed; Fin speaks cleanly t=5.4s-8.3s while Ruby and Alex keep lips closed waving goodbye; >=1.5s clean tail margin). Audio: warm clear sibling cadence, soft door click, playful pizzicato beat. Negative Prompt: duplicate Alex, two Alexes, extra child, vanishing Ruby, walking through dominos, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

033 |
```json
{
  "scene_type": "SCEN_A",
  "duration": "[8s]",
  "references": " @033:start @char_fin @char_ruby @char_alex @env_08_sunny_craft_sunroom @props_ep31_grid",
  "prompt": "3D stylized animated scene [SCEN_A] anchored strictly from @033:start. STRICT CHARACTER COUNT & POSITION LOCK: exactly THREE children staying locked on their exact screen sides for the entire 8 seconds — Fin (85 cm, green frog romper) stays on Screen-Left scratching his golden curls sheepishly; Alex (130 cm, denim jacket & green T-Rex tee) stays at Center-Right grinning and leaning slightly forward; Ruby (115 cm, pink daisy pinafore & pink bow on anatomical left) stays on Far Screen-Right laughing warmly. ZERO position swapping between Ruby and Alex, ZERO morphing across each other, ZERO duplicate children. Action (0s-8s): Matching @033:start, the pastel-striped knit blanket (prop #8) has just slipped off the bouncing 70 cm pastel-coral yoga ball at center rug while chunky 6 cm colorful pit-balls (prop #4) hop gently around their ankles; Ruby laughs warmly on Far Screen-Right pointing playfully at the coral ball, Alex chuckles at Center-Right, and Fin giggles shyly on Screen-Left. Lighting: crisp ~5500K bright sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Ruby (0.6s-5.8s): \"Haha! Hiding a giant bouncy ball never works!\" (Ruby speaks clearly t=0.6s-5.8s while Alex and Fin smile/giggle with lips synced naturally; >=1.8s clean tail margin). Audio: playful rubber boing, bouncing pit-balls, warm sibling laughter. Negative Prompt: swapping positions, Ruby and Alex morphing, character teleportation, duplicate characters, extra children, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

036 |
```json
{
  "scene_type": "REAL",
  "duration": "[6s]",
  "references": " @036:start @char_fin @char_ruby @char_alex @char_emma @char_ben @env_08_sunny_craft_sunroom",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @036:start. STRICT FIVE-PERSON FAMILY LOCK: exactly FIVE distinct family members matching @036:start — ONE Emma (167 cm mom, cream cardigan, lavender top, glasses) at back-left doorway, ONE Alex (130 cm boy, denim jacket, green T-Rex tee) beside Emma, ONE Ruby (115 cm girl, pink daisy pinafore, pink bow on anatomical left) in front-center doorway, ONE Ben (180 cm dad, sage-olive polo, beard, round black glasses) at back-right holding the white French door, and ONE Fin (85 cm toddler, green frog romper) standing in foreground right facing his family beside the 125 cm Rainbow Domino Arch and 70 cm coral yoga ball on the round rug. ZERO duplicate Alex, ZERO duplicate Emma, ZERO duplicate Ben, ZERO extra people. Action (0s-6s): Stepping just inside the open white French doors beneath the wooden cuckoo wall clock, all four entering family members pause with warm wide-eyed comedic amazement admiring the rainbow domino arch and scattered 6 cm pit-balls; Alex gestures excitedly toward the arch as he speaks while everyone stays smoothly in their exact positions. Lighting: crisp ~5500K bright sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Alex (0.4s-4.4s): \"Whoa! Fin turned the sunroom into a giant pinball arch!\" (Alex speaks clearly t=0.4s-4.4s while Ben, Emma, Ruby, and Fin keep lips closed smiling warmly; >=1.5s clean tail margin). Audio: amazed warm family gasps, cheerful string pizzicato. Negative Prompt: duplicate Alex, two Alexes, duplicate Emma, duplicate Ben, six people, morphing faces, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

037 |
```json
{
  "scene_type": "REAL",
  "duration": "[6s]",
  "references": " @037:start @char_ruby @char_alex @char_ben @env_08_sunny_craft_sunroom @props_ep31_grid",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @037:start. STRICT THREE-PERSON LOCK: exactly THREE characters total matching @037:start — ONE Ruby (115 cm girl, pink daisy pinafore, pink bow on anatomical left) standing at Center beside the 125 cm Rainbow Domino Arch pointing up toward the yellow bow bell, ONE Ben (180 cm dad, sage-olive polo, beard, round black glasses) standing tall at Center-Right adjusting his glasses with a warm amused smile, and ONE Alex (130 cm boy, denim jacket, green T-Rex tee) standing on Screen-Right nodding impressed. ZERO Emma, ZERO Fin, ZERO duplicate Ben, ZERO morphing or spawning extra people. Action (0s-6s): Ruby looks from the tiny dominoes up to the towering rainbow arch framing the 70 cm coral yoga ball and gestures playfully as she speaks; Ben chuckles warmly tapping his glasses frame; Alex smiles admiring the arch. Lighting: crisp ~5500K midday sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Ruby (0.4s-4.5s): \"Wait... did our tiny domino reach the giant yoga ball?\" (Ruby speaks clearly t=0.4s-4.5s while Ben and Alex keep lips closed smiling warmly; >=1.4s clean tail margin). Audio: warm family chuckles, gentle amused xylophone chime. Negative Prompt: duplicate Ben, duplicate Emma, extra characters, morphing people, angry faces, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

044 |
```json
{
  "scene_type": "REAL",
  "duration": "[6s]",
  "references": " @044:start @char_fin @char_ruby @char_alex @char_emma @char_ben @env_08_sunny_craft_sunroom",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @044:start. STRICT FIVE-PERSON FAMILY LOCK: exactly FIVE distinct family members matching @044:start left-to-right — ONE Fin (85 cm toddler, green frog romper) crouching at Screen-Left beside the start of the spotless S-curve \"MUSIC CHAIN\" track, ONE Alex (130 cm, denim jacket) crouching beside Fin, ONE Ruby (115 cm, pink daisy pinafore, pink bow on anatomical left) kneeling at Center, ONE Emma (167 cm, cream cardigan, glasses) kneeling at Center-Right, and ONE Ben (180 cm, sage-olive polo, beard, round black glasses) kneeling on Screen-Right. ZERO duplicate Fin, ZERO second toddler spawning beside Ben, ZERO six people. Action (0s-6s): In the spotless sunlit craft sunroom, Ben smiles proudly and gestures warmly with his right hand toward Fin at the start of the \"MUSIC CHAIN\" track while Emma, Ruby, and Alex nod eagerly and Fin beams with pride staying firmly on Screen-Left. Lighting: crisp ~5500K bright sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Ben (0.4s-4.3s): \"Five stations ready! Fin, you have the honor!\" (Ben speaks clearly t=0.4s-4.3s while Fin, Alex, Ruby, and Emma keep lips closed smiling eagerly; >=1.5s clean tail margin). Audio: excited hushed drumroll anticipation, warm dad baritone. Negative Prompt: duplicate Fin, two Fins, second toddler, six people, spawning characters, misspelled banner text, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

053 |
```json
{
  "scene_type": "REAL",
  "duration": "[6s]",
  "references": " @053:start @char_fin @char_ruby @char_alex @char_emma @char_ben @env_08_sunny_craft_sunroom",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @053:start. STRICT FIVE-PERSON FAMILY LOCK: exactly FIVE distinct family members matching @053:start left-to-right — ONE Alex (130 cm, denim jacket) on Screen-Left pointing up laughing toward the wooden cuckoo bird wall clock, ONE Ruby (115 cm, pink daisy pinafore, pink bow on anatomical left) at Center-Left clapping and laughing, ONE Emma (167 cm, cream cardigan, lavender top, glasses) standing ONCE at Center-Right laughing warmly, and ONE Ben (180 cm, sage-olive polo, beard, round black glasses) on Screen-Right happily carrying ONE Fin (85 cm, green frog romper) safely seated on Ben's shoulders. ZERO duplicate Emma, ZERO two Emmas flanking Ben, ZERO six people. Action (0s-6s): Beneath the open wooden cuckoo bird wall clock with its tiny white bird on the right wall, Fin claps both small hands joyfully atop Ben's shoulders laughing as he speaks while Ben, Emma, Ruby, and Alex burst into warm infectious family laughter staying steadily in their exact positions. Lighting: crisp ~5500K bright sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Fin (0.5s-4.3s): \"Haha! One more bell! Cuckoo, ding!\" (Fin speaks clearly t=0.5s-4.3s while Ben, Emma, Ruby, and Alex laugh warmly; >=1.5s clean tail margin). Audio: joyful warm family laughter, cute cuckoo-ding chime, bright final xylophone note. Negative Prompt: duplicate Emma, two Emmas, duplicate Fin, six people, morphing characters, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```

054 |
```json
{
  "scene_type": "REAL",
  "duration": "[8s]",
  "references": " @054:start @char_fin @char_ruby @char_alex @char_emma @char_ben @env_08_sunny_craft_sunroom",
  "prompt": "3D stylized animated scene [REAL] anchored strictly from @054:start. STRICT FIVE-PERSON FAMILY LOCK: exactly FIVE distinct family members staying rock-steady in their exact @054:start positions for all 8 seconds — ONE Ruby (115 cm, pink daisy pinafore, pink bow on anatomical left) at Center-Left, ONE Alex (130 cm, denim jacket) beside Ruby, ONE Fin (85 cm, green frog romper) standing ONCE front-center right in front of Alex and Emma, ONE Emma (167 cm, cream cardigan, glasses) behind Fin at Center-Right, and ONE Ben (180 cm, sage-olive polo, beard, round black glasses) on Screen-Right. ABSOLUTELY ZERO duplicate Fin, ZERO second toddler popping in front of Emma, ZERO vanishing or spawning people. Action (0s-8s): Standing warmly together behind the spotless S-curve \"MUSIC CHAIN\" track on the round cream-mint rug in the sunlit craft sunroom, all five family members wave their hands cheerfully toward the camera with big radiant smiles from 0s to 8s. Lighting: crisp ~5500K radiant midday sunroom daylight, zero yellow cast. Dialogue & Lip-Sync: Ben & Fin (0.6s-6.0s): \"See you next time! Let's learn English together!\" (Ben and Fin speak warmly in friendly unison t=0.6s-6.0s while Ruby, Alex, and Emma keep lips closed smiling and waving; >=1.8s clean tail margin). Audio: upbeat warm acoustic guitar outro chord fading cleanly. Negative Prompt: duplicate Fin, two Fins, spawning toddler, disappearing child, six people, misspelled banner text, photorealistic human, 2D anime, text overlays, subtitles, watermark."
}
```
