# www.eaglefitness.in

`node build.mjs` se poori website `dist/` mein ban jaati hai:

- `/` home page (`src/`), `/app/` booking form aur admin (`../eagle-app`), `/exercises/` (`../eagle-fitness`), `/posture/` (`../posture-guide`)
- Phone number, areas, goals aur time `../eagle-app/store.js` se aate hain. Wahan badalkar dobara build kijiye.
- `../eagle-app/config.js` khaali ho to form WhatsApp par jaata hai aur admin band rehta hai. Supabase ki details daalkar build karne par online enquiry aur staff login chalu ho jaate hain (`../eagle-app/server/SETUP.md`).

## Online karna

`dist/` ke **andar ki** sab files hosting par daaliye (Hostinger/GoDaddy jaisi hosting mein `public_html`, ya https://app.netlify.com/drop par poora `dist` folder), phir domain jodiye aur SSL (https) chalu kijiye.
Chhupi files `.htaccess` (Hostinger/GoDaddy) aur `_headers` (Netlify) bhi saath mein daaliye: inse site compress hoti hai aur suraksha headers lagte hain.
Har page mein un scripts ki list hai jo chal sakti hain, isliye `dist` ki files haath se mat badaliye, `src` badalkar dobara build kijiye.
Naya version bigad jaye to purana wapas: Netlify mein **Deploys > purana deploy > Publish deploy**; doosri hosting par pichhli zip sambhal kar rakhiye.
Domain par pehle se koi website ho to upload se pehle uska backup lijiye.

Photos AI se bani hain. Apni asli training photos `img/` mein usi naam se rakhkar badal sakte hain.

## Hero (subah / shaam)

Hero me 3 parat hain: background, headline, log. Photo badalni ho to `tools/hero_layers.py` se
`img/hero/` ki 4 files dobara banti hain (logon ka mask `@imgly/background-removal-node` se nikala tha).
Morning / Evening button aur sentence ka time ek doosre se jude hain.
