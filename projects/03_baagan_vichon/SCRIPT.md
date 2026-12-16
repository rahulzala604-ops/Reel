# 03 — Baagan Vichon (couple lyric reel)

Song: "Baagan Vichon" (same audio as the user's reference video, first 39.5 s, fade-out).
Format: 9:16, 1080x1920, 39.5 s, lyric captions (karaoke pop) from cues.txt.

## Characters (from the user's two images, clothes changed)
- Ladka: round friendly face, short black hair, trimmed beard; rust-brown shirt, cream trousers, silver watch, brown loafers (no logo).
- Ladki: soft round face, long wavy black hair, no bindi, silver jhumkas; maroon floral kurta + dupatta.
- Reference used for every shot: images/00_character_sheet_text_only.png (ElevenLabs flow "Baagan Vichon - Couple Reel").
  The user's own photos stay in characters/ (git-ignored, never pushed).

## Shots (gemini-3.1-flash-image, 9:16, 1 take each, ~315 credits)
| # | time | scene | lyric |
|---|---|---|---|
| 01 | 0-3 | rose garden, he plucks a rose | Baagan Vichon / Mai Te Tode |
| 02 | 3-6 | offers the rose under a rose arch | Tere Layee Gulab Ve |
| 03 | 6-8 | she at the haveli window, blushing | Mai Te Bas |
| 04 | 8-11 | he bows below her window | Kehnda Rehnda Aap Janab Ve |
| 05 | 11-14 | rooftop, stars | Tu Te Tareyan Toh Vi Sona Hai |
| 06 | 14-17 | lamp-lit street, he looks back | Tere Varga Koi Na Hona Hai |
| 07 | 17-20 | he peeks over a book | Tu Te Tareyan... |
| 08 | 20-23 | under a street lamp, drizzle | Tere Varga Koi... |
| 09 | 23-27 | her eyes through roses, paper heart | Jina Aunda Si / Mainu Pyaar Karna Ji |
| 10 | 27-29 | jhumka close-up | Mai Te Tere Naal Kar Laiya |
| 11 | 29-32 | she follows his footprints in petals | Haaye Mai Toh Chum Lavan Un Rawaan Nu |
| 12 | 32-35 | hand in hand, mustard field at dusk | Jithon Ek Vaari Kadi Langya Tu |
| 13 | 35-39.5 | full moon ending | Gallan Do Hi Ni Hor Koi Vi Ni |

09 and 10 came with a blank band at the bottom: *_crop.png are the cropped versions.
02 was redone (02_rose_offer_v2.png) because the first take had an inset panel.

Build: `python3 tools/assemble_reel.py projects/03_baagan_vichon/shots.json`
