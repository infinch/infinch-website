# Infinch — handover

**हिंदी में सार:** infinch.com तीन जगह रहती है, और तीनों Devendra के अपने accounts में हैं: website के pages **Netlify** पर, सारा data **Supabase** में, और code **GitHub** पर। कोई भी developer या AI इन तीनों तक पहुँच पाकर इसी document से काम आगे चला सकता है। Website बनाने का तरीका नीचे "Build and deploy" में है, database की हर table "Database" में, और booking, पैसे और जुर्माने के नियम "Business rules" में।

Last updated: 13 Dec 2026.

---

## 1. Where everything lives

| What | Service | Identifier | Notes |
|---|---|---|---|
| Website hosting | Netlify, team **INFINCH** (Free plan, credit based) | site `infinch` · id `8a5b4e2e-c2f5-4ff9-964b-825ebda66f84` | Auto-deploys every push to `main`. Each production deploy costs 15 credits (300/month on Free). Put `[skip netlify]` in a commit message to skip a deploy. |
| Data, files, auth | Supabase project **INFINCH** | ref `ylmfvqajtfhuxfchcsio` · region ap-south-1 | Free plan pauses after 7 days without activity and has no automatic backups. Move to Pro before launch. |
| Code | GitHub | `infinch/infinch-website` (public) | Never commit secrets or customer data here. |
| Domain | Squarespace (Google Domains) | infinch.com | A `@` → 75.2.60.5, CNAME `www` → infinch.netlify.app. MX/SPF/DKIM for Google Workspace mail must stay. |
| Email | Google Workspace | hello@infinch.com | |

Public contact on the site is only **+91 99103 25203** and hello@infinch.com. Never publish a dealer's phone number.

## 2. Build and deploy

The site is plain HTML/CSS/JS with no framework.

1. Edit `_build/build.py` (all page templates), `assets/css/site.css`, `assets/js/core.js` (shared helpers, money rules), `assets/js/formats.js` (business categories and types) or `config.js` (Supabase URL and public key, WhatsApp number, fees, structure partner).
2. Run `python3 _build/build.py`. It writes every `*.html` page in the repo root.
3. Bump `V = "..."` in `build.py` and the cache name in `sw.js` together when CSS/JS change, so browsers fetch the new files.
4. Commit and push to `main`. Netlify publishes the repo root as it is (no build command).

Pages: `index` (home), `spaces` (map and list), `outlet` (one outlet), `category`, `format` (one business type), `book` (3-step booking), `letter` (proposal letter on the customer's letterhead), `agreement` (NFR Rent Agreement), `plans`, `structures` (portacabin partner), `list-your-space` (dealer registration), `about`, `contact`, `terms`, `privacy`, `offline`. Older standalone tools: `admin.html` (photo/area approval) and `dealer.html` (dealer upload link).

Images: hero renders `hero-1.jpg`, `hero-2.jpg`, `zone-1.jpg`, `zone-2.jpg`; outlet photos in `photos/<ro_code>/`; partner photos in `assets/img/partners/`. Logo: `logo-white.png` (dark backgrounds), `logo-color.png` (light backgrounds); icons `favicon*.png`, `favicon.ico`, `icon-*.png`.

## 3. Database (Supabase, schema `public`)

Row Level Security is on for every table. The website uses only the public (anon) key; admin access is through `public.is_admin()`, which checks the `admins` table.

| Table / view | Holds |
|---|---|
| `ro_master` | Every outlet: RO code, name, address, district, lat/long, class, area offered, facilities, EV/swap flags, listing status |
| `rate_card` | Oil company rate per sq ft by class |
| `app_settings` | Global numbers used by pricing |
| `ro_pricing()` → view `public_listings` | Live outlets with calculated monthly space rent, deposit, billing |
| `ro_photos`, view `public_photos` | Photo paths per outlet and kind (FRONT, OFFER, ROAD, EXTRA, …) |
| `area_submissions`, view `admin_review_queue` | Dealer-submitted areas/photos waiting for approval |
| `enquiries` | Every form: enquiry, booking, dealer registration, plan waitlist, Call RO Dealer request. Anyone can insert; only admins can read |
| `leases` | Running agreements; `end_date` is computed |
| `rent_dues`, view `rent_dues_live` | Month-by-month dues with the live late fee and amount payable |
| `due_waivers` | Log of every late-fee or rent waiver |
| `members`, `member_watch` | Future accounts (Basic/Pro/Prime) and saved outlets |
| `bid_rounds`, `bids` | Future queue/quote and bidding |
| `admins` | Emails allowed into admin tools |

Functions: `late_fee_for(amount, due_date, as_of)`; `admin_waive_dues(lease_id, reason, waive_overdue_rent)` (hidden admin command: waives late fees, and optionally overdue rent, then logs it).

Storage buckets: `ro-photos` (public outlet photos), `booking-docs` (private: proposal letter, PAN, Aadhaar, signature; anyone may upload into a folder named after a booking reference, only admins can read).

## 4. Business rules (agreed with Devendra)

**Area offered:** 1,000 sq ft on national and state highways, 750 sq ft in villages, 500 sq ft in towns. Oil company shown as IOC for now.

**Fees:** booking fee ₹999 per booking. Platform fee 5% on every rent payment (never below 5%). The platform fee will later appear only on Infinch's own invoices, not on documents for the customer or the oil company.

**Booking:**
1. The customer fills the form, prints the proposal letter on their letterhead (or uploads a blank letterhead and the page places the letter on it), signs it and uploads it with PAN, Aadhaar and signature.
2. The customer pays half a month's rent, the ₹999 booking fee and the platform fee.
3. The oil company accepts or declines within 2 working days. If it declines, everything except ₹999 is refunded.
4. **The acceptance date is the start date** for every date that follows.
5. Within 5 days of acceptance the customer pays the balance 2½ months: the first month plus 2 months' advance. If this is not paid, the booking is cancelled and the half month is forfeited.
6. Rent is due on the same date each month as the acceptance date (the last day of short months), with 5 free days.

**Late fee and default:**
- After the 5 free days, the late fee is 1% a day, up to 25%.
- If the next month also falls due, the fee runs on the full amount due.
- If the account is still unpaid in the third month, the agreement terminates automatically and the space is vacated that month, unless the full amount is paid.
- Admins can waive dues with `admin_waive_dues`.

**Agreement:**
- NFR Rent Agreement between the oil company and the customer. Infinch signs as facilitator only.
- Term 11 months 29 days, renewable, with a 10% increase at each renewal.
- Lock-in 3 months; notice 2 months, covered by the advance.
- Signed electronically. A customer who wants it stamped prints it on stamp paper and signs at the oil company office. Longer terms are registered by the customer.

**Safety:** Petroleum Rules 2002 and PESO norms apply. Food businesses cook on electric appliances only, with no LPG or open flame. Only removable structures are allowed.

**Plans (one-time, valid 1 year):**
- **Basic** (free): search anywhere, open 5 outlets in full, 2 photos each.
- **Pro** ₹999: up to 50 outlets, road, entry and facility photos, due dates.
- **Prime** ₹1,999: unlimited outlets, drone photos, Call RO Dealer (only dealers who agree), queue and quote.

**Dealer registration:** done only by the Infinch team, ₹4,999.

**Structure partner:** Metastar Infra Pvt. Ltd., Ashish Sharma, +91 81990 99994, metastarindia.com (data in `PARTNERS` in `build.py` and `STRUCTURE_PARTNER` in `config.js`).

## 5. Not built yet

- Login with email link and Google; mobile OTP later.
- Admin panel (`/admin`), oil-company panel (`/partner`) and customer panel (`/account`).
- Enforcing plan limits.
- Acceptance emails to IOC (address to be given).
- Agreement emailed to all three parties.
- Razorpay payment link and Route split.
- e-stamp / e-sign.
- Mobile app (PWA → Play Store).

## 6. Backups

**Inside Supabase (weekly):** the job `infinch-weekly-backup` runs `backup.take_snapshot()` every Sunday at 02:30 IST. It copies every public table into schema `backup` as `<table>__YYYYMMDD` and keeps the last 8 weeks. This guards against mistakes, such as a deleted row, not against losing the project.
- Restore a table: `insert into public.<table> select * from backup.<table>__YYYYMMDD;` (after clearing or checking conflicts).
- List snapshots: `select * from backup.snapshots order by taken_at desc;`

**Off-site (weekly, needs a one-time setup by Devendra):** see `ops/README-backup.md`. A private GitHub repo runs `pg_dump` every week and keeps the dump as a private file. Supabase Pro also keeps daily backups for 7 days.

## 7. Security rules (check against these before every new feature and every deploy)

Audit of 16 Dec 2026: migration `security_hardening_20261216`, headers in `netlify.toml`.

**Secrets**
- The repo is public. Only the Supabase URL and publishable (anon) key may appear in it. No service-role key, DB URL, Razorpay key secret or webhook secret in code, HANDOVER or chat. Server secrets live only in Netlify env vars / Supabase secrets.

**Database**
- Every table has RLS on. Base tables are admin-only; the public reads only the views `public_listings`, `public_photos`, `ro_directory`.
- `is_admin()` = confirmed login whose email is in `admins`. Add an admin by inserting the email there after the person has a confirmed login.
- Inside a SECURITY DEFINER function `current_user` is always the owner, so never use it as an access check. Use `is_admin()`, `auth.role()` or `session_user`.
- Trigger functions have EXECUTE revoked from anon/authenticated. New tables: revoke anon grants unless a policy needs them.
- `ro_pricing()` returns OMC/dealer split, rate-card and platform-fee figures only to admins. Never add those columns to a public view.
- Anything typed by the public (names, paths, messages) goes through `esc()` before it reaches innerHTML, admin pages included. `register_photo` accepts only `<ro_code>/[A-Za-z0-9._/-]` paths.
- Dealer phone numbers and `upload_key` never go into a public view.

**Storage**
- `booking-docs` (PAN, Aadhaar, signatures) stays private: upload only, admin read through `is_admin()`. Show files with signed URLs, never make the bucket public.
- `ro-photos` is public by design: images only, 10 MB, numeric outlet folder.

**Payments (Razorpay)**
- Card details never touch this site, only Razorpay Checkout.
- Amounts (rent, 5% platform fee, Rs 999 booking fee, late fee) are computed on the server from the database; an amount sent by the browser is never trusted.
- A booking, plan or due is marked paid only after the Razorpay signature or webhook is verified on the server (Netlify function or Supabase edge function). The browser cannot write `payment_status`.
- Key secret and webhook secret only in env vars.

**Where enquiries go**
- Every enquiry and booking is saved in Supabase `enquiries` (main record) and a copy is posted to the Netlify form `enquiry` (`netlify-forms.html`, `IF.notify` in core.js), which emails hello@infinch.com. PAN and GSTIN are not included in the email copy.

**Before launch**
- Supabase Auth: turn off open sign-ups or keep email confirmation on; 2-step login for admins.
- Bot protection (Cloudflare Turnstile) on the enquiry, booking-docs and dealer upload forms; they are open to the public by design and have no rate limit yet.
- Plan limits (5 / 50 / unlimited outlets) are not enforced on the server yet; enforce in SQL when login is built.
- Re-run Supabase security advisors and this checklist. Known accepted advisor items: the three public views and two admin views are SECURITY DEFINER on purpose.
- Make the GitHub repo private (Netlify keeps deploying from a private repo).

## 8. Device and app-readiness rules (check before every publish)

The same rules apply to infinch.com, chasing195.com and flyhighsky.com so the three feel like one family.

**Every screen and device**
- Test widths before each publish: 320, 360, 390, 414 (phones), 768, 820 (tablets), 1024, 1280, 1366, 1440, 1536 (laptops), 1920, 2560 (desktop/4K), plus phone landscape and "desktop site" mode on a phone (~980px). `work/matrix.py` checks sideways overflow; look at screenshots too.
- Nothing scrolls sideways; grid/flex children carry `min-width:0`; sizes use `clamp()`/rem, not fixed px widths.
- Windows laptops at 125% and 150% display scaling behave like narrower screens (1536, 1280, 1024): check those widths.
- Touch targets at least 44x44px; nothing depends on hover alone; form fields 16px+ on phones (iOS zoom); right `inputmode`, `autocomplete` and input types.
- Safe areas: `viewport-fit=cover` plus `env(safe-area-inset-*)` on header, footer and floating buttons (notch, home bar).
- Browsers: Chrome, Safari (macOS and iOS), Edge, Firefox, Samsung Internet. Anything newer than these support gets a fallback (`backdrop-filter`, view transitions, `dvh`).
- Honour `prefers-reduced-motion`; text contrast AA; images have width/height and lazy-load; keyboard focus visible.

**Same interface on all three sites**
- Shared structure: sticky glass header (logo left, nav centre, one action button right), mobile drawer menu, fluid `.wrap` with the same side padding, same button/form/card/toast patterns, footer layout, WhatsApp float, page-transition bar. Each site keeps its own colours, logo and photos.

**Ready for the Apple App Store and Google Play apps**
- The site is already an installable web app (manifest, service worker, icons incl. maskable, offline page). Keep it that way: that is the base for the Play Store app (Trusted Web Activity) and the iOS app (Capacitor wrapper).
- All data goes through the Supabase API with RLS; no business logic that only works inside a web page. Login must use methods that work inside an app (email OTP/magic link with deep links, Google, and Sign in with Apple, which Apple requires when Google login is offered).
- Every screen has its own clean URL (needed for deep links / universal links); no pop-up windows, no `target=_blank` for in-app flows, no dependence on browser back button alone.
- Payments: bookings for physical space are a real-world service, so Razorpay is allowed in the apps; digital-only goods (paid data, memberships on Chasing 195) need Apple/Google in-app purchase inside the apps. Decide per product before building.
- Store requirements to keep in mind from now: privacy policy and terms pages, an account-deletion route once login exists, no "beta/test" content, app icon 1024px and splash from the same logo files.
- Push notifications will come from the apps; store the user's notification preferences in the database, not in the browser.

## 9. Hindi / English, office address and policy pages (16 Dec 2026)

- **Language switch:** round button in the header (`[data-lang-toggle]`). English is the source text in the HTML; `assets/js/i18n.js` holds an English → Hindi dictionary and swaps text nodes, placeholders and labels when the visitor picks Hindi (choice kept in `localStorage` key `infinch_lang`, page reloads on switch). Text without a dictionary entry stays in English, so **every new visible string needs a line in `i18n.js`**. Hero headlines carry their Hindi version in `data-hi` (set in `home()` in build.py). Legal pages (`.prose`) stay in English with a one-line Hindi note; the English text governs. Outlet names, addresses and the booking, letter and agreement pages are not translated yet.
- **Office address** (constant `ADDRESS` in build.py, and its Hindi line in `i18n.js`): Khasra No. 301, Bhilawan, Geetapalli, Alambagh, Lucknow, Uttar Pradesh 226005. This is temporary (set 16 Dec 2026); the owner will give the final address later. The earlier one was the GST address: 1st Floor, 37, Dwarika Enclave, Raj Bagh, Sahibabad, Ghaziabad, Uttar Pradesh 201005. The GST number is deliberately not shown on the site. Jurisdiction in the terms is Ghaziabad, Uttar Pradesh.
- **Policy pages:** `terms.html`, `privacy.html` (DPDP Act 2023 style, with grievance officer), `data-protection.html`, `refund.html`. They make promises the team must keep: reply to data requests in 7 working days and complete them in 30; delete unconverted enquiries after 24 months and declined-booking documents within 90 days; start refunds within 7 working days. Change the page if the practice changes.
- The policies name "Infinch" as the operator without a legal entity. Add the legal name once the GST trade name / company is in place.

## 10. Forecourt promotion (by the day)

- Page: `/promote.html` (`?ro=<code>` preselects the outlet). Built by `promote()` in `_build/build.py`.
- Rates live in `config.js`: `PROMO_RATE_DAY` (metro ₹20,000/day [~$240], other ₹10,000/day [~$120]), `METRO_CITIES` (Delhi, Mumbai, Bengaluru, Chennai), `PROMO_MAX_DAYS` 31, `PROMO_LEAD_DAYS` 3. Rates are provisional until confirmed with the company.
- Money: promotion fee = days × rate; + 5% platform fee + ₹999 booking fee. At booking: half of (fee + platform fee) + ₹999. After approval: the other half, within 2 days and before day 1. Calculated by `IF.promoPlan()` in core.js (advance, balance).
- Saves to `enquiries` with `kind = 'promotion'`; reference format `INF-<ro>-P<4 chars>` (fits the booking-docs folder rule). Copy goes to hello@infinch.com via the Netlify form.
- Proposal letter: `letter.html` shows the promotion version when the draft has `kind: 'promotion'`.
- The promotion runs only after IndianOil approval. Terms section 19; refund rules in refund.html#forecourt (declined or cancelled before approval: all but ₹999 back; after approval, 3+ days before start: 25% of the total promotion fee (half of the advance) + ₹999 kept; balance unpaid in time = cancelled on same terms; within 3 days: no refund; one free date change). These refund rules are drafts — confirm before launch.

## 11. Versions portal (all three sites)

- Address: https://infinch-versions.netlify.app (Netlify project `infinch-versions`, built from the `control/` folder of this repo; base directory `control`).
- Lock: the site uses Netlify team login (only people signed in to the INFINCH Netlify team can open it); POST must be same-origin. No Supabase login.
- Needs the environment variable `NETLIFY_TOKEN` (a Netlify personal access token) on the `infinch-versions` project, marked secret, scope Functions. Without it the page shows "एक बार की सेटिंग बाकी है".
- Lists the last 100 production versions of Infinch, Fly High Sky and Chasing 195, numbered oldest = 1. Hindi descriptions come from `control/notes.json` (key `site:shortsha`) or `control/titles.json` (key = start of the commit title, works for all three sites); add a line with every change.
- "इस version पर ले जाएँ" restores that deploy. An older version is locked so new pushes do not go live on their own; restoring the newest version unlocks auto-publishing again.
- Only site files change. Database data (Supabase) is not rolled back.

## 18 Dec 2026 — Netlify credits (owner rule)
- All three sites share team INFINCH on Netlify Pro: 3,000 credits/month (15th → 14th), auto recharge OFF. Every production deploy = 15 credits.
- netlify.toml has an `ignore` command: a push that changes only notes does not deploy. Batch site changes into fewer pushes.
- Owner rule: every time a site change goes live, end the reply with the Netlify credits remaining (read from Usage & billing, not guessed).

## 12. Payment plans, categories, Infinch cabin (18 Dec 2026)

- `book.html` offers three payment plans on every outlet (radio `pattern`): `standard` (unchanged), `one` ("Book for Rs 1", first month free) and `quote` (customer offers a rent).
- Money rules are in `assets/js/core.js`: `IF.bookPrice(area)` (Rs 1 up to 100 sq ft, 449 up to 500, 899 up to 1,000, then 899 per further 1,000), `IF.planOne(rent, area)` (after acceptance: last 2 months' rent + 5% platform fee, less the booking price) and `IF.planQuote(rent)` (Rs 999 booking fee now; first month at the agreed rent + 5% on acceptance).
- Saved in `enquiries.details`: `pattern`, `plan`, `quoted_rent`, `booking_price`, `after_accept`. Proposal letter shows the payment plan and, for a quote, "Monthly space rent offered".
- Quote plan: 48 hours for each side to reply, else null and void; one negotiation round normally. The accept / decline / counter-offer step is handled by the owner by email for now; an owner-only admin screen for it is still to be built (Control Portal).
- The NFR Rent Agreement preview is shown only for the standard plan; agreement text for the other two plans is still to be written.
- Assumptions to confirm with the owner: booking price and the Rs 999 quote fee are non-refundable; no minimum on the quoted rent; the quote plan takes no advance or deposit.
- Categories: 14 heads, 122 business types in `assets/js/formats.js` (sizes about 50 to 4,000 sq ft; nothing needing fire, welding or LPG).
- `structures.html` has an "Infinch cabin" (coming soon) section: 50 / 100 / 200 / 500+ sq ft, three names on the front (Infinch, oil company, tenant), lit signboard.

### Update, 18 Dec 2026 (owner's decisions)

- Reply time is the same everywhere: the 2 working days after the day an offer, counter-offer or proposal is sent, for the oil company and for the customer. Working days leave out Saturdays, Sundays and gazetted holidays of the central government and of the outlet's state (holiday lists to be taken from the official central and state sites when the admin screen computes dates).
- Owner-only, never shown to customers or the oil company: one extra working day of grace for either side, switched on by the owner; the 5 days then move with it. A third offer by a customer is possible only if the owner enables it (normal limit: two offers).
- After acceptance the customer has 5 straight calendar days (holidays included) to pay.
- Quote plan now follows the standard stages at the offered rent: half month + 5% + Rs 999 processing fee at the time of the offer; balance 2½ months + 5% within 5 days of acceptance. Not agreed or lapsed: half month and its platform fee refunded, Rs 999 kept by Infinch. Accepted but balance unpaid: amount paid is forfeited to Infinch.
- Lowest offer the form takes: `QUOTE_MIN_PCT` in config.js (60% of the listed rent). The percentage is not shown on the page.
- "Book for Rs 1" plan: booking price refunded if the oil company declines; forfeited to Infinch if accepted and the customer does not pay and start within 5 days; adjusted against the amount due if he does.

### Update 2, 18 Dec 2026

- Quote plan (final): only the Rs 999 "platform quote fee" at the time of the offer; never refunded, never adjusted. On acceptance: first month + 2 months' advance at the agreed rent + 5%, within 5 straight days. No lower or upper limit on the offer; the form shows a "Recommended offer" of `QUOTE_MIN_PCT` (60%) of the listed rent as an amount.
- Every refund is paid less the payment gateway's or bank's transaction charges (terms, refund policy, booking conditions).
- Owner's screen: `admin.html` > "Bookings & quotes" lists bookings, quotes and promotions and records each step in `enquiries.deal` (jsonb: `events[] {type, at, amount}`, `grace`, `third`). It shows who must reply and by when (2 working days after the day of the last step; +1 with grace), the pay-by date (5 calendar days after acceptance), lapsed offers, and has the owner-only buttons "+1 day grace" and "open a third quote". "Holidays" tab edits the `holidays` table used for working days.
- Still open: seed `holidays` for 2027 from the DoPT O.M. dated 16 July 2026 and the Haryana notification dated 16 Dec 2026 (read the official PDFs); sending emails to the oil company and customer from the screen; agreement text for the two new plans.
- admin.html needs the owner's email in the `admins` table and login by email link.

## Update 18 Dec 2026 (evening): photos and type
- Type: Space Grotesk (headings) + Inter (text), same as chasing195. Sizes in the last block of site.css.
- 45 Artlist photos made in all (owner's licence). Photo 8 (village with sacks) is not used, by the owner's wish.
- Home slides: big-5..8. Home category cards carry `assets/img/t-<key>.jpg`. Home gallery: g-2, g-4, g-5, g-6. Dealers page: big-3 hero, g-3 and g-1 strip.
- Category page shows its photos clear under the heading (`#cShow`): `c-<key>.jpg`, `d-<key>.jpg`, and extra `x-*` / `v-*` for mobile, food, showroom, ev, village.
- Format pages for milk and farm types use v-milk / v-farm.
- Originals (PNG) are in the owner's Mac Downloads folder as `infinch-*.png`.
- Home hero now has 16 slides (big-5..8 and assets/img/s-1..12); only the first loads at once, the rest load one ahead (core.js slider). Four captions repeat across the slides. The photo sits full width behind the words with the earlier overlay (owner asked to go back from the split dark layout). Highlighted words are white.
- Plans page hero uses big-4; promotion booking page shows c-promo under its heading.
- 18 Dec (night): home hero is "design A1": the photo fills the screen, one headline at the bottom whose coloured word names the photo on screen (ROT list in build.py must stay the same length as slides), four search boxes (District, Business type, Space size -> `min`, Pin code), 15 slides. Phones use the same look (photo on top 66%, words over its lower part). At 1800px and wider the header and hero are scaled with CSS `zoom` (1.1 / 1.25 / 1.6 / 2) and `--z`, so they keep laptop proportions on big monitors and TVs; the hero height is 100svh / z. No movement or glow on the photo (owner asked); only a small glow on buttons and search boxes while the pointer is on them.
