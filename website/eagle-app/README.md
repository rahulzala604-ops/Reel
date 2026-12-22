# Eagle Fitness booking app (demo)

Plain HTML, CSS and JavaScript. No build step: open `index.html` through any web server.

- `store.js`: services, areas, goals, times, budgets, statuses, company number, and where data is kept
- `app.js`: every screen of the client and admin app
- `app.css`, `icons.js`, `hero.webp`, `icons/`: the look
- `manifest.webmanifest`, `sw.js`: let a phone install it once it is on your own https website

Demo login: `admin` / `eagle123`. It is only for the demo: it sits in the page's code, so it protects nothing.

## Before real clients use it

1. Data now stays in one browser. Replace the functions inside `Store` with calls to a server and database.
2. Replace the demo login with real accounts checked on that server.
3. Add a privacy policy, since names, mobile numbers and addresses are collected.
