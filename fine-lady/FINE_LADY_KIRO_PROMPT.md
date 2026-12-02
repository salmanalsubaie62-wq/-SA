# FINE LADY — Full Project Prompt (Store + Admin)

> **For Kiro:** Read this whole document before doing anything. It is the master reference for the project.
> Brand images are in the `brand/` folder next to this file.

---

## 0. How to work (read first)

1. **Spec first.** This project is large. Create **one spec per milestone** (Section 13), for example
   `m1-foundation`, `m2-collections-products` and so on. Use this document as the master reference for all
   of them. For each spec write requirements (EARS format), design and tasks. Do not write code until I
   approve the spec.
2. **Steering files.** Before Milestone 1, create these steering files so the rules apply to every spec:
   - `.kiro/steering/brand.md`: Sections 1–3 (brand, assets, design system).
   - `.kiro/steering/tech.md`: Sections 4, 7 and 8 (stack, data model, business rules).
   - `.kiro/steering/security.md`: Sections 9 and 10 (the 200 security controls and how to track them).
3. **Ask, don't assume.** Put open questions at the top of each requirements document and wait for my answers.
4. **Stop after every milestone.** Give me a short summary in Arabic and English, the exact steps to test it
   on my computer and phone, and wait for my approval before the next milestone.
5. **No extra features.** Do not add anything not described here. If you think something is missing, propose
   it in writing. Do not build it without approval.
6. **Fake data only.** Seed data uses fake customers, fake orders and placeholder products. Never use real
   customer data, production credentials or live payment keys.
7. **Proof, not claims.** Never say a feature or security control is done without proof: a passing test or
   a `file:line` reference. Keep `SECURITY_CONTROLS.md` up to date (Section 10).
8. **Readable code.** Simple, well-named, commented where it matters. Mark security-sensitive code with
   the control ID it implements, for example `// SEC-093`.
9. **No destructive commands** (dropping the database, deleting files, force-pushing) without asking me.

---

## 1. Project summary

- **Brand:** FINE LADY, a luxury women's fashion house in Kuwait. Instagram: **@fineladykw**.
- **Products:** evening dresses, two-piece sets, occasion wear and Ramadan wear. The admin decides the
  actual products.
- **Two web applications that share one database:**
  1. **Store** (`[DOMAIN]`): customers discover collections, buy, pay and track orders.
  2. **Admin** (`admin.[DOMAIN]`): the owner controls everything, including collections (sections), their
     names, products, images, prices, the homepage, orders, customers, discounts, delivery, content pages,
     staff and settings.
- **The link between them:** when the admin adds or changes anything, the store shows it right away. When a
  customer orders, the order appears in the admin right away with all the customer's details.
- **Most customers arrive from Instagram on their phones.** The store must be mobile-first, very fast and
  work perfectly inside Instagram's in-app browser.
- **The feeling:** quiet luxury. Calm, spacious and editorial, like a high-end fashion house. Never busy,
  never cheap-looking, no pop-ups that interrupt.

---

## 2. Brand assets (folder `brand/`)

| File | What it is | How to use it |
|---|---|---|
| `brand/logo.jpg` | "FL" monogram and "FINE LADY" wordmark in gold on a cream background, a thin gold line, and "insta:fineladykw" | Source for the header logo, footer, favicon, emails, invoices and the admin login page. Recreate it as clean **SVG** files with a transparent background: (a) the FL monogram alone, (b) the monogram with the wordmark. Use a high-contrast serif in gold `#A4855D` and match the letter shapes and spacing as closely as possible. Do **not** put the "insta:" line in the header. Keep the original JPG in the repo for reference. |
| `brand/campaign-dark-elegance.jpg` | Campaign poster: a black velvet dress with lace on a cream and satin background, the FL logo at the top and the title "Dark Elegance" in an italic serif with a thin line under it | The model for **collection banners and hero sections**. Every collection title uses this style: italic serif, deep taupe, a short thin line underneath. |
| `brand/look-ramadan.jpg` | A model in a champagne jacquard skirt, an embellished corset and a balloon-sleeve bolero, against a warm taupe wall | The model for **product photography**. Product pages and grids must look excellent with tall portrait photos like this one. |

These images are examples only. All real images, text, prices and products are added later by the admin.
**Never hard-code products, collection names or prices in the code.**

---

## 3. Visual design system

### 3.1 Colours (sampled from the brand assets)

| Token | Hex | Use |
|---|---|---|
| `--cream` | `#E5D4CA` | Brand background, the logo's background |
| `--ivory` | `#F6EFEA` | Main page background and cards |
| `--champagne` | `#D9C3B6` | Secondary surfaces, hover states, dividers |
| `--gold` | `#A4855D` | Logo, thin lines, icons, outline buttons, links |
| `--gold-deep` | `#8A6D47` | Gold hover state, and gold text that needs more contrast |
| `--taupe` | `#6E5A4C` | Headings and collection titles |
| `--ink` | `#2B2420` | Body text |
| `--black` | `#111111` | Primary filled buttons ("Add to bag"), dark sections |
| `--white` | `#FFFFFF` | Text on black |

- All body text must meet **WCAG AA contrast (4.5:1)**. Gold on ivory is for large text, lines and icons,
  never for small body text.
- No bright colours, no gradients, no heavy shadows.

### 3.2 Typography

- **English display / brand style:** a high-contrast serif (for example Cormorant Garamond or Playfair
  Display). Brand lines use uppercase with wide letter-spacing (about 0.3em), like "F I N E   L A D Y".
- **Collection titles:** italic serif in `--taupe`, like "Dark Elegance".
- **English body:** a clean sans-serif (for example Jost or Inter), 15–16px.
- **Arabic display:** an elegant naskh serif (for example Amiri or Noto Naskh Arabic).
- **Arabic body:** IBM Plex Sans Arabic or Tajawal.
- **Self-host all fonts.** No font or script CDNs at runtime (this is also a security control).

### 3.3 Layout and components

- Generous white space, centred compositions, thin 1px gold lines as dividers (like the line under the logo).
- Full-width campaign banners with separate desktop and mobile images.
- Product grids: 2 columns on mobile, 3–4 on desktop. Tall portrait images (4:5 or 3:4).
- **Buttons:** primary is a black fill with white uppercase, letter-spaced text. Secondary is a 1px gold
  outline. Corners square or very slightly rounded (2px).
- **Icons:** thin line icons in gold or ink.
- **Motion:** subtle only. Fade or slide-up on scroll (200–400ms), and a second product image fades in on
  hover. Respect `prefers-reduced-motion`.
- **Header:** centred FL logo, a menu (collections, managed in the admin), search, account and a bag with an
  item count. Sticky, and it becomes compact on scroll. An announcement bar sits above it (text managed in
  the admin).
- **Footer:** logo, Instagram, WhatsApp, policy pages, language switch, and payment icons (KNET, Visa,
  Mastercard, Apple Pay — only the methods actually enabled).
- **Admin dashboard:** same palette, but calm and functional. Clarity matters more than decoration there.
- **Full RTL support for Arabic** (mirrored layout, logical CSS properties). LTR for English.
- **Arabic is the default language.** English is the second language. Every customer-facing text has both.

---

## 4. Architecture and tech stack

- **Monorepo** (pnpm workspaces):
  - `apps/store`: customer website.
  - `apps/admin`: admin dashboard (a separate app and a separate deployment).
  - `packages/db`: Prisma schema, migrations and client.
  - `packages/core`: shared server-side business logic (pricing, discounts, stock, orders, permissions).
  - `packages/validation`: zod schemas shared by both apps.
  - `packages/ui`: shared design tokens and basic components.
- **Next.js (App Router) + TypeScript (strict) + Tailwind CSS.** Business logic runs only on the server.
- **PostgreSQL + Prisma**, with migrations committed.
- **Images:** S3-compatible object storage (for example Cloudflare R2 or AWS S3) with resizing and a CDN.
  Local storage (MinIO) in development.
- **Payments:** MyFatoorah or Tap Payments (KNET, Visa/Mastercard, Apple Pay if the gateway supports it).
  Build a `PaymentProvider` interface so the gateway can be swapped. **Sandbox mode until I approve going
  live.**
- **Email:** a transactional email provider (for example Resend, Postmark or Amazon SES) behind an interface.
- **Rate limiting:** a shared store such as Redis or Upstash.
- **Tests:** Vitest (unit and integration) and Playwright (end-to-end on mobile and desktop, in Arabic and
  English).
- **Local development:** Docker Compose (Postgres, MinIO, Redis). Commit `.env.example` only.
- The Store and Admin are **deployed separately**. The Admin has its own domain and its own cookies, and the
  Store never links to it.

---

## 5. Customer store: pages and features

### 5.1 Home page (everything controlled from Admin → Homepage)
- Announcement bar.
- Hero slider or banner with 1–5 slides. Each slide has a desktop image, a mobile image, a title, a
  subtitle, button text and a link.
- **Collection showcases**, in the order the admin chooses. The first two are **"رمضان ٢٠٢٧ / Ramadan 2027"**
  and **"مجموعة الشتاء / Winter Collection"**. Each showcase has a banner, a title in the "Dark Elegance"
  style, selected products and a "Discover the collection" button.
- New arrivals (automatic), best sellers (automatic) and featured looks (chosen by the admin).
- A brand story block.
- An Instagram block: images uploaded by the admin, with a link to @fineladykw. No Instagram API embed.

### 5.2 Collection page
- Banner, title, tagline, description and a product grid.
- Filters: size, colour, price and availability. Sorting: newest, price, best selling.
- Pagination or "load more".

### 5.3 Product page
- **Gallery:** multiple images plus an optional short video, swipe on mobile, zoom and thumbnails.
- Name and price in KWD with 3 decimals (for example **45.000 KWD**). A sale price shows the original price
  struck through.
- **Colour and size selectors.** Out-of-stock sizes are visibly disabled, and "Only 2 left" shows when stock
  is low.
- **Size guide** (per product or per collection, managed in the admin): a table plus an optional image.
- Description, fabric and composition, care instructions and a delivery note. Optional: the model's height
  and the size she wears.
- **Pre-order:** a badge and the expected dispatch date when the product is on pre-order.
- Buttons: Add to bag, Buy now, Add to wishlist, Share, and **Ask on WhatsApp** (opens WhatsApp with the
  product name and link pre-filled; the number comes from admin settings).
- "Complete the look" and related products (chosen by the admin, or from the same collection).
- "Notify me when back in stock" for sold-out sizes.

### 5.4 Search
Instant search by name in Arabic and English, with suggestions.

### 5.5 Bag
- A slide-out drawer and a full page.
- Change quantity or size, remove items, enter a discount code and see a delivery estimate.
- Stock is re-checked whenever the bag is opened and again at checkout.

### 5.6 Checkout (one page, mobile-first)
- Guest checkout or log in.
- **Contact:** full name, Kuwait mobile number (+965, 8 digits), email (optional but recommended for the
  receipt).
- **Kuwait address:** governorate, area (from the admin's delivery zones), block, street, avenue (optional),
  house/building, floor, apartment and extra directions. Account users can save addresses.
- **Delivery:** method and fee from the delivery zones. Free delivery above a threshold set by the admin.
  Optional gift note and gift wrapping (fee set by the admin).
- **Payment:** KNET, card and Apple Pay through the gateway. Cash on delivery can be switched on or off in
  the admin, with an optional maximum order amount.
- Order summary, a terms checkbox and a "Place order" button.

### 5.7 Payment result pages
- **Success:** order number, summary and what happens next.
- **Failed or cancelled:** a clear message, a retry button, and the bag is kept.

### 5.8 Order tracking
By order number plus phone number, or from the customer account. Shows a status timeline.

### 5.9 Customer account
- Sign up and log in with email or phone plus a password. Verification by one-time code. Forgot password.
- Profile, saved addresses, orders and invoices (PDF), wishlist, marketing preferences and "Delete my
  account".

### 5.10 Content pages (edited in the admin)
About, Contact (a form that goes to the admin inbox), Shipping & Delivery, Returns & Exchanges, Privacy
Policy, Terms & Conditions and FAQ.

### 5.11 Customer notifications (bilingual, branded emails)
Order confirmation, payment received, shipped, delivered and back in stock (opt-in).

### 5.12 SEO and sharing
- Editable page titles and descriptions.
- Open Graph images for products and collections, so links shared on Instagram and WhatsApp look luxurious.
- `sitemap.xml`, `robots.txt` and product structured data.
- Clean URLs, for example `/ar/collections/ramadan-2027` and `/en/products/dark-elegance-dress`.

### 5.13 Performance
- Lighthouse on mobile: 90 or higher for performance, accessibility and SEO.
- Responsive AVIF/WebP images with lazy loading. Largest Contentful Paint under 2.5 seconds on 4G.

### 5.14 Accessibility
Keyboard navigation, alt text (entered in the admin), visible focus states, form labels and reduced motion.

---

## 6. Admin dashboard: everything is editable

The admin is at `admin.[DOMAIN]`. Its interface is bilingual with Arabic as the default. Every field the
customer sees has an Arabic and an English version.

### 6.1 Login and account
- Email, password and **mandatory two-factor authentication** (an authenticator app). Passkeys (WebAuthn)
  are an extra option.
- Recovery codes, a list of active sessions with "log out other sessions", and password change.

### 6.2 Dashboard
Sales today, last 7 days and last 30 days; number of orders; average order value; new customers; orders
waiting for action; low-stock list; top products; payment failures.

### 6.3 Collections (sections): the core feature
- **Create, rename (Arabic and English), hide, delete and reorder** with drag and drop. Deleting a collection
  asks for confirmation and never deletes its products.
- **Fields:** name (AR/EN), URL slug (generated from the English name, editable, unique), tagline (AR/EN,
  for example "Dark Elegance"), description (AR/EN), banner image (desktop and mobile), title position (on
  the image or under it), text colour (light or dark), visibility (published, hidden or scheduled),
  **publish date and unpublish date** (for example, Ramadan 2027 goes live automatically on a chosen date),
  show on homepage (yes/no) with its position, number of products shown on the homepage, and size guide.
- Add products to a collection and remove them. A product can be in several collections. Products inside a
  collection are ordered manually (drag and drop) or automatically (newest or price).
- **Seed two collections:** "رمضان ٢٠٢٧ / Ramadan 2027" and "مجموعة الشتاء / Winter Collection".

### 6.4 Products
- **Create, edit, duplicate and archive.**
- **Fields:** name (AR/EN), slug, description (AR/EN, simple rich text: bold, lists and line breaks only,
  sanitized), fabric (AR/EN), care (AR/EN), price, sale price with start and end dates, cost price (visible
  to admins only, used for the profit report), SKU, collections, tags, status (draft, published, scheduled
  or archived), pre-order (on/off, dispatch date and optional maximum quantity), featured, model
  information, SEO title and description, related products.
- **Variants:** colours (name AR/EN plus a swatch colour or swatch image) × sizes (from a size set such as
  XS–XXL, 36–46, Free size or a custom set). Each variant has its own SKU, stock, optional price override and
  barcode.
- **Images:** upload many at once (drag and drop), reorder, choose the main image and the hover image, link
  images to a colour, add alt text (AR/EN). Images are resized and compressed automatically. Optional video.
- **Bulk actions:** publish or hide, add to a collection, change prices by a percentage or a fixed amount,
  export to CSV, and import from CSV (validated, with a preview before applying).
- **Stock:** adjust with a reason (received, damaged, correction). Every change goes into a stock history.

### 6.5 Media library
All uploaded images: search, see where each image is used, replace an image everywhere at once, delete
unused images.

### 6.6 Homepage and content editor
- Announcement bar (text AR/EN, link, on/off, schedule).
- Hero slides, the order of homepage sections, the brand story and the Instagram block images.
- Menu items (which collections appear in the menu, and in what order), footer links.
- Content pages and FAQ (rich text, sanitized).
- **Preview before publishing.**

### 6.7 Orders
- List with search and filters (status, payment status, date, area, payment method).
- Order details: items with variants, customer, address, notes, the gateway's payment reference and a
  timeline.
- **Status flow:** New → Confirmed → Preparing → Out for delivery → Delivered, plus Cancelled, Returned and
  Refunded. The customer is notified when the status changes.
- Internal notes. Print a branded invoice and a packing slip (PDF).
- **Manual orders** (for example, orders that arrive through Instagram messages) with a gateway **payment
  link** sent by WhatsApp, SMS or email. Payment links expire.
- Refunds, full or partial: through the gateway API, or recorded manually. Export to CSV.

### 6.8 Customers
- List and search. Profile: contact details, addresses, orders, total spent, notes, tags (for example VIP)
  and marketing consent.
- Block a customer. Export (Owner only, and logged).
- **Personal data is masked for the Staff role** (for example, a partly hidden phone number) unless they have
  the permission to see it in full.

### 6.9 Discounts
- Codes: percentage, fixed amount or free delivery. Minimum order, start and end dates, total usage limit,
  per-customer limit, and specific collections or products.
- Automatic discounts (for example, 10% off the Ramadan collection) with priority rules. Discounts do not
  stack unless the admin allows it.

### 6.10 Delivery
Governorates and areas, each with a fee and an estimated delivery time; free-delivery threshold; enable or
disable areas; optional delivery time slots; optional store pickup.

### 6.11 Payment settings
- Switch payment methods on or off (KNET, card, Apple Pay, cash on delivery). Cash-on-delivery maximum
  amount. A clear test/live mode indicator.
- **API keys cannot be edited in the admin UI.** They live only in server environment variables. The UI only
  shows "configured" or "not configured".

### 6.12 Reports
Sales by day and month, by collection, by product, by payment method and by area. Discount usage. Profit
(where a cost price was entered). Export to CSV.

### 6.13 Inbox
Contact form messages and back-in-stock requests.

### 6.14 Staff and roles
- Roles: **Owner, Manager, Staff, Viewer**, with granular permissions (products, collections, orders,
  customers, discounts, content, reports, settings, staff).
- Invite staff by email with an expiring link. Two-factor authentication is forced. Accounts can be disabled.

### 6.15 Activity log
Every admin action: who, what, the value before and after, when, and from which IP address. It is
read-only and cannot be edited or deleted from the UI.

### 6.16 Settings
Store name, logo, contact details, WhatsApp number, Instagram, currency display, a VAT/tax field (off by
default), order number format (for example `FL-10001`), email templates (text editable, layout fixed) and
legal pages.

### 6.17 Notifications to the owner
New order (email), low stock, a spike in payment failures, and **security alerts**: an admin login from a new
device or country, a two-factor reset, a role change.

---

## 7. Data model (minimum)

Customer, Address, AdminUser, Role, Permission, CustomerSession, AdminSession, Collection, CollectionProduct
(with ordering), Product, Variant, Colour, SizeSet, Size, Image, Video, StockMovement, Cart, CartItem,
Order, OrderItem (a snapshot of name, image, variant and price at the time of purchase), OrderStatusHistory,
Payment (gateway reference, status, amount and the verified gateway response), Refund, Discount,
DiscountRedemption, DeliveryZone, HomepageSection, Banner, ContentPage, MenuItem, Setting, Wishlist,
BackInStockRequest, ContactMessage, AuditLog, SecurityEvent, IdempotencyKey, Job (outbox).

**Money is stored as integer fils** (1 KWD = 1000 fils) and displayed with 3 decimals. Never use
floating-point numbers for money.

---

## 8. Business rules

- Prices, discounts, delivery fees and totals are calculated **on the server only**, from the database.
- Stock is **reserved** when payment starts (the reservation expires after 15 minutes) and **deducted** when
  payment is confirmed or a cash-on-delivery order is confirmed. Never oversell: use a database transaction
  with row locking.
- Order items keep a snapshot, so later product edits never change old orders.
- Scheduled publish and unpublish dates work reliably through a scheduled job, and the store also checks the
  dates on every request.
- Deleting a collection never deletes products. Products that have orders are archived, never hard-deleted.
- Times are stored in UTC and displayed in the Asia/Kuwait time zone.

---

## 9. Security requirements: 200 controls

**Goal:** make the store, and especially the admin, very hard to attack. **No website can be made impossible
to hack.** These controls reduce the risk a great deal and limit the damage if something goes wrong.

They are based on OWASP ASVS, the OWASP Top 10, the OWASP API Security Top 10, the NIST Secure Software
Development Framework (SSDF) and the CWE Top 25. **Every control must be implemented, or marked "Not
applicable" with a written reason, in `SECURITY_CONTROLS.md`.** Controls marked *(owner task)* are done by
the business owner, not in code, but are still tracked.

### A. Secure development and governance (SEC-001 – SEC-010)
- **SEC-001** Maintain `SECURITY_CONTROLS.md` listing every control: ID, status (Done / Partial / N/A), where
  it is implemented (`file:line`) and how it is verified (test name).
- **SEC-002** Write a threat model in the design document. Assets: customer data, admin accounts, payments,
  stock. Attackers: bots, fraudsters, account takeover, a malicious staff member. List every entry point.
- **SEC-003** TypeScript strict mode, plus ESLint with security rules (for example `eslint-plugin-security`
  and `eslint-plugin-no-unsanitized`). CI fails on errors.
- **SEC-004** All security-relevant logic (prices, permissions, order status, stock) lives in `packages/core`
  on the server. The browser never decides any of these.
- **SEC-005** Every change that touches authentication, payments, uploads or permissions lists the affected
  SEC IDs in its description.
- **SEC-006** Never disable a security control to make a test pass. No `@ts-ignore` or `eslint-disable` in
  security code without a written justification.
- **SEC-007** Separate environments (development, staging, production) with separate databases, keys,
  storage buckets, and sandbox versus live payment accounts.
- **SEC-008** AI agent safety: the coding agent never receives production credentials, production database
  access or live payment keys. Development tools and MCP servers are limited to the development
  environment.
- **SEC-009** A `SECURITY.md` explaining how to report a vulnerability, and `/.well-known/security.txt` on
  both apps.
- **SEC-010** A release checklist (`docs/RELEASE_CHECKLIST.md`) run before every production deploy: tests
  pass, scans are clean, migrations are reviewed, backups are verified.

### B. Admin authentication (SEC-011 – SEC-020)
- **SEC-011** Admin accounts exist only through an invitation from an Owner. There is no public admin sign-up
  endpoint.
- **SEC-012** Admin passwords are at least 14 characters (maximum 128) and are checked against a
  breached-password list (the Have I Been Pwned k-anonymity API or an offline list). No composition rules
  beyond length.
- **SEC-013** Two-factor authentication (TOTP) is mandatory for every admin account before first access.
  Passkeys (WebAuthn) are offered and preferred.
- **SEC-014** 10 single-use recovery codes, stored hashed. Generating new codes invalidates the old ones.
- **SEC-015** Passwords are hashed with Argon2id (memory at least 19 MiB, at least 2 iterations), or bcrypt
  with cost 12 or more if Argon2 is not available.
- **SEC-016** Login errors are generic ("Invalid email or password") and take the same time whether or not
  the account exists (constant-time comparison, and a dummy hash for unknown emails).
- **SEC-017** Progressive lockout: after 5 failed attempts on an account, add a delay and a CAPTCHA; after 10,
  lock the account for 30 minutes and alert the Owner. IP-based throttling applies separately.
- **SEC-018** Re-authentication (password and 2FA) is required for sensitive actions: changing password or
  email, disabling 2FA, managing staff or roles, exporting customers, changing payment settings, and refunds
  above a set amount.
- **SEC-019** The admin receives an email alert for a login from a new device or country, a 2FA change or a
  password change.
- **SEC-020** Only an Owner can reset another admin's 2FA, and the reason is logged. An Owner's own 2FA can be
  reset only with a recovery code. There is no backdoor.

### C. Customer authentication (SEC-021 – SEC-030)
- **SEC-021** Customer passwords are at least 10 characters, checked against the breached-password list and
  hashed with Argon2id (the same implementation as the admin).
- **SEC-022** Email and phone verification uses a 6-digit one-time code: expires in 10 minutes, at most 5
  attempts, single use, stored hashed.
- **SEC-023** Password reset uses a single-use token that expires in 30 minutes and is stored hashed. All
  sessions are revoked after a reset. Messages never reveal whether an account exists.
- **SEC-024** Login is rate-limited per account and per IP, with a CAPTCHA (for example Cloudflare Turnstile)
  after suspicious activity.
- **SEC-025** Guest checkout never creates a hidden account. Looking up a guest order needs the order number
  and the phone number, and is rate-limited.
- **SEC-026** Customer and admin identities live in completely separate tables and authentication systems. A
  customer session can never reach the admin.
- **SEC-027** Changing email or phone requires the current password and verification of the new value. The
  old email receives a notification.
- **SEC-028** Account deletion requires re-authentication and confirmation. Personal data is then anonymized
  according to the retention policy (orders are kept for accounting with personal data minimized).
- **SEC-029** Credential-stuffing defence: detect failed logins across many accounts from the same IP or
  network, then block and alert.
- **SEC-030** No "magic link" logins for admins at all. Customer verification messages never log the user in
  automatically.

### D. Session management (SEC-031 – SEC-040)
- **SEC-031** Sessions are server-side, with random 256-bit IDs stored hashed in the database, so every
  session can be revoked.
- **SEC-032** Cookies are `HttpOnly`, `Secure`, `Path=/` and use the `__Host-` prefix. `SameSite=Lax` for the
  store and `SameSite=Strict` for the admin.
- **SEC-033** Admin cookies belong only to `admin.[DOMAIN]`. Store cookies are never shared with the admin
  (no parent-domain cookies).
- **SEC-034** The session ID is rotated on login, after 2FA and on any privilege change (prevents session
  fixation).
- **SEC-035** Admin sessions time out after 30 minutes idle and 12 hours in total. Customer sessions last 24
  hours, or 30 days with "remember me".
- **SEC-036** Logout invalidates the session on the server. "Log out of all sessions" is available to admins
  and customers.
- **SEC-037** An active-sessions list shows device, IP, approximate location and last activity, with
  revocation for each session.
- **SEC-038** Sessions are revoked automatically on password change, 2FA reset, role change or account
  disable.
- **SEC-039** Session tokens never appear in URLs, logs or analytics.
- **SEC-040** An admin session that suddenly changes country or browser must re-authenticate.

### E. Authorization and access control (SEC-041 – SEC-050)
- **SEC-041** Deny by default. Every admin page, server action and API checks authentication **and**
  permission on the server through one central function (for example `requirePermission('orders.update')`).
- **SEC-042** Role-based access (Owner, Manager, Staff, Viewer) with granular permissions. The permission
  matrix is documented and covered by tests.
- **SEC-043** Object-level authorization: every query for customer data filters by the logged-in customer's
  ID. Tests try to open another customer's order, address or wishlist and must receive "not found".
- **SEC-044** Function-level authorization: Staff cannot call Owner-only actions, even with hand-crafted
  requests. Tested.
- **SEC-045** Mass-assignment protection: every create and update uses an explicit list of allowed fields
  (zod). Role, price, status and owner ID are never accepted from the client unless permitted.
- **SEC-046** URLs use non-sequential identifiers (UUID or ULID) for orders, customers and invoices. A visible
  order number alone is never enough to view an order.
- **SEC-047** Admins cannot raise their own role or edit a higher role. At least one Owner must always exist,
  and the last Owner cannot be removed.
- **SEC-048** Staff see masked customer data unless they have the `customers.view_full` permission. Full
  exports are Owner-only and logged.
- **SEC-049** Draft, hidden and scheduled products and collections never appear in store pages, APIs, search
  or the sitemap before their publish time. Tested.
- **SEC-050** Next.js Server Actions are treated as public endpoints: each one validates input,
  authenticates and authorizes on its own.

### F. Input validation and injection prevention (SEC-051 – SEC-060)
- **SEC-051** All input is validated on the server with zod (type, length, format, range). Unknown fields are
  rejected.
- **SEC-052** The database is accessed only through Prisma's parameterized queries. Raw SQL is forbidden,
  except reviewed `$queryRaw` tagged templates. `$queryRawUnsafe` and string concatenation are never used.
- **SEC-053** Phone numbers must match the Kuwait format (+965, 8 digits). Emails are validated with a length
  limit. Names have length limits and are Unicode-safe.
- **SEC-054** Rich text (descriptions, content pages) is sanitized on the server with an allow-list
  sanitizer. Only basic tags; no scripts, styles or event handlers. Links get
  `rel="noopener noreferrer"`.
- **SEC-055** Slugs allow only `a-z`, `0-9` and `-`, and must be unique. Redirects go only to internal paths
  (no open redirects; `?next=` style parameters are validated).
- **SEC-056** CSV import validates every row and limits file size and row count. CSV export neutralizes
  spreadsheet formula injection: cells starting with `=`, `+`, `-` or `@` are prefixed with `'`.
- **SEC-057** User input is never passed to shell commands, file paths, `eval`, `new Function` or template
  engines.
- **SEC-058** Server-side request forgery protection: the server never fetches a URL supplied by a user. If
  "import image from URL" is ever added, it uses a host allow-list and blocks private IP ranges.
- **SEC-059** Search input has a length limit and uses parameterized queries. Regular expressions are never
  built from user input (prevents ReDoS).
- **SEC-060** Text is normalized to Unicode NFC, control characters are rejected and inputs are trimmed.

### G. Output encoding, XSS and browser security headers (SEC-061 – SEC-070)
- **SEC-061** React's automatic escaping is relied on. `dangerouslySetInnerHTML` is used only for sanitized
  rich text, in one reviewed component.
- **SEC-062** Store Content-Security-Policy with nonces: `default-src 'self'`; `script-src 'self'
  'nonce-…'` (plus the payment gateway, on checkout only, if required); `object-src 'none'`;
  `base-uri 'self'`; `frame-ancestors 'none'`; `form-action 'self'` plus the gateway;
  `upgrade-insecure-requests`.
- **SEC-063** The admin CSP is stricter still: no third-party scripts at all.
- **SEC-064** `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`, enabled once HTTPS is
  confirmed on every subdomain.
- **SEC-065** `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and a
  `Permissions-Policy` that disables camera, microphone, geolocation and so on (payment features only where
  needed).
- **SEC-066** Clickjacking protection on both apps: `frame-ancestors 'none'` and `X-Frame-Options: DENY`.
- **SEC-067** `Cross-Origin-Opener-Policy: same-origin`, and `Cross-Origin-Resource-Policy: same-site` where
  compatible.
- **SEC-068** No analytics or tracking scripts in the admin. Store scripts are kept to a short documented
  list, and any external script uses Subresource Integrity.
- **SEC-069** Fonts and icons are self-hosted. No public CDNs are loaded at runtime.
- **SEC-070** User-written text (names, notes, gift messages) is always shown as plain text, including in
  emails and PDF invoices (HTML-escaped in templates).

### H. CSRF, CORS and request integrity (SEC-071 – SEC-080)
- **SEC-071** CSRF protection on every state-changing request: SameSite cookies, an Origin/Referer check and a
  CSRF token for forms and route handlers. Configure the Next.js Server Actions origin check
  (`allowedOrigins`).
- **SEC-072** State-changing actions never use GET.
- **SEC-073** CORS: no wildcards. The store API allows only the store's origin, and the admin API only the
  admin's origin. Credentials only for exact origins.
- **SEC-074** Host header validation: each app answers only on its configured domain and rejects unknown Host
  headers.
- **SEC-075** Idempotency keys on order placement and payment start, so a double click or retry never creates
  two orders.
- **SEC-076** Request size limits: JSON bodies up to 1 MB. Uploads have their own limits.
- **SEC-077** Webhook endpoints skip CSRF checks only because they verify the gateway's signature (SEC-093).
- **SEC-078** Destructive admin actions (deleting a collection, refunds, removing staff) need an explicit
  confirmation step.
- **SEC-079** Invoice downloads and staff invitation links use time-limited, single-use signed URLs.
- **SEC-080** Race conditions on discount use and stock are prevented with database transactions, unique
  constraints and row locks.

### I. API security (SEC-081 – SEC-090)
- **SEC-081** The store and the admin have separate API surfaces. Admin endpoints are not deployed in the
  store app at all.
- **SEC-082** The design document reviews every endpoint group against the OWASP API Security Top 10.
- **SEC-083** Every list endpoint is paginated with a maximum page size (for example 50). Nothing returns
  "everything".
- **SEC-084** Responses contain only the fields that are needed (DTOs). Password hashes, tokens, cost prices,
  internal notes and other customers' data are never sent to the store.
- **SEC-085** One consistent error format, with no stack traces and no internal details.
- **SEC-086** Unused endpoints are removed. API contracts are stable.
- **SEC-087** An endpoint inventory (`docs/API_INVENTORY.md`) lists each endpoint with its authentication and
  permission. Tests confirm that every admin endpoint rejects unauthenticated calls.
- **SEC-088** No debug or introspection endpoints in production. Prefer not to use GraphQL at all.
- **SEC-089** Business abuse limits: a maximum quantity per item per order, a maximum number of orders per
  phone number per hour, and a maximum number of discount-code attempts.
- **SEC-090** The health-check endpoint returns only a status: no versions and no environment details.

### J. Payments and checkout integrity (SEC-091 – SEC-100)
- **SEC-091** Card data is never collected, processed or stored on our servers. Customers pay on the
  gateway's hosted page, which keeps the PCI scope minimal (SAQ A level).
- **SEC-092** The order total is calculated on the server from the database. The amount sent to the gateway
  comes from the server-side order record, never from the browser.
- **SEC-093** An order is marked paid **only** after server-to-server verification: a valid webhook signature
  (HMAC) and/or a call to the gateway's payment-status API with our secret key. Redirect parameters alone are
  never trusted.
- **SEC-094** Before marking an order paid, check that the amount, the currency (KWD) and the order reference
  in the gateway response match the order exactly.
- **SEC-095** The webhook handler is idempotent (processed event IDs are stored) and protected against replay
  (a timestamp tolerance, where the gateway supports it).
- **SEC-096** The order status follows a server-side state machine with only valid transitions (for example,
  Cancelled can never become Paid without a verified payment).
- **SEC-097** Refunds can only be made by permitted roles, need re-authentication above a set amount, are
  logged with before and after values, and can never exceed the amount captured.
- **SEC-098** Gateway secret keys exist only in server environment variables, and live keys only in
  production. Key rotation is documented.
- **SEC-099** Fraud signals (many failed payments, mismatched details, unusual quantities) put an order on
  manual review. Cash-on-delivery limits per order and per phone number.
- **SEC-100** Payment pages and payment links use HTTPS, and payment links for manual orders expire.

### K. File upload and media security (SEC-101 – SEC-110)
- **SEC-101** Only admins with the upload permission can upload. Customers cannot upload files.
- **SEC-102** Allowed types: JPEG, PNG, WebP, AVIF and MP4. The type is checked from the file's magic bytes,
  not its extension or the browser's MIME type.
- **SEC-103** Size limits: images up to 15 MB, videos up to 100 MB, plus pixel-dimension limits.
  Decompression bombs are rejected.
- **SEC-104** Every image is re-encoded on the server (for example with sharp). This strips EXIF and GPS
  metadata and any hidden content, and generates the resized versions.
- **SEC-105** SVG uploads are not allowed (XSS risk). The brand SVGs are part of the code, not uploads.
- **SEC-106** Files are stored in object storage, not on the app server, with random names (UUID). Original
  file names are never used as paths.
- **SEC-107** Only the app can write to the storage bucket. Published images are public through the CDN;
  draft images are served only through signed URLs.
- **SEC-108** Media is served from a separate subdomain (for example `media.[DOMAIN]`) with the correct
  `Content-Type`.
- **SEC-109** Direct-to-storage uploads use short-lived pre-signed URLs, restricted to the allowed type and
  size.
- **SEC-110** Uploads go through a malware-scanning hook (for example ClamAV) where possible, and at minimum
  the re-encoding in SEC-104.

### L. Data protection and privacy (SEC-111 – SEC-120)
- **SEC-111** A data inventory (`docs/DATA_INVENTORY.md`): what personal data is stored, why, where, and for
  how long.
- **SEC-112** Collect the minimum: no civil ID numbers, no birth dates unless needed, and never card data.
- **SEC-113** TLS 1.2 or higher everywhere (TLS 1.3 preferred), including connections to the database and
  storage.
- **SEC-114** Encryption at rest for the database and backups, plus application-level encryption for the
  most sensitive fields (2FA secrets, gateway tokens), with the keys in a secrets manager.
- **SEC-115** 2FA secrets, recovery codes, reset tokens and one-time codes are stored hashed or encrypted,
  never in plain text.
- **SEC-116** Retention (configurable): abandoned carts deleted after 30 days, verification codes after they
  expire, security logs kept 12 months, contact messages 24 months.
- **SEC-117** The privacy policy explains how data is used. Only essential cookies by default; a notice
  before any non-essential cookie is set.
- **SEC-118** Customers can download their data and request deletion (through the account or an admin
  workflow, which is logged).
- **SEC-119** Personal data never goes into logs. Phones and emails are masked. Passwords, tokens, one-time
  codes, full addresses and personal payment data are never logged.
- **SEC-120** *(owner task)* Confirm compliance with Kuwaiti data-protection and e-commerce rules with a
  legal adviser before launch.

### M. Secrets and configuration (SEC-121 – SEC-130)
- **SEC-121** No secrets in code, git history, browser bundles, logs or error messages. Secret scanning
  (Gitleaks) runs in CI and in a pre-commit hook.
- **SEC-122** Only `NEXT_PUBLIC_` variables reach the browser, and none of them is secret. A test checks that
  the build output contains no secret values.
- **SEC-123** Secrets live in the hosting provider's encrypted secret store. `.env` files are git-ignored, and
  `.env.example` contains placeholders only.
- **SEC-124** Each environment has its own secrets. Production secrets are accessible only to the Owner or the
  deployer.
- **SEC-125** A documented procedure for rotating every secret, followed after any staff change or suspected
  leak.
- **SEC-126** Environment variables are validated at startup (zod). The app refuses to start if a secret is
  missing or weak (for example, a session secret shorter than 32 bytes).
- **SEC-127** In production: debug mode, verbose errors, public source maps and test routes are all off.
- **SEC-128** There are never default credentials. A seed admin exists only in development. The first
  production Owner is created with a one-time command-line script.
- **SEC-129** Third-party API keys have the least privilege possible (for example, the email key can only
  send; the storage key can only reach one bucket).
- **SEC-130** Every change to admin settings is logged with before and after values.

### N. Database security (SEC-131 – SEC-140)
- **SEC-131** The database is not reachable from the public internet (private network, or an IP allow-list
  plus TLS) and uses a strong, unique password.
- **SEC-132** Separate database users: the app user can only read and write the tables it needs (no DROP or
  ALTER). A migration user is used only during deploys.
- **SEC-133** Migrations are reviewed and committed. No automatic destructive migrations in production.
- **SEC-134** Unique constraints and foreign keys enforce integrity (unique slugs, unique order numbers,
  per-customer discount limits).
- **SEC-135** Transactions and row locks protect stock and discount counts from race conditions.
- **SEC-136** Products with orders are archived, never deleted. Orders are never hard-deleted.
- **SEC-137** The audit-log table is append-only for the app's database user (no UPDATE or DELETE
  permission).
- **SEC-138** Query timeouts and connection-pool limits protect against resource exhaustion.
- **SEC-139** Consider Postgres Row-Level Security on customer-owned tables as an extra layer, and document
  the decision.
- **SEC-140** The Prisma client runs only on the server. The database URL is never exposed to the browser.

### O. Logging, monitoring and alerting (SEC-141 – SEC-150)
- **SEC-141** Structured JSON logs with request ID, user ID (not personal data), route, status and latency.
- **SEC-142** Security events are logged: successful and failed logins, 2FA events, password resets,
  permission denials, role changes, exports, refunds, payment-verification failures, webhook-signature
  failures and rate-limit blocks.
- **SEC-143** The admin activity log (Section 6.15) cannot be changed, and the Owner can view it.
- **SEC-144** Central error monitoring (for example Sentry) with personal data scrubbed.
- **SEC-145** Email alerts to the Owner for: repeated failed admin logins, an admin login from a new country,
  2FA disabled or reset, a role escalation, a spike in payment failures or server errors, and
  webhook-signature failures.
- **SEC-146** Uptime monitoring for the store, the admin and checkout, with alerts on downtime.
- **SEC-147** Logs are protected from tampering, kept 12 months, and access to them is restricted.
- **SEC-148** All servers use synchronized UTC time so logs can be correlated.
- **SEC-149** Log injection is prevented: newlines and control characters in logged user input are escaped.
- **SEC-150** A weekly security summary on the Owner's dashboard: failed logins, blocked IPs, new devices.

### P. Rate limiting, bots and abuse (SEC-151 – SEC-160)
- **SEC-151** Rate limits (shared store such as Redis) on login, sign-up, sending and checking one-time codes,
  password reset, checkout, discount-code checks, order lookup, the contact form and search.
- **SEC-152** CAPTCHA (Cloudflare Turnstile) on sign-up, the contact form, order lookup, and after suspicious
  login activity. Not on every page.
- **SEC-153** One-time-code sending is limited per phone, per email and per IP (prevents SMS and email
  bombing), with a cost cap.
- **SEC-154** A web application firewall and bot protection in front of both apps (for example Cloudflare),
  with managed rules against OWASP Top 10 attacks.
- **SEC-155** Discount-code brute-force protection: attempts limited per session and IP, and codes long enough
  that they can't be guessed.
- **SEC-156** Stock hoarding protection: cart reservations are limited in time and in quantity per customer.
- **SEC-157** Scraping control: sensible rate limits on product endpoints and no bulk-export endpoints in the
  store.
- **SEC-158** Spam filtering and a hidden honeypot field on the contact form.
- **SEC-159** Rate-limited requests receive `429` with a `Retry-After` header and no extra information.
- **SEC-160** The Owner can block an IP address, phone number or email from the admin, with an expiry date.

### Q. Infrastructure, network and deployment (SEC-161 – SEC-170)
- **SEC-161** HTTPS only. HTTP redirects to HTTPS, and certificates renew automatically.
- **SEC-162** **An extra gate in front of the admin login:** Cloudflare Access (Zero Trust, with an email
  one-time code or SSO) or an IP allow-list, so the public internet cannot even reach the admin login page.
- **SEC-163** The admin subdomain is never linked and is excluded from search engines (`noindex`, robots
  disallow). This is an extra layer only; security never depends on the address being secret.
- **SEC-164** DNS: DNSSEC on, a CAA record that limits which certificate authorities can issue certificates,
  and a registrar account with 2FA and registrar lock.
- **SEC-165** Email domain protection: SPF, DKIM and DMARC (`p=reject` after testing), so attackers cannot
  send fake Fine Lady emails.
- **SEC-166** If Docker is used in production, containers run as non-root on minimal base images, and images
  are scanned (Trivy).
- **SEC-167** *(owner task)* Separate production and staging accounts or projects, least-privilege access for
  collaborators, and **2FA on every account**: hosting, GitHub, storage, payment gateway, email provider,
  domain registrar and Instagram.
- **SEC-168** CI/CD: a protected main branch, required checks (tests, lint, scans) before deploy, deploys only
  from CI, no manual uploads.
- **SEC-169** DDoS protection through the CDN/WAF, and static assets cached at the edge.
- **SEC-170** Infrastructure documented in `docs/INFRASTRUCTURE.md`, including who has access to what.

### R. Dependencies and supply chain (SEC-171 – SEC-180)
- **SEC-171** The lockfile (`pnpm-lock.yaml`) is committed, and CI installs with `--frozen-lockfile`.
- **SEC-172** Dependency vulnerability scanning in CI (`pnpm audit` plus Dependabot, Snyk or OSV). High and
  critical findings fail the build.
- **SEC-173** Keep dependencies few. Before adding one, check its maintenance, popularity and licence.
- **SEC-174** GitHub Actions are pinned to commit SHAs, and the workflow token has the least permissions
  possible.
- **SEC-175** Install scripts are allowed only for an approved list of packages (pnpm
  `onlyBuiltDependencies`).
- **SEC-176** Static analysis in CI (Semgrep with OWASP and Next.js rules, and/or CodeQL). High findings fail
  the build.
- **SEC-177** Secret scanning (Gitleaks) on every push, plus one scan of the full history.
- **SEC-178** A software bill of materials (SBOM, CycloneDX) is generated for each release.
- **SEC-179** Next.js, React, Prisma and Node stay on supported versions with a monthly update routine.
  Security patches are applied within 7 days, critical ones within 48 hours.
- **SEC-180** Container and operating-system package scanning (Trivy) where it applies.

### S. Error handling, resilience, backups and recovery (SEC-181 – SEC-190)
- **SEC-181** Friendly, branded, bilingual error pages. Users never see stack traces, SQL or file paths.
- **SEC-182** Fail securely: if a permission check, payment verification or stock check errors, the action is
  refused, never allowed.
- **SEC-183** Automatic daily database backups with point-in-time recovery, encrypted and stored separately
  from production.
- **SEC-184** Media storage backed up (bucket versioning on).
- **SEC-185** A documented restore procedure, tested once before launch and then every quarter.
- **SEC-186** An incident response plan (`docs/INCIDENT_RESPONSE.md`): who to contact, how to rotate keys,
  revoke sessions, switch on maintenance mode and notify customers.
- **SEC-187** A maintenance-mode switch for the Owner that shows a branded page on the store while the admin
  stays available.
- **SEC-188** Background jobs (emails, scheduled publishing, reservation expiry) retry with backoff and are
  idempotent. Order emails use an outbox pattern.
- **SEC-189** If the email provider fails, orders still complete and the emails are retried later.
- **SEC-190** Every outbound call (gateway, email, storage) has a timeout and circuit breaking.

### T. Security testing and verification (SEC-191 – SEC-200)
- **SEC-191** Unit tests for pricing, discounts, stock, permissions and the order state machine.
- **SEC-192** Integration tests for every admin endpoint: unauthenticated returns 401 or redirects to login;
  the wrong role returns 403.
- **SEC-193** Playwright security tests: opening another customer's order, changing prices in the browser,
  abusing discount stacking, opening admin pages without logging in, a CSRF attempt from another origin, and
  an open-redirect attempt. All must fail safely.
- **SEC-194** An automated OWASP ZAP baseline scan against staging in CI. High and medium findings are fixed.
- **SEC-195** Tests check the exact security headers on store and admin responses.
- **SEC-196** Upload tests: an executable renamed to `.jpg` is rejected, an oversized file is rejected, SVG is
  rejected, and EXIF data is stripped.
- **SEC-197** Webhook tests: an invalid signature is rejected, a replayed event is ignored, and an amount
  mismatch does not mark the order paid.
- **SEC-198** Rate-limit tests: login and one-time-code endpoints return 429 after the threshold.
- **SEC-199** Before launch, a manual review against the OWASP ASVS Level 2 checklist, with the results
  recorded in `SECURITY_CONTROLS.md`.
- **SEC-200** *(owner task)* Before going live with real customers, an independent penetration test by a
  qualified tester, and every high or critical finding fixed.

---

## 10. `SECURITY_CONTROLS.md` format

Create this file in Milestone 1 and update it in every milestone:

```markdown
| ID | Control (short) | Status | Implemented in | Verified by | Notes |
|---|---|---|---|---|---|
| SEC-093 | Paid only after server-side gateway verification | Done | packages/core/payments/verify.ts:42 | e2e/payments.spec.ts "amount mismatch not paid" | |
| SEC-120 | Legal review (owner task) | Owner task | — | — | Waiting for owner |
```

Allowed statuses: **Done**, **Partial** (explain what is missing), **N/A** (explain why), **Owner task**.
At the end of each milestone, report how many controls are Done, Partial, N/A and Owner task.

---

## 11. Testing and quality

- Unit and integration tests (Vitest) for all business logic.
- End-to-end tests (Playwright) on an iPhone-size viewport and a desktop viewport, in Arabic (RTL) and
  English.
- Accessibility checks (axe) on the main pages.
- Lighthouse CI on the home, collection and product pages.
- Seed script with realistic **fake** data: two collections, about 12 placeholder products with variants,
  fake customers and orders.

---

## 12. Out of scope (for now)

Mobile apps, multiple vendors, loyalty points, live chat, Instagram API integration, AI features,
international shipping (Kuwait only at launch), multiple currencies.

---

## 13. Milestones (stop after each one and wait for approval)

**M1 — Foundation and design system**
Monorepo, database, design tokens, fonts, logo SVGs, store layout (header and footer in RTL and LTR), admin
login with 2FA, the roles foundation, security headers, CI with scans, `SECURITY_CONTROLS.md`.
*Test:* an admin logs in with 2FA; the store shell looks right in Arabic and English on a phone.

**M2 — Collections and products**
Admin collections (create, rename, reorder, schedule), products with variants and images, media library.
Store home sections, collection page, product page. Seed "Ramadan 2027" and "Winter Collection".
*Test:* rename "Winter Collection" in the admin and see the new name in the store; add a product with images
and see it appear in the right collection.

**M3 — Bag, checkout and payments**
Bag, checkout with a Kuwait address, delivery zones, cash on delivery, gateway in sandbox mode, webhook
verification, order emails, orders in the admin.
*Test:* place an order and see it in the admin with the customer's details; a price changed in the browser is
rejected; both the payment-success and payment-failure paths work.

**M4 — Accounts and customers**
Customer accounts, one-time-code verification, order tracking, wishlist, back-in-stock, customers section in
the admin, discounts.

**M5 — Content, reports and staff**
Homepage editor, content pages, reports, inbox, staff and roles, activity log, owner notifications.

**M6 — Hardening and launch readiness**
All 200 controls verified, ZAP scan, backup and restore test, performance and accessibility pass, deployment
guide, launch checklist.

---

## 14. Acceptance tests (must pass before launch)

1. A product added in the admin appears in the right collection in the store.
2. Renaming a collection in the admin changes its name everywhere in the store (menu, home, page title).
3. A scheduled collection appears automatically at its publish date and disappears at its unpublish date.
4. A customer adds a product to the bag, checks out, pays in sandbox, and the order appears in the admin with
   the customer's details.
5. Opening any admin page without logging in is refused.
6. A Staff user cannot do Owner-only actions, even with direct requests.
7. A customer cannot open another customer's order.
8. Changing a price or total in the browser does not change what the customer is charged.
9. An order is never marked paid without verified confirmation from the gateway.
10. Login and one-time-code endpoints are rate-limited.
11. The store works well inside Instagram's in-app browser on iPhone and Android.

---

## 15. Owner tasks (not code)

- Buy the domain; open a merchant account with the payment gateway; choose hosting and an email provider.
- Provide high-resolution brand images and a logo file (SVG or transparent PNG) if available.
- Turn on 2FA for every business account (SEC-167).
- Legal review of the policies (SEC-120).
- Independent penetration test before launch (SEC-200).
