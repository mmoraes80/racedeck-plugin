# RaceDash SDK — Developer Documentation

[**Open the interactive SDK guide and Add-on builder**](https://mmoraes80.github.io/racedash-plugin/sdk-documentation/)

Create community Add-ons for RaceDash using the declarative Add-on API 2.0. The SDK and importing compatible external Add-ons are free in RaceDash RC21 and later. No RaceDash source code or compilation is needed.

## Get started

- [Full API reference](API-reference.md)
- [Independent Add-on example](examples/IndependentAddOn.manifest.json)
- [Download the ready-to-import example](examples/IndependentAddOn-v1.0.0.rdplugin)
- [Digital Clock v1.2.0 example manifest](examples/DigitalClock-v1.2.0.manifest.json)
- [Python packaging utility](examples/pack_addon.py)

The interactive guide includes a searchable navigation menu, worked examples, and a step-by-step Add-on builder that exports both JSON and a ready-to-import .rdplugin. It works locally by opening index.html and on GitHub Pages.

## Current API

API 2 is a bounded, data-only display API for text, clock/date expressions, fields and layered display layouts. It does not execute third-party DLLs or scripts, access telemetry, perform arbitrary network or filesystem operations, or register custom press handlers. This documentation targets RaceDash 1.0.0-beta1.
