# AstroDiary landing page (astro-diary.com)

Static site, no runtime dependencies. Deploy the **`site/`** folder as-is to any static host.

```
site/            ← upload this
  index.html     Czech (primary)  → https://astro-diary.com/
  en/index.html  English          → /en/
  es/index.html  Spanish          → /es/
  assets/        style.css, fonts (Figtree + astro glyph subset, OFL), images
  robots.txt, sitemap.xml
src/build.py     generates the three index.html files (copy + config live here)
src/og/og.html   source of assets/img/og.png (social share image)
```

## Live
- **https://astro-diary.com** is hosted on **GitHub Pages** from the public repo
  [MartinCarev/astro-diary.com](https://github.com/MartinCarev/astro-diary.com).
- Every push to `main` runs `.github/workflows/pages.yml`, which publishes the `site/` folder.
  So: edit → `python3 src/build.py` → commit → push. Nothing else to do.
- DNS at GoDaddy: four `A @` records → 185.199.108.153 / .109.153 / .110.153 / .111.153, and `CNAME www` →
  `martincarev.github.io`. `site/CNAME` (written by the build) tells GitHub the domain.
- HTTPS: GitHub's free Let's Encrypt certificate, with "Enforce HTTPS" on in repo Settings → Pages.

## Editing
1. Change copy or links in `src/build.py` (`COPY` per language, `CONFIG` for store/legal URLs).
2. Run `python3 src/build.py` (Python 3.8+, no packages needed).
3. Preview: `python3 -m http.server 8787 --directory site` → http://localhost:8787

## Before going live
- Legal pages: `src/legal_copy.py` (privacy + terms, cs/en/es; operator in `CONFIG["operator"]`). They mirror the
  app's own "What we keep" screen, so update both together if data handling changes.
- `CONFIG["app_store"]` / `CONFIG["google_play"]`: real store URLs (currently `#app-store`, `#google-play`).
- Store buttons are drawn in CSS. Apple and Google ask for their official badge artwork
  (Apple Marketing Resources, Google Play badge generator) — swap them in before launch.
- Phone/card visuals are illustrative HTML mockups, not app screenshots; the names (Eva, Tomáš) are examples.

## "Are we a match?" test
`assets/match.js` + the `m_*` copy in `build.py`. The result's one button links to the stores (see below). Works out both Sun signs from the birth dates and shows a
couple card with an always-positive line per element pair (fire/earth/air/water), a score (78–99 %) and a share
button (native share sheet on phones, copy-to-clipboard elsewhere). Runs entirely in the browser; nothing is sent or stored.

## Chart funnel ("See the complete chart") — PARKED
Currently off (`FUNNEL_ENABLED = False` in `build.py`): the match result button sends iPhones to the App Store,
Android to Google Play and desktops to the download section. The code below stays in place for later.
To turn it back on: set `FUNNEL_ENABLED = True`, and in `assets/match.js` point `[data-full]` back at the
funnel page (`mapa/`, `chart/`, `carta/`) and restore the `sessionStorage` hand-off of the answers.

The match result's single button opens `/mapa/` (cs), `/en/chart/`, `/es/carta/`, a web version of the app's
onboarding: relation → goals → birth time/place for both (with "I don't know") → method → reading loader →
real chart comparison (Sun, Moon, Rising, Venus, Mars + strongest aspect, computed in `assets/astro.js`) →
locked chapters → AstroDiary Plus paywall (yearly with 7-day trial preselected, monthly, trial timeline).

- Copy: `src/funnel_copy.py` (mostly the app's ARB strings). Engine: `assets/funnel.js`, styles `assets/funnel.css`.
- Answers live in `sessionStorage` only. The one network call is the place search (Open-Meteo geocoding, same as the app).
- Payments: **RevenueCat Web Billing** (`@revenuecat/purchases-js` 1.74.0, loaded from jsDelivr only on the paywall).
  With `CONFIG["revenuecat"]["apiKey"]` empty, the paywall shows `CONFIG["prices"]` (placeholders) and the CTA goes
  to "Continue in the app". With a key, plans, prices and trial length come live from the offering.
- After a web purchase the "Welcome to AstroDiary Plus" screen shows store buttons plus the **Redemption Link**
  (button on phones, QR code on desktop). Opening it in the app moves the purchase to the app's anonymous user.

### RevenueCat setup (dashboard, done by you)
1. Project → Apps → add a **Web Billing** app; connect Stripe (or start with the claimable sandbox).
2. Create web products: yearly with a 7-day free trial, and monthly. Attach them to the **same "premium"
   entitlement** the app uses, and add them to an offering as packages **Annual** (`$rc_annual`) and **Monthly**
   (`$rc_monthly`). Use the app's current offering or put the offering id in `CONFIG["revenuecat"]["offering"]`.
3. Web Billing app → **Redemption Links**: enable (sandbox first). Fill in App Information (name, icon, store links).
   Note the custom scheme it gives you (`rc-xxxxxxxxxx`).
4. Put the Web Billing **public** API key in `CONFIG["revenuecat"]["apiKey"]` (sandbox key while testing), rebuild.
5. The app must handle the redemption link (see below) before you switch the links on for production.

### App side (not done yet)
`purchases_flutter` ^11 already supports it. Needed in `app-astrodiary`: register the `rc-xxxxxxxxxx` URL scheme
(iOS URL Types, Android VIEW/BROWSABLE intent-filter), listen for incoming links (e.g. `app_links`), then
`Purchases.parseAsWebPurchaseRedemption(url)` → `Purchases.redeemWebPurchase(...)` and handle success / expired /
invalid / belongs-to-other-user.
- The funnel pages are `noindex`.
