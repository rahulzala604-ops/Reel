# 10 — Papa Ka Message, Part 2 ("Tum kya karoge?" drama reel)

Part 1: `../08_papa_ka_message` (same characters, flow, music). Length 67.0 s.
Voice: ElevenLabs Ayush M (`RksrIE201pKUKd36QYDn`), eleven_v4, Devanagari lines with tags.
ElevenLabs flow: 3DJpwmXA0AplN7nezdvZ (family sheet node nHXjOj8OPMZ4XtaVj3dW as reference).

## Story (the reveal)
Chacha sent the "Papa" message: he stole Papa's old phone from Mummy's drawer, because only
Arjun's locket opens the safe. Papa's letter: Chacha lost everything gambling; 3 years ago Papa
refused to sign the land over. Chacha grabs the file, the lights come on: Mummy was awake,
recording on her phone; she had been waiting three years, and the police were already outside.
Sunrise: Arjun and Mummy read the full letter ("ab tum ghar ke rakhwale ho. Mummy ka khayal rakhna.")
and Arjun sends a last message to Papa's number: "Thank you Papa."
Ending: A/B choice, "Comment mein batao" (no vote results claimed).

## Shots
| # | Image | Narration (captions) |
|---|---|---|
| 1 | 08/09_chacha_phone + tag PART 2 | Papa ke phone se woh message... Chacha ne bheja tha. |
| 2 | p2_01_chacha_steals_phone + tag KAL RAAT | Kal raat, Mummy ki daraaz se Papa ka purana phone chura kar. |
| 3 | p2_03_papa_locket | Kyunki woh tijori sirf tumhara locket khol sakta tha... jo Papa ne jaate-jaate tumhe pehnaya tha. |
| 4 | p2_08_letter1 (letter overlay on 08/07_safe_open) | Chitthi mein likha tha... "Beta, tumhare Chacha ne jue mein sab haar diya hai." |
| 5 | p2_02_papa_refuses + tag 3 SAAL PEHLE | Teen saal pehle Chacha ne Papa se zameen ke kaagazon par sign maange the... Papa ne mana kar diya. |
| 6 | p2_04_struggle | Tabhi Chacha ne file par jhapatta maara! |
| 7 | p2_05_mummy_records | Achanak... kamre ki light jal gayi. |
| 8 | p2_05_mummy_records, crop on Mummy | Mummy boli... "Main so nahi rahi thi. Teen saal se isi din ka intezaar kar rahi thi." |
| 9 | p2_06_chacha_caught | Mummy ne sab record kar liya tha... aur police pehle se bahar khadi thi. |
| 10 | p2_07_sunrise (stray book text removed with cv2.inpaint) | Subah, tumne aur Mummy ne Papa ki chitthi poori padhi. |
| 11 | p2_09_letter2 (letter overlay on p2_07_sunrise) | "Beta, ab tum ghar ke rakhwale ho. Mummy ka khayal rakhna." |
| 12 | p2_12_phone_thankyou (story_overlay phone --outgoing on 08/02_papa_photo) | Tumne Papa ke number par aakhri message bheja... "Thank you Papa." |
| 13 | p2_10_choice: A CHACHA KO MAAF KARO / B POLICE KO SAUNP DO | Agar tum Arjun hote... toh kya Chacha ko maaf karte? Comment mein batao. |

## Cost (ElevenLabs credits)
7 images (gemini-3.1-flash-image 9:16, 1 sheet reference): 4,410. 13 voice lines: ~443. Music reused.

## Build
Captions: silencedetect, then re-timed with faster-whisper word timestamps.
`python3 tools/assemble_reel.py projects/10_papa_ka_message_part2/shots.json`
