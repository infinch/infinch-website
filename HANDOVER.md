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
