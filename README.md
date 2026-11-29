<div align="center">

# 🇺🇦 Довіра (Dovira) — Digital Public Services

**Government in your phone.**  
*A sleek, single-file, zero-build digital identity wallet, public service portal, and administrative citizen registry.*

[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)]()
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)]()
[![JavaScript](https://img.shields.io/badge/JavaScript-ES2024-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)]()
[![IndexedDB](https://img.shields.io/badge/Storage-IndexedDB%20%2F%20Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)]()

[Features](#-features) • [Quick Start](#-quick-start) • [Demo Accounts](#-demo-accounts) • [Architecture](#-architecture) • [Backend Switching](#-backend-switching)

</div>

---

## 📖 Overview

**Довіра (Dovira)** is a self-contained web application inspired by modern digital government platforms (like *Diia*). Built entirely in vanilla HTML, CSS, and JavaScript inside a **single file** (`index.html`), it delivers a complete mobile-first citizen wallet alongside a responsive desktop administrative registry—requiring **no build step, no bundler, and no backend server** out of the box.

---

## ✨ Features

### 📱 Citizen Wallet & Digital Documents
* **Interactive 3D Card Deck:** Swipe, drag, or use arrow keys (`←` `→`) to browse digital documents with realistic 3D flip animations and holographic shimmer effects.
* **11 Supported Document Types:** ID Card, Taxpayer Card (РНОКПП), Driver's Licence, Vehicle Registration, International Passport, Student ID, Pension Certificate, Military Registration Document, IDP Certificate (ВПО), Electronic Medical Record, and Birth Certificate.
* **Smart Eligibility Engine:** Automatically validates age, gender, and prerequisite rules before allowing citizens to request new documents.
* **Dynamic QR & Barcode Verification:** Generates live, time-expiring (3-minute countdown) QR verification tokens and deterministic barcodes on the back of every card.
* **Family & Children Profiles:** Adult citizens can add children under 18 and manage their documents directly from the wallet.
* **Official-Style PDF Extracts:** Generate and download watermarked A4 PDF extracts (`pdfMake` / `jsPDF` with HTML fallback) for any document or approved certificate.

### 🏛️ Public Services & Activity Feed
* **10 Public Services Across 4 Categories:**
  * *Support & Statuses:* eSupport (єПідтримка), IDP Certificate (ВПО)
  * *Certificates & Extracts:* Criminal Record Extract, Income Statement, Residence Registration, Document Replacement
  * *Business & Taxes:* Sole Proprietor (ФОП) Registration, Tax Payments
  * *Transport & Fines:* Traffic Fine Payments, Temporary Vehicle Sharing
* **Instant vs. Moderated Workflows:** Automated services issue verifiable certificates immediately; complex requests queue for registry review with step-by-step timelines.
* **Verification Simulator:** Built-in QR link/token decoder and local **SHA-256** file hash calculator.

### 🛡️ Registry & Admin Dashboard
* **1,200+ Deterministic Citizens:** Pre-seeded with a realistic, searchable database of 1,200+ citizens.
* **Full CRUD & Moderation:** Search by name, Tax ID, passport, or licence; inspect profiles; issue documents; approve/reject service requests; and manage account flags/appeals.
* **Analytics & Audit Logs:** Visual demographic breakdowns, document adoption stats, and a persistent audit log of citizen and admin actions.
* **Data Portability:** Import/Export citizen records and requests in **JSON** and **CSV** formats.

### 🔐 Security, UX & Localization
* **Authentication & Quick Unlock:** PBKDF2-SHA256 password hashing, 4-digit PIN lock (with auto-lock after 2 minutes of inactivity), and WebAuthn / Passkey biometric demo support.
* **Bilingual UI (🇺🇦 UK / 🇬🇧 EN):** Instant one-click language toggle with live DOM translation.
* **Adaptive Theming:** Smooth Light, Dark, and System-synced themes.
* **Responsive Design:** Mobile app layout with bottom navigation bar on phones; multi-column grid and wide registry tables on desktop.

---

## 🚀 Quick Start

Because **Довіра** is a zero-build single-file application, getting started takes seconds:

1. **Clone or download** the repository:
   ```bash
   git clone https://github.com/your-username/dovira.git
   cd dovira
   ```
2. **Open `index.html`** directly in any modern browser—or serve it locally for WebAuthn/Passkey testing:
   ```bash
   npx serve .
   # or
   python3 -m http.server 8080
   ```

---

## 🔑 Demo Accounts

You can log in with one click using the demo buttons on the welcome screen, or use the credentials below:

| Role | Email | Password | Notes |
| :--- | :--- | :--- | :--- |
| **Citizen** | `olena@demo.ua` | `demo1234` | Verified citizen with 6 pre-loaded documents |
| **Citizen** | `bohdan@demo.ua` | `demo1234` | Custom seed citizen (Odesa) |
| **Admin** | `admin@demo.ua` | `admin1234` | Full access to both the Citizen App and Registry |
| **Admin** | `kate@demo.ua` | `demo1234` | Custom seed administrator (Lviv) |

> **Tip:** Press `/` while in the Registry view to jump straight to search, or `Esc` to close any modal.

---

## 🏗️ Architecture

```text
index.html
├── Styles (CSS Custom Properties, Light/Dark Themes, 3D Card Transforms, Responsive Grids)
├── External CDN Libraries
│   ├── qrcode-generator (Client-side QR SVG rendering)
│   └── pdfMake + jsPDF (A4 PDF extract generation)
└── Application Script
    ├── DatabaseAdapter Layer (LocalSeedAdapter via IndexedDB + SupabasePostgresAdapter)
    ├── Deterministic Seed & Rules Engine (1,200+ citizens, age/prerequisite validation)
    ├── Crypto & Auth Module (Web Crypto API PBKDF2, SHA-256, WebAuthn Passkeys)
    ├── Citizen Views (Feed, 3D Document Deck, Service Wizard, Menu)
    ├── Admin Registry (Citizen Table, Request Queue, Audit Log, Analytics)
    └── Live Bilingual Translator (Ukrainian <-> English)
```

---

## 🔌 Backend Switching

By default, all changes persist locally in your browser via **IndexedDB** (with `localStorage` fallback). To connect a live **Supabase (PostgreSQL)** backend:

1. Open `index.html` and locate the config block near the top of the `<script>` tag:
   ```javascript
   const DB_PROVIDER = 'supabase'; // Switch from 'local' to 'supabase'
   const SUPA = {
     url: 'https://your-project.supabase.co',
     key: 'your-anon-public-key'
   };
   ```
2. Ensure your Supabase instance contains `users`, `requests`, and `audit_logs` tables matching the schema comments in `SupabasePostgresAdapter`.

---

## ⚠️ Disclaimer

This project is a **demonstration prototype** created for educational and portfolio purposes. Digital documents, QR tokens, WebAuthn flows, and PDF extracts generated by this application are **not** official government documents and do not use server-side cryptographic signatures.

---

<div align="center">
  <sub>Built with ❤️ in Ukraine</sub>
</div>