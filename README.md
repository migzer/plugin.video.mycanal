# plugin.video.mycanal

![Kodi Version](https://img.shields.io/badge/Kodi-Nexus%20%2F%20Omega-blue.svg)
![License](https://img.shields.io/badge/License-GPLv3-green.svg)
![Status](https://img.shields.io/badge/Status-Beta-orange.svg)

**plugin.video.mycanal** is an **unofficial** Kodi add-on allowing access to content from the myCanal service (Canal+
Group).

It relies on `inputstream.adaptive` to play DASH streams protected by Widevine DRM.

> [!WARNING]
> **Legal Warning & Prerequisites**
> * This project is not affiliated with, endorsed, or supported by the Canal+ Group in any way.
> * Usage of this add-on requires a **valid myCanal subscription** with appropriate access rights.
> * This code is provided strictly for educational purposes and interoperability research.

## 📺 Features

* **Live TV:** Access to live channels included in your subscription.
* **Replay / VOD:** Access to catch-up TV catalogs.
* **EPG:** Retrieval of current program information.

## ⚙️ Prerequisites

* **Kodi 20 (Nexus) or Kodi 21 (Omega)**.
* The **InputStream Adaptive** add-on (usually pre-installed or available in the official Kodi repository).
* The Widevine decryption library (`libwidevinecdm`) installed via the *InputStream Helper* tool.

## 🚀 Installation

1. Download the latest `.zip` file from the [Releases](link_to_your_releases) page.
2. Open Kodi.
3. Go to **Settings** > **Add-ons** > **Install from zip file**.
4. Select the downloaded file.

## 🔧 Configuration

To function correctly, the add-on requires valid credentials or authentication tokens:

1. Open the **myCanal** add-on settings.
2. Enter your credentials (or the connection method implemented: *Device ID / Tokens retrieved via browser*).
3. Click OK to save.

## 🐛 Known Limitations

* **Video Quality (Widevine L3):**
  On most open platforms (PC, Mac, Linux, Raspberry Pi), DRM decryption is performed via software (Widevine Level 3).
  Consequently, **Canal+ often restricts resolution to 720p or 576p** on these devices for content protection reasons.
  1080p/4K resolution typically requires a Widevine L1 certified device (e.g., certified Android TV box) or the use of
  the official application.
* **Geo-restrictions:** Content is restricted to France and territories authorized by your subscription plan.

## 🤝 Contributing

Contributions (Pull Requests) are welcome, especially for:

* Improving token management/authentication flows.
* Fixing API URLs that change frequently.
* Optimizing JSON parsing.

## 📄 License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.