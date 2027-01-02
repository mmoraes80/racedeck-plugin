# RaceDash SDK — Developer Documentation

[**Open the interactive SDK guide and Add-on builder**](https://mmoraes80.github.io/racedash-plugin/sdk-documentation/)

Create community Add-ons for RaceDash using the declarative Add-on API 2.0. The SDK and importing compatible external Add-ons are free in RaceDash RC21 and later. No RaceDash source code or compilation is needed.

## Get started

- [Full API reference](API-reference.md)
- [Independent Add-on example](examples/IndependentAddOn.manifest.json)
- [Download the ready-to-import example](examples/IndependentAddOn-v1.0.0.rdplugin)
- [Digital Clock v1.2.4 example manifest](examples/DigitalClock-v1.2.4.manifest.json) — adjustable padding requires beta4 or later
- [Python packaging utility](examples/pack_addon.py)

The interactive guide includes a searchable navigation menu, worked examples, and a step-by-step Add-on builder that exports both JSON and a ready-to-import .rdplugin. It works locally by opening index.html and on GitHub Pages.

## Current API

API 2 is a bounded, data-only display API for text, clock/date expressions, fields and layered display layouts. It does not execute third-party DLLs or scripts, access telemetry, perform arbitrary network or filesystem operations, or register custom press handlers. This documentation targets RaceDash 1.0.0-beta2.

## Publish updates from your own repository

New add-ons must provide `Name`, `Version`, `Author`, `Repository`, and `UpdateSchema: 1` in addition to the API/action fields. `UpdateBranch` is optional (default `main`). The repository must be a public GitHub repository; existing older manifests without update metadata still import, but do not receive automatic update offers.

1. Keep the add-on ID, action IDs and existing field IDs unchanged. Increment the numeric version when publishing a new release.
2. Export the package and matching `release.json` from the browser builder, or run:

   ```bash
   python pack_addon.py manifest.json MyAddOn-v1.0.1.rdplugin --feed release.json
   ```

3. Commit both files together to `add-ons/<Id>/` in the declared public GitHub repository and branch. For example, `add-ons/my-addon/release.json` and `add-ons/my-addon/MyAddOn-v1.0.1.rdplugin`. The feed includes schema, ID, version, exact package filename and the SHA-256 of the package bytes. Do not edit or repackage the file after generating the feed.
4. Import the first package into RaceDash and restart SimHub. When a newer release appears, RaceDash displays its available version and changes **GitHub Repository** to **Update**. Clicking Update downloads the package from the same GitHub commit, verifies SHA-256 and validates its manifest before replacing the installed file. Restart SimHub to apply it.

The author controls the repository and feed. SHA-256 verifies the downloaded bytes against that feed; it is not a signature or an endorsement by RaceDash. Only install and update add-ons from repositories you trust. No executable code is accepted.
