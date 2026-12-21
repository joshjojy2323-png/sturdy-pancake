# Farewell 2026 — Event Web App

A mobile-first, responsive web application for a school or college Farewell event with automatic equal team assignment (**Team A, B, C, D**), a shared real-time photo gallery with client-side compression, full-screen lightbox downloads, and a built-in printable QR code generator (`/admin`).

No build step or `node_modules` required — deploy directly to Vercel, Netlify, Cloudflare Pages, or any static host.

## Features

1. **QR Code Entry & Printable Poster (`/admin`)**
   - Built-in standards-compliant QR code generator (works completely offline with zero third-party API dependencies).
   - Editable deployed URL field so you can print the QR code for your custom domain before event day.
   - One-click **Download Poster (PNG)**, **Download QR (PNG)**, **Download SVG**, **Copy Link**, and **Print Poster**.
   - Live team balance dashboard, filterable student roster, and photo moderation.

2. **Clean Welcome & Name Input**
   - Warm, nostalgic golden-hour theme with Playfair Display + Plus Jakarta Sans typography and subtle drifting sparkles.
   - Single text input with whitespace trimming, empty-submission validation, and persistent `localStorage` session.

3. **Strict Equal Team Assignment (Team A, B, C, D)**
   - Automatically balances new students evenly across all 4 teams (`ORDER BY count ASC, team ASC`).
   - Case-insensitive lookup returns a student's existing team if they re-enter their name.
   - In Supabase mode, assignment runs inside a PostgreSQL transaction protected by `pg_advisory_xact_lock`, preventing race conditions when dozens of students scan the QR code simultaneously.

4. **Minimal Team Display**
   - After joining, shows **only** the student's name and their vibrant assigned team badge (**Team A** Sapphire, **Team B** Emerald, **Team C** Amber, **Team D** Rose) with a celebratory confetti burst on first join.

5. **Shared Real-Time Photo Gallery**
   - Mobile-friendly **Upload Photo** action offering direct **Camera Capture** (`capture="environment"`) and **Gallery Multi-Select**.
   - Automatic client-side Canvas image compression (max 1600px, JPEG optimized for fast mobile uploads).
   - Real-time gallery grid with full-screen lightbox (swipe/arrow navigation + **Download** button).

## Local Preview

```bash
python server.py
```

- Student app: `http://127.0.0.1:5173/`
- Admin & QR Code page: `http://127.0.0.1:5173/admin`

When Supabase credentials are blank, the app automatically runs in **Local Demo Mode** using **IndexedDB** (persistent photo blobs + students) and **BroadcastChannel** (real-time multi-tab sync).

## Connect Real-Time Multi-Device Backend (Supabase)

1. Create a free project at [supabase.com](https://supabase.com).
2. Open **SQL Editor**, paste the entire contents of `supabase/schema.sql`, and click **Run**.
3. Open **Project Settings → API** and copy your **Project URL** and **anon public key**.
4. Open `js/config.js` and fill in:
   ```js
   appUrl: "https://your-custom-domain.com",
   supabaseUrl: "https://YOUR_PROJECT.supabase.co",
   supabaseAnonKey: "YOUR_ANON_KEY",
   adminPin: "2026", // optional PIN for /admin
   ```
5. Deploy the folder to **Vercel**, **Netlify**, or **Cloudflare Pages** and attach your custom domain. SPA rewrite rules are already included (`vercel.json`, `netlify.toml`, `_redirects`).
