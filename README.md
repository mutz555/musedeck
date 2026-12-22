<p align="center">
  <img src="design/icon/musedeck-icon-1024.png" width="96" alt="Ikon MuseDeck" />
</p>

<h1 align="center">MuseDeck</h1>

<p align="center"><strong>Multi-akun Muse.ai untuk Android &amp; Windows</strong><br />
Tema Midnight Muse &amp; Porcelain &amp; Ink · Bahasa Indonesia</p>

<p align="center">
  <a href="https://github.com/mutz555/musedeck/releases"><img src="https://img.shields.io/github/v/release/mutz555/musedeck?style=flat-square&amp;label=Release" alt="Rilis terbaru" /></a>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Android-2ea44f?style=flat-square" alt="Platform: Windows dan Android" />
  <img src="https://img.shields.io/badge/Bahasa-Indonesia-e9a23b?style=flat-square" alt="Bahasa Indonesia" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/Lisensi-Apache--2.0-blue?style=flat-square" alt="Lisensi Apache-2.0" /></a>
</p>

**Bahasa Indonesia** | [English](README.en.md)

MuseDeck adalah aplikasi multi-akun untuk [Muse.ai](https://muse.ai) yang dibangun dengan **Tauri 2** (Rust + web). Kelola beberapa akun Muse dalam satu aplikasi: masing-masing punya sesi terisolasi, kuota dan jadwal reset terlihat jelas, dan percakapan tetap rapi per akun.

> MuseDeck adalah proyek independen dan tidak berafiliasi dengan Muse.ai.

## Fitur

- **Multi-akun terisolasi** — setiap akun punya sesi dan cookie sendiri, jadi akun tidak saling menimpa.
- **Kuota & jadwal reset** — pantau persentase kuota terpakai dan waktu reset tiap akun.
- **Fokus Muse** — dukungan Muse.ai sebagai platform utama, termasuk percakapan dan lampiran/media.
- **Tema khas MuseDeck** — gelap **Midnight Muse** (obsidian + aksen amber) dan terang **Porcelain & Ink** (gading + aksen vermilion).
- **Tiga bahasa** — Bahasa Indonesia sebagai default, tersedia juga English dan 简体中文.
- **Peralatan lanjutan** — mengikuti basis kode sumber terbuka: percakapan/group chat multi-AI, impor/ekspor cookie, sinkronisasi & cadangan terenkripsi (`.maam`, WebDAV, sync server), proxy pool bawaan (sing-box) di desktop, MCP lokal di desktop, serta ekstensi browser Chrome/Edge.
- **Cek pembaruan bawaan** — aplikasi membaca rilis terbaru dari halaman GitHub Releases repo ini.

Ketersediaan sebagian fitur lanjutan bisa berbeda antara Windows dan Android. Build publik di repo ini dibangun dari kode sumber terbuka tanpa modul privat.

## Tema

<p align="center">
  <img src="design/theme-dark.png" alt="Tema gelap Midnight Muse" width="49%" />
  <img src="design/theme-light.png" alt="Tema terang Porcelain &amp; Ink" width="49%" />
</p>

## Unduh &amp; Pasang

Unduh dari [GitHub Releases](https://github.com/mutz555/musedeck/releases). Memasang versi baru di atas versi lama akan mempertahankan data akun.

| Platform | Berkas | Catatan |
| --- | --- | --- |
| **Windows** | `account-manager-windows-x64-setup.exe` | Windows 10/11 x64, installer NSIS. Jika SmartScreen muncul, pilih **More info → Run anyway**. |
| **Android** | `account-manager-android-universal-release.apk` | Android 7.0+, APK release bertanda tangan resmi. Izinkan pemasangan dari sumber tidak dikenal saat diminta. |

Fokus rilis MuseDeck adalah **Android + Windows**. Rilis `v0.9.11` masih menyimpan aset lama macOS/iOS sebagai peninggalan basis kode, tetapi rilis berikutnya tidak lagi membangun keduanya.

## Pengembangan Lokal

Prasyarat:

- Node.js 22+
- Rust 1.85+
- Go 1.25+ (sidecar `social-bridge`)
- Android SDK/NDK + JDK 17 jika ingin build Android secara lokal

```bash
npm ci
npm run build          # type-check + build web
npm run dev            # web dev server
npm run tauri -- dev   # jalankan aplikasi desktop
```

Build rilis Android + Windows dijalankan otomatis oleh GitHub Actions melalui `.github/workflows/release.yml` saat tag `v*` di-push. Penandatanganan Android memakai secret repo (`ANDROID_KEYSTORE_*`); keystore dan password tidak pernah disimpan di repo.

## Lisensi &amp; Kredit

- Lisensi [Apache-2.0](LICENSE).
- Berdasarkan [ldjx7/multi-agent-account-manager](https://github.com/ldjx7/multi-agent-account-manager) v0.9.11 (Apache-2.0).
- Terima kasih kepada para penulis proyek sumber terbuka yang menjadi dasar dan referensi.
