<p align="center">
  <img src="assets/racedash-hero.png" alt="RaceDash — Your race. Your controls. Example 15-button Virtual RaceDash layout." width="100%">
</p>

<p align="center">
  <strong>SimHub integration for compatible stream controllers</strong><br>
  Make your stream dock part of your sim racing setup — or use a touchscreen with Virtual RaceDash.
</p>

<p align="center">
  <a href="https://github.com/mmoraes80/racedash-plugin/releases"><strong>Download RaceDash</strong></a> ·
  <a href="#free-and-pro">Explore Pro</a> ·
  <a href="https://discord.gg/pcwjryqg">Join the Discord</a> ·
  <a href="https://github.com/mmoraes80/racedash-plugin/blob/main/CHANGELOG.md">Changelog</a>
</p>

> **RaceDash 1.0.0-beta6 — beta release.** Update directly from beta5 using the signed RaceDash updater. Older pre-beta installations require a one-time manual migration. Features may change before the first stable release. Beta6 introduces experimental independent Virtual RaceDash XL (32 buttons) and revised full-screen rendering.

## One RaceDash. Two ways to use it.

<table>
<tr>
<td width="30%" align="center"><img src="assets/fifine-d6.png" width="150" alt="FIFINE AmpliGame D6 physical stream dock"><br><strong>FIFINE AmpliGame D6<br>Stream Controller Deck</strong></td>
<td><strong>RaceDash</strong><br>Connect your FIFINE AmpliGame D6 Stream Controller Deck to SimHub. Control its 15 LCD buttons and RGB ring, organize your scenes, pages and folders and display live racing information.</td>
</tr>
<tr>
<td align="center"><img src="assets/virtual-racedash.png" width="150" alt="Virtual RaceDash logo"><br><strong>Virtual RaceDash</strong><br><img src="assets/pro.svg" alt="PRO" width="48"></td>
<td>Open a Virtual RaceDash on a tablet, phone or touchscreen via SimHub Dash Studio. Mirror the physical layout or configure an independent virtual device with its own scenes, pages, actions and settings. No physical device is required for virtual operation. Choose Standard (15 buttons, 5 × 3) or XL (32 buttons, 8 × 4) in independent mode. Optional Full Screen Mode fits or fills the native display ratio; SimHub selects the closest available variant.</td>
</tr>
</table>

## Features

- **SimHub integration** — Map buttons in SimHub's Devices and use SimHub actions and telemetry-driven graphics on your LCD keys.
- **RaceDash Explorer** — Organize independent scenes, pages and nested folders, reorder them with drag and drop, set a home page and manage layouts from one place.
- **Scenes** — Switch between complete layouts, assign scenes to SimHub-detected games, or navigate them manually with native scene actions. Duplicate and transfer pages between scenes and independent devices. Synchronized Virtual RaceDash mirrors the physical layout; independent Virtual RaceDash has its own scenes.
- **Personalization** — Customize button pictures, titles, fonts, outlines and alignment in a consistent action editor with live preview. Right-click an assigned executable RaceDash action and choose Run Action to test it from Button Settings.
- **RGB ring and power management** — Choose colors, brightness and effects, follow the SimHub theme, and configure sleep and screen-off behavior.
- **Built-in Toolbox** — Open apps, files and URLs, send hotkeys or text, chain actions, and control Home Assistant.
- **Media Controls** — Play/pause, stop and skip tracks, adjust or mute Windows system volume and show its live level. Playback state is reflected on compatible Windows media sessions.
- **Profiles and updates** — Import original FIFINE and RaceDash profiles, export layouts, and check for RaceDash releases from within SimHub.

## Free and Pro

Enjoy the complete physical RaceDash experience for free, including the external add-on ecosystem and developer SDK. RaceDash Pro unlocks Virtual RaceDash, effectively adding another device.

| Feature | <img src="assets/free.svg" alt="FREE" width="48"> | <img src="assets/pro.svg" alt="PRO" width="48"> |
| :--- | :---: | :---: |
| FIFINE AmpliGame D6 Stream Controller Deck / SimHub integration | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Live telemetry, scenes, pages and folders | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Built-in Toolbox, Media Controls and Home Assistant | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Button customization, RGB and profiles | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| External add-ons (including Digital Clock and Calendar packages) | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Community-developed add-ons / SDK and API 2.0 | <img src="assets/check.svg" alt="Included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Virtual RaceDash (synchronized or independent) | <img src="assets/dash.svg" alt="Not included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |
| Virtual RaceDash XL (independent, 32 buttons) | <img src="assets/dash.svg" alt="Not included" width="18"> | <img src="assets/check.svg" alt="Included" width="18"> |

**RaceDash Pro is planned as a one-time purchase with a lifetime personal license. Unlimited personal installations are allowed; a fresh installation may require a new activation.**

During beta testing, contact the RaceDash community for licensing information. Public purchase and checkout details will be announced separately.

## Add-ons and the developer SDK

RaceDash is designed to grow with its community. Import compatible `.rdplugin` packages through Add-on Management, then drag actions from the Toolbox onto the deck.

- Built-in actions are available in both editions, including Home Assistant.
- Both Free and Pro support external packages such as Digital Clock, Digital Calendar and compatible community add-ons, including the experimental Discord connector (beta5 or later).
- RaceDash checks each installed add-on’s public GitHub repository; view the installed version and author, and update with a click when a newer release is available.
- The RaceDash API 2.0 allows developers to create compatible add-ons independently of the RaceDash release cycle.

[Browse Add-ons](https://github.com/mmoraes80/racedash-plugin/tree/main/add-ons) · [RaceDash SDK Documentation](https://mmoraes80.github.io/racedash-plugin/sdk-documentation/)

## Getting started

### Hardware compatibility roadmap

| Device family | Status |
| --- | --- |
| FIFINE AmpliGame D6 | Verified physical baseline |
| MiraBox / VSDinside | Planned — model-specific testing required |
| AJAZZ | Planned — model-specific testing required |
| ULANZI | Planned — model-specific testing required |

Only the D6 currently has physical support. Future devices will be supported by protocol-specific drivers and capability profiles.

**Requirements:** Windows with SimHub installed, and a FIFINE AmpliGame D6 for physical operation. Virtual RaceDash requires Pro and a device able to open SimHub Dash Studio.

1. Open [GitHub Releases](https://github.com/mmoraes80/racedash-plugin/releases) and download [RaceDash-v1.0.0-beta6.zip](https://github.com/mmoraes80/racedash-plugin/releases/download/v1.0.0-beta6/RaceDash-v1.0.0-beta6.zip), or use the Updates tab if an earlier beta is installed.
2. Completely exit SimHub and close the FIFINE companion software if it controls the device. Only for a manual installation: back up your settings and follow the portable package instructions. For beta5 and later, prefer the signed in-plugin updater to retain your configuration.
3. Extract the compiled portable ZIP into the SimHub installation folder, preserving the structure of the DLL and bundled folders.
4. Start SimHub, open RaceDash and enable the device. Configure the buttons, add-ons and options.
5. For Pro, open **Options → License Management**, create an activation request and import your issued license. Existing beta1 licenses remain valid; pre-beta licenses require reissuance.

RaceDash uses a portable package — no separate installer is required. After installing beta1 or later, check for signed releases in the **Updates** tab. Do not rename the compiled release ZIP.

## Community and support

Share your layouts, suggest features, get help and connect with other RaceDash users.

- [Join the RaceDash Discord](https://discord.gg/pcwjryqg)
- [Report an issue](https://github.com/mmoraes80/racedash-plugin/issues) — include the RaceDash and SimHub versions; export a troubleshooting log from the Updates tab if relevant. Remove private information before sharing logs.
- [Release history and changelog](https://github.com/mmoraes80/racedash-plugin/blob/main/CHANGELOG.md)

---

<p align="center">RaceDash · MM SimRacing<br>Independent, unofficial integration. Not affiliated with FIFINE or SimHub.</p>
