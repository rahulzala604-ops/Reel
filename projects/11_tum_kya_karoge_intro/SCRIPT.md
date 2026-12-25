# 11 — "Tum kya karoge?" series intro (7.2 s, 9:16)

Reusable opener for the "Tum kya karoge?" drama reels (07-10 and later parts).
Made in code with the bang-motion skill (HTML + GSAP): no stills, no ElevenLabs credits.

| Time (s) | Picture | On-screen text |
|---|---|---|
| 0-1.4 | sealed envelope slams down on maroon velvet | Ek band lifafa |
| 1.4-2.2 | close-up on the red wax seal, it cracks and breaks | |
| 2.2-3.1 | envelope opens, letter slides out | Ek sach |
| 3.1-4.5 | camera goes into the letter, handwriting appears | Ab faisla tumhara |
| 4.5-5.5 | letter tears in two, marigold title behind it | Tum kya karoge? |
| 5.5-7.2 | halves become choice cards, stamped in turn | A / B |

- `index.html`: the animation, opens with a double click. R = restart, Space = pause,
  `?debug=1` = scrub bar. All text and timing are inside it. Fonts (Rozha One, Kalam; OFL) and GSAP are embedded.
- `audio/sfx.wav`: synthesized sound effects + low bed (no third-party audio).
- `final/tum_kya_karoge_intro.mp4`: 1080x1920, 30 fps, rendered at 120 fps and blended for motion blur (git-ignored).
