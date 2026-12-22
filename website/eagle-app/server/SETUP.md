# Asli app chalu karna

Jab tak `config.js` khaali hai, app demo mode mein chalta hai. Neeche ke steps ke baad wahi app asli ban jata hai.

## 1. Database (Supabase)

1. https://supabase.com par account banaiye, phir **New project**. Region India ke paas wala chuniye (Mumbai dikhe to wahi).
2. **SQL Editor** kholiye, `server/schema.sql` ki poori file paste karke **Run** dabaiye. Dobara chalane se data nahi mitta.

## 2. Aapka owner login

1. **Authentication > Users > Add user**: apna email aur mazboot password. "Auto confirm" on rakhiye.
2. **SQL Editor** mein ek baar (apna email daalkar):

   ```sql
   insert into public.staff(user_id,name,role)
   select id,'Owner','owner' from auth.users where email='YOUR EMAIL';
   ```

3. Authentication ki settings mein naye logon ka **sign up band** kar dijiye. (Khula reh jaye tab bhi anjaan login ko koi data nahi dikhta.)

Baaki team: unka login bhi Add user se banaiye, phir app mein Menu > Team se jodiye.

## 3. App ko database se jodna

Supabase mein **Settings > API Keys** se *publishable* key, aur project ka URL `config.js` mein daaliye:

```js
const CONFIG={url:"https://xxxx.supabase.co",key:"sb_publishable_..."};
```

Publishable key public hone ke liye hi bani hai. **Secret / service_role key yahan kabhi mat daaliye**, usse sab data khul jata hai.

## 4. Website par daalna

`eagle-app` folder kisi bhi static https hosting par daaliye, jaise https://app.netlify.com/drop. Phir domain jodiye, jaise `app.eaglefitness.in`.
Chrome (Android) mein "Install app", iPhone Safari mein Share > "Add to Home Screen".

## Kaun kya kar sakta hai

| | Client | Staff | Owner |
|---|---|---|---|
| Requirement bhejna, apna status dekhna | haan | haan | haan |
| Sab enquiries, status, trainer, notes | nahi | haan | haan |
| Trainer jodna | nahi | haan | haan |
| Enquiry ya trainer hatana, team badalna | nahi | nahi | haan |

Yeh niyam database ke andar lage hain, sirf screen par chhupaye nahi gaye.

## Dhyan rakhein

- Supabase ka Free plan 7 din kam istemal par project rok deta hai, aur usme automatic backup nahi hota. Asli business ke liye Pro plan dekhiye: https://supabase.com/pricing
- Ek mobile number se din mein 3 requirement hi aa sakti hain, aur poore app mein ek ghante mein 200.
- Admin ki list mein sabse nayi 1000 enquiries dikhti hain.
- Nayi enquiry khule hue admin app mein 15 second ke andar aati hai. App band ho to notification nahi aata.
