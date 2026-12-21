# HANDOFF — MuseDeck (multi-akun Muse untuk Android & Windows)

> Dokumen ini buat **agent berikutnya** yang mau lanjut kerja project ini.
> Baca dulu bagian 1–3 sebelum ngoprek kode.
> Terakhir diupdate: 22 Des 2026.

---

## 1. Apa ini & untuk siapa

**MuseDeck** = fork pribadi dari `ldjx7/multi-agent-account-manager`
(Tauri 2 / Rust + web, aplikasi multi-akun untuk AI web: Muse, Hark, Cue, ChatGPT Dot, Gemini, Xiaodou).
Tujuannya: versi **bahasa Indonesia**, **tema & UI sendiri**, **fokus Muse**, build **Android dulu**.

Pemilik: **mutz555** (akun GitHub).

### Konteks pengguna (memengaruhi keputusan desain)
- Pengguna punya beberapa akun Muse.ai (semua free tier) dengan jadwal reset kuota berbeda.
- **Jangan** memasukkan akun bot Discord/VPS ke app ini: cookie sesi bisa dirotasi oleh app dan membuat sesi bot di VPS basi. Akun bot tidak boleh disimpan di app Android.
- Detail operasional (host, kredensial, daftar akun) sengaja tidak ditulis di repo.

---

## 2. Repo & Git

| Item | Nilai |
|---|---|
| Repo | `https://github.com/mutz555/musedeck` |
| Clone lokal | `D:\Projects\musedeck` |
| Upstream | `ldjx7/multi-agent-account-manager` — repo & akun upstream sudah 404 (dihapus/takedown 22 Des 2026). Snapshot v0.9.11 di-import sebagai commit awal. |
| Base versi | **v0.9.11** (commit asli upstream `53042ec`) — diimpor via `git init` baru, history upstream tidak ikut. |
| Git identity | `mutz555 <mutz555@users.noreply.github.com>` |
| CLI | `gh` di `C:\Program Files\GitHub CLI\gh.exe`, login `mutz555`, scope `repo, workflow, gist, read:org`. |

---

## 3. Keputusan produk (sudah final — jangan diubah tanpa tanya pemilik)

| Item | Nilai |
|---|---|
| Nama app | **MuseDeck** (`src-tauri/tauri.conf.json` → `productName`) |
| applicationId | **com.musedeck.manager** |
| Label launcher Android | "MuseDeck" (+ resource `values-id`) |
| Tema gelap (default) | **Midnight Muse** — obsidian `#0e1013`, aksen amber `#e9a23b` |
| Tema terang | **Porcelain & Ink** — gading `#f3ede1`, aksen vermilion `#c1442e` |
| Aksen alternatif | 琥珀 `#e9a23b` · 朱砂 `#c1442e` · 鼠尾草绿 `#55795e` (tambah 7 preset asli upstream) |
| Ikon | monogram **M** amber + motif deck 3 bar bertingkat, latar obsidian |
| Bahasa | Indonesia (`id`) sebagai bahasa utama; `zh-CN` & `en` tetap ada |
| Target rilis | **Android + Windows saja** |

---

## 4. Isi repo sekarang

```
src/musedeck-theme.css        ← layer tema (token + override komponen)
src/main.ts                   ← import theme, 3 preset aksen, default accent #e9a23b, opsi bahasa id
src/styles.css                ← upstream, 803 hex hardcoded (target re-skin lanjutan)
src/i18n.ts                   ← 3 bahasa (zh-CN/en/id) + tBackend ID (316 exact + 67 regex)
src/locales/en.ts             ← 1798 key UI (kunci = string Mandarin sumber)
src/locales/id.ts             ← 1798 key terjemahan Indonesia
src-tauri/src/updater.rs      ← URL update/komunitas/thanks diarahkan ke mutz555/musedeck
src-tauri/src/lib.rs          ← set_app_language menerima "id" (fallback string native English)
src-tauri/tauri.conf.json     ← productName/identifier sudah diganti
scripts/sync-android-resources.mjs ← label launcher "MuseDeck" + values-id
.github/workflows/release.yml ← build rilis Android + Windows (macOS/iOS dihapus)
design/mockup-tema.html       ← mockup 3 tema (tab A/B/C)
design/theme-preview.html     ← harness cek tema (butuh dev server, "?direct")
design/icon/                  ← make_icon.py + PNG 1024 + SVG + adaptive foreground
src-tauri/icons/**            ← sudah di-regenerate pakai ikon MuseDeck
```

### Cara verifikasi cepat (tanpa build Tauri)
```bash
cd D:/Projects/musedeck
npm ci
npm run build                 # tsc + vite build
npm run dev                   # vite di http://localhost:1420
# harness:
#   http://localhost:1420/design/theme-preview.html?theme=dark
#   http://localhost:1420/design/theme-preview.html?theme=light
```

Screenshot headless (Edge):
```bash
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu \
  --hide-scrollbars --user-data-dir="C:/Users/<user>/AppData/Local/Temp/edge-profile" \
  --screenshot="D:\\Projects\\musedeck\\design\\out.png" --window-size=900,700 \
  "http://localhost:1420/design/theme-preview.html?theme=dark"
```
> ⚠️ Di harness **wajib** pakai `?direct` pada link CSS, kalau tidak Vite mengubahnya jadi modul JS dan urutan cascade terbalik. Di app sendiri aman karena `import` berurutan.

---

## 5. Status & task tersisa

### 5.1 i18n Indonesia — SELESAI
- `src/locales/id.ts` lengkap 1798 key, placeholder & CJK leftover sudah diverifikasi 0.
- `src/i18n.ts`: `AppLanguage = "zh-CN" | "en" | "id"`; default `id` (locale `zh*` tetap Mandarin); `document.title = "MuseDeck"`; `t/tHtml/tBackend` memakai dict bahasa aktif.
- `tBackend` ID: `BACKEND_EXACT_ID` (316 key) + `BACKEND_PATTERN_RULES_ID` (67 regex, sumber regex identik dengan EN).
- `src/main.ts`: opsi `<option value="id">Bahasa Indonesia</option>` + validasi setter 3 bahasa.
- `src-tauri/src/lib.rs`: `set_app_language` menerima `"id"` → string native (Rust/Kotlin) memakai jalur English sampai ada terjemahan native ID.
- Opsional tersisa: Kotlin native `AccountSessionPlugin.kt` masih dwibahasa zh/en; sebagian string Mandarin hardcode di `main.ts` (data preset/prompt) belum disisir.

### 5.2 Build APK & Windows — SELESAI (rilis pertama v0.9.11)
- Workflow `.github/workflows/release.yml` sudah dibatasi ke **Android + Windows** saja (iOS & macOS dihapus; publish `latest.json` hanya dua platform).
- Trigger tag `v*` di workflow Docker (`sync-server-docker.yml`) sudah dihapus supaya tidak ikut jalan tiap rilis.
- Secret wajib di repo GitHub (sudah diset): `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEY_ALIAS`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_PASSWORD`.
- Keystore & password **di luar repo** — jangan pernah commit. Keystore hilang = APK berikutnya tidak bisa upgrade-in-place.
- Rilis `v0.9.11` sudah publish (APK arm64 signed 42 MB + installer Windows NSIS 23 MB). Aset macOS/iOS masih ada di rilis lama itu; rilis berikutnya tidak lagi membangun keduanya.
- Updater sudah diarahkan ke `mutz555/musedeck` (bukan upstream). Selama repo private, cek update publik akan mendapat 404 dan ditampilkan sebagai "belum ada rilis"; tidak ada lagi tautan ke repo upstream.
- Catatan: workflow masih menyimpan blok overlay "PRO" opsional (`PRO_REPO` dkk.); karena secret tidak ada, blok itu otomatis dilewati. Jangan hapus blok itu kecuali yakin.

### 5.3 Migrasi akun dari app lama ke MuseDeck
- App lama (v0.5.0 Indo) punya fitur **export `.maam`** (AES-256-GCM, PBKDF2-SHA256 120k iterasi, magic `MAAM_SYNC`).
- Alur: app lama → export `.maam` (catat passphrase) → install APK MuseDeck (appId beda → bisa coexist) → import `.maam` → cek akun + cookie → uninstall app lama.
- Semua field baru di `SyncBundlePayload` upstream 0.9.11 pakai `#[serde(default)]` → schema v1 kompatibel.
- Plan B: copy cookie per akun dari app lama → impor cookie di app baru.

### 5.4 Polish UI lanjutan (opsional, skala besar)
`src/styles.css` upstream masih 803 hex hardcoded (biru/krem/putih). `src/musedeck-theme.css` sudah meng-override komponen inti; sisanya bisa ditimpa bertahap. Aturan main: hairline border, tanpa gradient/glow, radius ≤14, `tabular-nums` untuk angka, ikon SVG (bukan emoji), font system (`system-ui`).

### 5.5 Branding desktop (nanti)
`productName` & `identifier` juga dipakai Windows (folder `%APPDATA%\com.musedeck.manager`). Icon Windows sudah ter-generate dari ikon MuseDeck.

---

## 6. Gotcha penting

1. **Spesifisitas CSS**: aturan dark upstream seperti `:root[data-theme="dark"] .account-row.active` (0,4,0) mengalahkan override biasa. Di `musedeck-theme.css` wajib pakai prefix `:root` / `:root[data-theme="dark"]` yang sama.
2. **Vite dev** mengubah `<link rel=stylesheet>` jadi modul JS → urutan cascade kebalik. Pakai `?direct` untuk harness, atau andalkan `import` di `main.ts`.
3. **`gh auth` butuh scope `workflow`** untuk push `.github/workflows/*`.
4. **Android build di GH Actions butuh Rust + Go + JDK + NDK**; lokal belum tentu lengkap. Pakai workflow.
5. **Jangan samakan signer dengan app lama**; `applicationId` sengaja diganti.
6. **Rahasia**: keystore, password, token, detail VPS tidak boleh masuk repo/issue/log. Jika menemukan data sensitif ter-commit, scrub riwayat sebelum repo dipublikasikan.
7. **Upstream 404**: URL `ldjx7/multi-agent-account-manager` sudah mati; di kode app sudah diarahkan ke repo sendiri.

---

## 7. Referensi cepat

- Upstream (arsip, sudah 404): `https://github.com/ldjx7/multi-agent-account-manager` — versi `v0.9.11`, lisensi Apache-2.0.
- Repo terjemahan ID lama (v0.5.0, sumber `id.ts`): `https://github.com/imammukhlish/multi-agent-account-manager`
- Konsep protokol native Muse: `https://github.com/qybaihe/botark`
- Referensi proxy sticky: `https://github.com/Resinat/Resin`

---

## 8. Prompt siap pakai untuk agent berikutnya

> Lanjutin project MuseDeck di `D:\Projects\musedeck` (repo `mutz555/musedeck`). Baca dulu `HANDOFF.md` di root repo. Bahasa Indonesia (`id`) adalah bahasa utama; fokus Muse; target rilis hanya Android + Windows. Jangan mengubah tema/ikon final tanpa konfirmasi. Selalu `npm run build` sebelum commit, commit per fitur, dan jangan pernah commit keystore/password/data sensitif. Updater sudah diarahkan ke repo sendiri; rilis berikutnya cukup push tag `v*` (Android + Windows).
