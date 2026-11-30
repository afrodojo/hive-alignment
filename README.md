# 🛡️ HIVE Alignment

**Zero-Knowledge Personal Operating Cockpit for Doctoral Research, Biometric-Gated Training, Faith Practice & Cognitive Sovereignty**

[![Live PWA](https://img.shields.io/badge/Live_Cockpit-hive--align.eds--360.com-10b981?style=for-the-badge)](https://hive-align.eds-360.com/)
[![Security](https://img.shields.io/badge/Encryption-AES--GCM--256-3b82f6?style=for-the-badge)](#zero-knowledge-security--privacy)
[![Telemetry](https://img.shields.io/badge/Wearables-WHOOP_5.0_%7C_Garmin_%7C_Fitdays-8b5cf6?style=for-the-badge)](#automated-wearable-telemetry--biometrics)

**HIVE Alignment** is an offline-capable Progressive Web App (PWA) hosted on GitHub Pages that unifies physiological recovery telemetry, doctoral knowledge synthesis, prayer-anchored daily execution, and autonomic mental health protocols inside a client-side **AES-GCM-256** encrypted vault.

---

## ✨ Core Architecture & Modules

### 1. Automated Wearable Telemetry & Biometrics
* **WHOOP 5.0 API v2 Integration:** Headless 4-hour GitHub Actions worker (`scripts/sync_wearables.py`) pulls live Recovery Score, HRV (RMSSD), Resting Heart Rate, Day Strain, and exact overnight Sleep Stages (`REM`, `Deep`, `Light`). Includes automatic OAuth2 `refresh_token` rotation via GitHub Actions Secrets API (`GH_PAT`).
* **Garmin Tactix 7 Pro (Connect+ / IQ):** Tracks Training Readiness, Body Battery, VO2 Max, Acute-to-Chronic Workload Ratio (ACWR), and tactical GPS sessions while persisting `GARMIN_TOKENSTORE` to eliminate SSO rate-limit retries.
* **Fitdays Smart Scale Biometrics:** Tracks total weight, body fat %, fat-free mass, skeletal muscle %, visceral fat, BMR, and intracellular hydration—protected against automated overwrite by Garmin body composition syncs.
* **HRV-to-Mastery Correlation Analytics:** Plots biometric recovery gates alongside weekly 3Q active-recall mastery and deep-work capacity.

### 2. Adaptive 4-Day PHUL Hypertrophy & Recovery Engine
* **Biometric Auto-Regulation:** Dynamically scales workout sets, reps, rest intervals, and exercise selection based on live WHOOP recovery gates:
  * **Green Gate (`> 66%`):** Full progressive overload (`4 × 12–15`, `RPE 7.5–8`).
  * **Yellow Gate (`34%–65%`):** Controlled eccentric tempo (`3 × 10`, `-10%` load, `+30s` rest).
  * **Red Gate (`< 33%`):** Restorative swap to Zone 2 Ergometer Rowing / Supported Incline Walking (`< 135 BPM`), rotator cuff / scapular mobility, and 20-minute percussive recovery.
* **4-Day Power Hypertrophy Upper Lower (PHUL) + Shoulder/Back Specialization:** Targets chest, back, weak-point rotator cuff/lower traps, arms, quads, hamstrings, calves, and core twice weekly.
* **Inline Anatomical Infographics & Video Theater:** Offline anterior/posterior SVG muscle activation maps, 3-phase biomechanical execution breakdowns, custom YouTube video pinning, and hands-free **Voice Coach** (`WakeLock` + `MediaSession`).

### 3. Doctoral Literature Matrix & Zero-Knowledge Local AI
* **On-Device Browser AI (`Summarizer` & `LanguageModel` APIs):** Uses local Chrome/Edge models (Gemini Nano / Phi) to distill papers, books, and notes directly on local hardware without transmitting plaintext externally, with automatic deterministic fallback on mobile devices.
* **OpenAlex 500M+ Citation-Graph Explorer:** Queries `api.openalex.org/works` to surface high-impact citing literature, reconstruct abstracts, and ingest sources directly into your study queue.
* **Psycuro Move 2 Blank-Page Generation & 3Q Recall:** Requires active memory reconstruction on a blank scratchpad before revealing 3-question active-recall drills.
* **Commute Audio/Video Synthesis:** Full lock-screen and steering-wheel media controls (`MediaSession`) plus offline script export.

### 4. Faith, Salat Schedule & *The Successful Man* Alignment
* **Live Salat Calculation & 10-Minute Pre-Prayer Lock-Screen Alerts:** Location-aware Fajr-to-Isha schedule with native PWA push notifications.
* **Authentic Qari Recitation & Classical Tafsir:** Streams Surah-level MP3 audio (`AlQuran Cloud CDN` — Alafasy, Al-Husary, Al-Minshawi) alongside Uthmani Arabic script, Sahih International translation, and **Tafsir Al-Muyassar**.
* **Daily Operating Matrix (`Salat × Omega Pillars × The Successful Man`):** Aligns **Manhood**, **Scholarship**, **Perseverance**, and **Uplift** across every prayer window from Fajr to Isha, paired with **30-Day / 90-Day / Legacy** goal horizons and **Seeker Study (Omega)** 3-minute rapid-fire line drills.

### 5. Focus Shield & Autonomic Mental Health Coping
* **Biometric-Gated "Rule of 3" Task Cap:** Throttles active daily outcomes (`3` on Green, `2` on Yellow, `1` on Red) and parks overflow tasks in a **Zeigarnik Open-Loop Parking Lot**.
* **Attention-Residue Email Shield:** Enforces two fixed communication windows (**11:30 AM Pre-Dhuhr** & **4:30 PM Post-Asr**).
* **Stanford Protocol 5-Minute Cyclic Sighing Pacer:** Visual and audio breathing pacer (`2s` nasal inhale + `1s` top-up + `5s` slow exhale) for rapid vagal down-regulation.
* **Offline WebAudio Ultradian Timer (`50:10`):** Local Brown Noise, Pink Noise, and `40 Hz` Gamma generator with screen Wake Lock.
* **Encrypted `Muhasabah` Journal:** Includes one-click **CBT Sabr Audit** and **Successful Man Daily Audit** templates.

---

## 🔐 Zero-Knowledge Security & Privacy

* **Client-Side Encryption:** All sensitive journal logs, personal goals, study notes, and decrypted telemetry are sealed locally using **Web Crypto API (`AES-GCM-256`)** with a user-held passphrase before syncing to cloud storage.
* **Automated Secret Rotation:** GitHub Actions workflows never store static wearable tokens in source code; rotated OAuth tokens are encrypted via `PyNaCl` sealed boxes and written directly to repository secrets.
* **Over-the-Air (OTA) PWA Updates:** Managed via `docs/sw.js` for instant caching and offline availability across iOS, Android, and Desktop.

---

## 🗂️ Repository Structure

```text
hive-alignment/
├── .github/
│   └── workflows/
│       └── sync-wearables.yml      # 4-hour automated Garmin & WHOOP cloud sync
├── docs/
│   ├── index.html                  # Single-file PWA cockpit UI, crypto & AI engines
│   ├── manifest.json               # PWA manifest for iOS/Android/Desktop install
│   └── sw.js                       # Service Worker for offline cache & OTA updates
├── scripts/
│   ├── sync_wearables.py           # Headless WHOOP v2 + Garmin Connect + Supabase sync
│   └── patch_*.py                  # Modular feature & UI upgrade scripts
├── AGENTS.md                       # Coding agent & security guidelines
└── Dockerfile                      # Containerized service configuration
```

---

## ⚙️ Automated Cloud Sync Setup (GitHub Secrets)

To enable unattended 4-hour wearable synchronization via `.github/workflows/sync-wearables.yml`, configure the following secrets under **Settings &rarr; Secrets and variables &rarr; Actions**:

| Secret Name | Purpose |
| :--- | :--- |
| `WHOOP_CLIENT_ID` | WHOOP Developer OAuth2 Client ID |
| `WHOOP_CLIENT_SECRET` | WHOOP Developer OAuth2 Client Secret |
| `WHOOP_REFRESH_TOKEN` | Initial `offline`-scoped WHOOP refresh token (auto-rotated every run) |
| `GARMIN_EMAIL` | Garmin Connect account email (fallback if tokenstore expires) |
| `GARMIN_PASSWORD` | Garmin Connect account password |
| `GARMIN_TOKENSTORE` | Base64-encoded Garmin OAuth session bundle (auto-persisted) |
| `SUPABASE_URL` | Supabase project REST endpoint |
| `SUPABASE_SERVICE_KEY` | Supabase service role key for telemetry patching |
| `GH_PAT` | GitHub Personal Access Token (`Secrets: Read & Write`) for secret rotation |

---

## 📱 PWA Installation & Local Development

1. **Install on Mobile or Desktop:**
   * **iOS / iPadOS (Safari):** Open [`https://hive-align.eds-360.com/`](https://hive-align.eds-360.com/) &rarr; **Share** &rarr; **Add to Home Screen**.
   * **Android / Windows / macOS (Chrome or Edge):** Open [`https://hive-align.eds-360.com/`](https://hive-align.eds-360.com/) &rarr; click **Install App** in the top cockpit bar.
2. **Apply Local Patches & Deploy:**
   ```powershell
   git add README.md docs/ scripts/
   git commit -m "docs: add comprehensive HIVE Alignment README"
   git push origin main
   ```