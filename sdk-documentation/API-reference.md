# RaceDash Add-on API 2.0 — declarative display add-ons (experimental)

**API 2 was introduced in RaceDash 0.9.125. This guide targets RaceDash 1.0.0-beta2; importing compatible third-party add-ons is free in both editions.** The built-in IDs `scene-navigation` and `media-controls` are additionally reserved in RC21. An API 2 package is a ZIP named `.rdplugin`
with exactly one root `manifest.json` (maximum 65,536 bytes, no other entries).
Use the Add-ons tab to import it and restart SimHub. Replacement is keyed by
the stable manifest `Id`, not filename or version. Keep action and field IDs
stable between releases to retain saved assignments.

API 2 is intentionally a bounded data-only contract. No DLLs, executable code,
scripts, filesystem/network access, arbitrary WPF, press handlers, telemetry
reads or hardware commands are supported. This is the first independently
authored **display** add-on API, not a general executable SDK. API 1 packages
continue to load through their existing paths.

## Manifest

| Field | Meaning |
| --- | --- |
| Id | Stable unique identifier: 1–64 ASCII letters, numbers, hyphens or underscores. |
| Name | Display name, 1–80 characters. |
| Version | Numeric .NET version, e.g. 1.2.0. |
| Author | Required for new add-ons; display name, 1–80 characters. |
| Repository | Required public GitHub owner/repo or HTTPS GitHub repository URL. |
| UpdateSchema | 1 for new add-ons. |
| UpdateBranch | Optional branch, default main. |
| Api | 2 |
| Icon | Optional clock or calendar. |
| Actions | 1–32 uniquely identified display actions. |

Each action declares `Id`, `Name`, `Fields` (0–32), `Background` (color
expression), `Layers` (1–8 text layers), and optional `AvoidOverlap` (boolean).
The host owns button registration, rendering, persistence, the fixed
640x700 customization window, preview and Save/Cancel controls. A
third-party add-on never needs to name a RaceDash implementation class.
The six original native Digital Clock assignments are mapped for compatibility;
new API 2 actions use the generic host-owned extension namespace. Do not construct internal assignment identifiers yourself.

### Fields

Every field has `Id`, `Label`, `Kind`, `Default`. Optional `VisibleWhen` is a
boolean expression. Optional `LegacyField` names an older setting used only
when the new setting is missing. Saved values are validated and invalid or
missing values fall back to the declared default. Unknown previous values are
retained when saving so additive upgrades and action switches do not
unnecessarily discard settings.

| Kind | Default type | Extra attributes |
| --- | --- | --- |
| boolean | Boolean | Checkbox |
| integer | Integer | Min, Max (0–256, default 8–90); numerical dropdown |
| text | String | MaxLength (1–128, default 64) |
| choice | String | Options, nonempty distinct array, maximum 32 |
| font | String | System font dropdown |
| color | #RRGGBB string | Shared RaceDash color picker |

### Optional action padding (RaceDash 1.0.0-beta4+)

An API 2 action can include a shared content rectangle for all visible text
layers. Each side accepts an integer expression from 0–45 logical pixels on
the 105×105 face. Missing sides default to 5, exactly matching earlier hosts.
The background still fills the entire key. Auto-fit and horizontal/vertical
alignment use the padded rectangle; overlap detection uses the same geometry.
For a dedicated Appearance → Padding group with Reset Padding, set the
corresponding integer fields' optional Section to "Padding".

Example action property: 

```json
"Padding": {
  "Left": {"Field": "PaddingLeft"},
  "Right": {"Field": "PaddingRight"},
  "Top": {"Field": "PaddingTop"},
  "Bottom": {"Field": "PaddingBottom"}
}
```

Use integer field defaults of 5 to preserve existing layouts. Older hosts
ignore the optional action property; users need beta4 or later to see padding
take effect.

### Layers and expressions

Each layer supplies these expressions: `Text` (up to 128 characters),
`Font`, `Style` (Regular, Bold, Italic, Bold Italic), `Size` (8–90 pixels),
`Color` (#RRGGBB), `Horizontal` (Left, Center, Right), `Vertical`
(Top, Center, Bottom), `Fit` (boolean), optional `When` (boolean).
The host draws visible layers in manifest order on the existing 105x105
button surface. Auto-fit reduces the requested size to fit the face.
If AvoidOverlap is true, auto-fit also reduces colliding visible layers.
Two simultaneously visible layers cannot be saved at the same anchor
when AvoidOverlap is enabled; with auto-fit disabled the chosen size is
honored and different anchors can still visually overlap.

Expressions are JSON primitives or one of these forms (no arbitrary
language, reflection, execution, or property access):

```json
{"Field":"Font"}
{"Time":"HH:mm"}
{"Time":{"Concat":[{"If":{"Field":"Twelve"},"Then":"hh","Else":"HH"},":mm"]}}
{"Equal":[{"Time":"tt"},"AM"]}
{"Any":[{"Field":"Both"},{"Equal":[{"Time":"tt"},"PM"]}]}
{"All":[true,{"Field":"Both"}]}
{"If":{"Equal":[{"Time":"tt"},"AM"]},"Then":"#FFFFFF","Else":"#555555"}
```

Time uses local time with invariant-culture .NET DateTime formatting.
Conditions must evaluate to booleans, and concatenation uses strings.
Expression complexity and nesting are bounded, field references are
validated, and default faces are checked at morning and afternoon times.
The native source refreshes at most four times per second; it renders new
PNG bytes only when the resolved face changes. Runtime invalid expressions
display an add-on error face rather than executing code or failing the
device transport. The same rendering path is used in the editor preview,
page cache and live button source.

## Authoring and testing

See `examples/IndependentAddOn.manifest.json` and
`examples/DigitalClock-v1.2.4.manifest.json` for complete examples.
The example package is included for testing a new third-party ID.
To build your own package, edit a copy of the example, give it your own
unique Id and version, then package it with the provided
`examples/pack_addon.py` (or any ZIP utility that puts manifest.json at
the root). No RaceDash compilation is needed for add-on changes
within this contract. A package import still requires a SimHub restart.

Digital Clock v1.2.0 is implemented in its API 2 manifest: the six legacy
actions plus a standalone Separator, independent AM/PM anchors, active
or both indicators, and active/inactive colors. There is no core
registration of the Separator action or special AM/PM layout. Existing
legacy ClockLook field names are retained; the manifest uses LegacyField
to migrate Horizontal and Vertical for old AM/PM assignments.

Future API revisions can expand supported data and capabilities. Executable
third-party packages, safe process isolation, capability permissions, and
press-driven actions are deliberately not implemented in this milestone.

---

# RaceDash Add-on API 1 (experimental)
Data-only ZIP with extension .rdplugin, exactly one root manifest.json. Fields: Id, Name, Version, Api (1), Actions (array of Id, Name, Format). Format is a .NET DateTime format, invariant culture. Action IDs must remain stable. Import/delete/update in Add-ons tab; restart SimHub to apply. Existing assignments remain and show Missing add-on if removed. No DLL execution, arbitrary actions, combined styles or hot reload in this release. Built-in clock and RGB remain in core. Test import, restart, drag action, configure, delete, restart, reimport, restart. Only use trusted packages.

Optional Icon: "calendar" or "clock". Omit for legacy default (calendar-test uses calendar, others clock). Icons are native theme-bound glyphs; no external image or executable entries. Existing IDs, storage paths and .rdplugin extension are unchanged.

### Digital Clock (RaceDash 0.9.95+)
The reserved `digital-clock` manifest ID registers the six native clock actions: hours, minutes, seconds, ampm, hoursminutes, hoursminutesseconds. These map to the existing Clock HH/MM/SS/AM/PM/HH:MM/HH:MM:SS assignment IDs. The native renderer honors existing appearance and time-format settings. Removal retains assignments and displays Missing add-on until reinstalled. No executable add-on code is loaded.

### Home Assistant (RaceDash 0.9.108+)
The additional reserved manifest ID home-assistant registers exactly Control Entity (control) and Entity State (state), with icon home-assistant. No Format is needed for these two native actions. Other add-ons retain the existing DateTime-format contract. The package contains only manifest.json; the connector is built into RaceDash, not arbitrary executable add-on code. A connection is configured independently of profiles. See Home-Assistant-Setup.md for configuration, service support and security details.

### Optional editor category (RaceDash 0.9.140)
An API 2 field may optionally include `"Section": "General"`, `"Section": "Appearance"`, or `"Section": "Alignment"`. This is editor presentation metadata only. Unknown or omitted values fall back to the existing kind, label and field ID; unknown fields go in General. No changes to expression evaluation, rendering, IDs, value types, or the installed manifest are required. Earlier hosts ignore this optional property.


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

### Host-owned native connectors (beta5)

The Discord package uses a reserved host connector ID `discord-control`, `Api: 1`, `Connector: "Discord"`, and fixed audited action IDs. It is not a public arbitrary-code or network-access SDK feature. Other community add-ons must continue using the documented declarative APIs and standard update metadata.
