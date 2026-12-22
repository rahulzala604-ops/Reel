# Website setup

Har website ka apna folder banao: `website/<site-name>/`. Skills `../.claude/skills/` me hain;
Claude request dekh kar khud sahi skill uthata hai.

## Skills

| # | Skill | Kaam | Source |
|---|---|---|---|
| 1 | `frontend-design` | Design plan: rang, fonts, layout. Har site ka base | https://github.com/anthropics/skills |
| 2 | `design-taste-frontend` | Art direction (122 MB, `bash setup.sh` se aata hai) | https://github.com/Leonxlnx/taste-skill |
| 3 | `impeccable` | Review aur polish: `/impeccable critique`, `audit`, `polish` | https://github.com/pbakaus/impeccable |
| 4 | `ui-ux-pro-max` | Business ke hisaab se style, rang, type | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 5 | `gsap-*` (8) | Scroll animation, word reveal | https://github.com/greensock/gsap-skills |
| 6 | Emil Kowalski (23) | Smooth motion: `animate`, `review-animations`, `mobile-native` | https://github.com/emilkowalski/skills |
| 7 | `threejs-*` (18) | 3D objects | https://github.com/CloudAI-X/threejs-skills |
| 8 | ThreeUI | React 3D components (npm package, `package.json` me) | https://github.com/MengTo/threeui |
| 9 | Meng To (3) | `cinematic-scroll-storytelling`, `staggered-word-reveal`, `masked-reveal` | https://github.com/MengTo/Skills |

Meng To ka aur koi effect: `npx skills add MengTo/Skills --skill <name> -a claude-code --copy` (repo root se).
Licences: `../.claude/skills-licenses/` (`frontend-design` ka uske apne folder me).

Order: frontend-design se plan -> build -> GSAP/Emil se motion -> impeccable se review.
Ek page par ek-do strong effect kaafi hain.

## Brief (bhar kar bhejo)

```
Website chahiye: [BRAND], [KYA HAI], [CITY]
Kiske liye: [CUSTOMER]
Visitor kya kare: [ORDER / BOOK / CALL / WHATSAPP]
Alag kya hai: [EK SACHCHI BAAT]
Asli content: [PHOTOS / PRICES / REVIEWS, ya "abhi nahi"]
Pasand ki site: [LINK, ya "none"]
```

## Rules for Claude

- Pehle batao kaunsi skills load ki, phir chhota design plan dikhao (4-6 hex colours, fonts,
  first screen, ek yaad rehne wali cheez). Jo hissa kisi bhi brand par chal jaye use badlo.
  User ke OK ke baad hi code likho.
- Default: ek HTML file. ThreeUI ya kai pages chahiye to Next.js project.
- "Reduce motion" setting ka dhyan rakho.
- Dikhane se pehle 1440 aur 390 width par khud kholo, screenshot dekho, galtiyan theek karo.
- Placeholder saaf mark karo; reviews, prices ya facts kabhi mat banao.
- Reference site se sirf layout aur pacing lo, words, logo ya photos nahi.
- Repo public hai: client ki photos ya private details commit mat karo.
- Cloud session me Taste folder nahi hota (git me nahi hai). Zarurat ho to repo root se:
  `npx -y skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend -a claude-code -p --copy -y --no-lockfile`
- Root container me Taste ka `look.mjs` Chrome start nahi kar pata. Ek chhota wrapper script banao jo
  `exec /opt/pw-browsers/chromium --no-sandbox "$@"` chalaye, aur uska path `CHROME_PATH` me do.

## Safety scan (22 Dec 2026, installer ka audit: Agent Trust Hub / Socket / Snyk)

- `impeccable`: Safe / **Critical** / **Critical**. Pehli baar chalne par GitHub releases se ek binary
  download karke chalata hai (checksum check hota hai).
- `design-taste-frontend`: **Critical** / Safe / Medium. Browser chalata hai aur photos download karta hai;
  Stop hook hai jo sirf uska apna build chalu hone par kaam karta hai.
- Baaki jinka result aaya, sab Safe se Medium. Kai skills ka scan data available nahi tha.
- Hatana ho to folder delete karo; impeccable ke liye `.claude/agents/impeccable-*.md` bhi.
