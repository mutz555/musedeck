<p align="center">
  <img src="design/icon/musedeck-icon-1024.png" width="96" alt="MuseDeck icon" />
</p>

<h1 align="center">MuseDeck</h1>

<p align="center"><strong>Multi-account Muse.ai for Android &amp; Windows</strong><br />
Midnight Muse &amp; Porcelain &amp; Ink themes · Indonesian-first</p>

<p align="center">
  <a href="https://github.com/mutz555/musedeck/releases"><img src="https://img.shields.io/github/v/release/mutz555/musedeck?style=flat-square&amp;label=Release" alt="Latest release" /></a>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Android-2ea44f?style=flat-square" alt="Platform: Windows and Android" />
  <img src="https://img.shields.io/badge/Language-Indonesian-e9a23b?style=flat-square" alt="Indonesian language" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat-square" alt="Apache-2.0 License" /></a>
</p>

[Bahasa Indonesia](README.md) | **English**

MuseDeck is a multi-account app for [Muse.ai](https://muse.ai) built with **Tauri 2** (Rust + web). Manage several Muse accounts in one app: every account keeps its own isolated session, quota usage and reset schedule stay visible, and conversations stay separated by account.

> MuseDeck is an independent project and is not affiliated with Muse.ai.

## Features

- **Isolated multi-account sessions** — each account has its own session and cookies, so accounts never overwrite one another.
- **Quota & reset schedule** — see used quota percentage and reset time for every account.
- **Muse-first** — first-class Muse.ai support, including chats and media attachments.
- **Distinctive themes** — dark **Midnight Muse** (obsidian + amber accent) and light **Porcelain & Ink** (ivory + vermilion accent).
- **Three languages** — Indonesian by default, plus English and 简体中文.
- **Power tools** — inherited from the open-source codebase: multi-AI chats/group chat, cookie import/export, encrypted sync & backup (`.maam`, WebDAV, sync server), built-in proxy pool (sing-box) on desktop, local MCP on desktop, and a Chrome/Edge browser extension.
- **Built-in update check** — the app reads the latest release from this repository's GitHub Releases page.

Some advanced features may differ between Windows and Android. Public builds in this repository are compiled from open-source code without private modules.

## Themes

<p align="center">
  <img src="design/theme-dark.png" alt="Midnight Muse dark theme" width="49%" />
  <img src="design/theme-light.png" alt="Porcelain &amp; Ink light theme" width="49%" />
</p>

## Download &amp; Install

Download from [GitHub Releases](https://github.com/mutz555/musedeck/releases). Installing a newer version over an old one keeps your account data.

| Platform | File | Notes |
| --- | --- | --- |
| **Windows** | `account-manager-windows-x64-setup.exe` | Windows 10/11 x64, NSIS installer. If SmartScreen appears, choose **More info → Run anyway**. |
| **Android** | `account-manager-android-universal-release.apk` | Android 7.0+, officially signed release APK. Allow installation from unknown sources when prompted. |

MuseDeck release targets are **Android + Windows**. Release `v0.9.11` still contains legacy macOS/iOS assets from the upstream codebase, but future releases no longer build them.

## Local Development

Requirements:

- Node.js 22+
- Rust 1.85+
- Go 1.25+ (`social-bridge` sidecar)
- Android SDK/NDK + JDK 17 if you want to build Android locally

```bash
npm ci
npm run build          # type-check + web build
npm run dev            # web dev server
npm run tauri -- dev   # run the desktop app
```

Android + Windows release builds run automatically in GitHub Actions via `.github/workflows/release.yml` when a `v*` tag is pushed. Android signing uses repository secrets (`ANDROID_KEYSTORE_*`); the keystore and passwords are never stored in the repository.

## License &amp; Credits

- [Apache-2.0](LICENSE) licensed.
- Based on [ldjx7/multi-agent-account-manager](https://github.com/ldjx7/multi-agent-account-manager) v0.9.11 (Apache-2.0).
- Thanks to the authors of the open-source projects that made this work possible.
