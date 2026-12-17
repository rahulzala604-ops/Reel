# 09 — Dadi Ki Will, Part 2 ("Tum kya karoge?" drama reel)

Part 1: `../07_dadi_ki_will` (same characters, flow, music). Length 70.9 s.
Voice: ElevenLabs Ayush M (`RksrIE201pKUKd36QYDn`), eleven_v4, Devanagari lines with tags.
ElevenLabs flow: w17yheXdbe2cZ0axXo4o (character sheets from Part 1 as references).

## Story (the reveal)
The envelope photo shows Dadi left at an old-age-home gate 9 years ago, her three sons
walking away. Teen milkman Raghav searched for her, found her and walked her home.
Her letter: "Jis din mere bete mujhe chhod gaye, us din mera ek hi beta bacha... Raghav."
The will is video-recorded, so it holds in court. The sons stand in shame. Raghav turns
the haveli into "Kamla Dadi Ghar", a home for elders whose families left them.
Ending: A/B choice, "Comment mein batao" (no vote results claimed).

## Shots
| # | Image | Narration (captions) |
|---|---|---|
| 1 | p2_01_old_photo + tag PART 2 | Lifafe wali photo mein Dadi thi... ek old age home ke gate par. |
| 2 | p2_01_old_photo, crop on sons | Aur unhe wahan chhod kar jaate hue... unke teeno bete. |
| 3 | p2_02_oldage_home + tag 9 SAAL PEHLE | Nau saal pehle, beton ne Dadi ko teerth yatra ke bahane wahan chhod diya tha... |
| 4 | 07/02_sons_glare | ...aur haveli bechne ke kaagaz taiyaar karne lage. |
| 5 | p2_03_raghav_finds | Tab ek doodhwala ladka roz unhe dhoondhta raha... aur ek din wahan pahunch gaya. |
| 6 | p2_04_walk_home | Tum unka haath pakad ke... unhe ghar wapas le aaye. |
| 7 | p2_09_letter (story_overlay letter, greeting "Vakeel Sahab,") | "Jis din mere bete mujhe chhod gaye, us din mera ek hi beta bacha... Raghav." |
| 8 | p2_05_lawyer_laptop | Vakeel Sahab bole... "Ye vasiyat court mein bhi nahi tootegi. Dadi ne sab record karwaya tha." |
| 9 | p2_06_sons_ashamed (3 stray floating heads removed with cv2.inpaint) | Teeno bete sar jhukaaye khade the... bade bete ki aankhon mein pehli baar aansu the. |
| 10 | p2_07_raghav_decision | Aur tumne... ek faisla kiya. |
| 11 | p2_08_haveli_home + tag KAMLA DADI GHAR | Haveli ko tumne bana diya un sab buzurgon ka ghar... jinhe unke apno ne chhod diya. |
| 12 | 07/07_photo_garland | Kyunki Dadi ne sikhaya tha... ghar deewaron se nahi, apno se banta hai. |
| 13 | p2_10_choice: A RAGHAV JAISA KARTE / B HAVELI BECH DETE | Agar tum Raghav hote... toh kya karte? Comment mein batao. |

## Cost (ElevenLabs credits)
8 images (gemini-3.1-flash-image 9:16, 1-2 sheet references): 6,045. 13 voice lines: ~451. Music reused.

## Build
Captions: silencedetect, then re-timed with faster-whisper word timestamps.
`python3 tools/assemble_reel.py projects/09_dadi_ki_will_part2/shots.json`
