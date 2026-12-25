# Eagle Fitness booking app (demo)

Plain HTML, CSS and JavaScript. No build step: open `index.html` through any web server.

- `config.js`: empty = demo mode; with a Supabase URL and publishable key = the real app
- `live.js`, `server/schema.sql`: the real store and its database with the access rules
- `store.js`: services, areas, goals, times, budgets, statuses, company number, and the demo data
- `app.js`: every screen of the client and admin app
- `app.css`, `icons.js`, `hero.webp`, `icons/`: the look
- `manifest.webmanifest`, `sw.js`: let a phone install it once it is on your own https website

Demo login: `admin` / `eagle123`. It works only in demo mode and protects nothing.

`tests/` checks it on a real throwaway Postgres: who may do what, limits, paging, backup and restore, and the whole app in a browser.
Run `npm install` once in `tests/`, then `tests/run.sh`. GitHub runs the same tests after every push (`.github/workflows/eagle-app.yml`).

To run it for real clients, follow `server/SETUP.md`.
