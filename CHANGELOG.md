## 1.0.0-beta6 — Virtual RaceDash XL and display rendering

- Configurable device geometry: Standard 5 × 3 and independent XL 8 × 4. Physical and synchronized virtual remain 15 keys. XL keeps ordinal slots 1–15, and saves slots 16–32 when switching back to Standard.
- Change the independent layout in Options → Virtual RaceDash; restart SimHub to rebuild native hosts safely. Existing device IDs, settings and licenses remain unchanged.
- Native Dash Studio display templates now use one pre-rasterized viewport image and matching static touch groups for fit/full-screen and Standard/XL. The standard 16:9 view and up to three recently requested aspect ratios are published. Reopen or reload the dashboard after updating; if the wrong aspect ratio is selected, choose the appropriate native variant. Actual full-screen operation remains subject to the SimHub renderer and client display.
- Extend editor, folder/scene navigation, native button snapshots, profile storage/transfer and virtual frame/input handling for 32 slots; keep FIFINE HID transport fixed at 15. Original FIFINE ZIP profile preview remains Standard-only.
- Use general RaceDash product description and document planned MiraBox/VSDinside, AJAZZ and ULANZI device families. No new physical device drivers are included.
- Windows compilation, native dashboard rendering, touchscreen input and performance require verification on SimHub.

## 1.0.0-beta5 — Discord connector and add-on restart diagnostics

- Added an optional, free Discord desktop RPC connector. Import the matching Discord community package (beta5 or later). OAuth authorization is required; direct voice commands require Discord-approved access or tester permission.
- Voice mute/deafen, voice mode, join/switch/leave voice, open text channels, input/output volume and device selection, per-user volume/mute, current channel, connection and participant count. Button faces follow Discord's returned state; no hotkey-only simulation or bot account.
- Discord v1.0.0 and v1.0.1 packages and SHA-256 update feed included in the GitHub publish allowlist. v1.0.1 adds Voice User Count, Connection Status and Noise Suppression.
- Add-on restart helper now uses the same shell-based launch route as the core updater to avoid inheriting SimHub's socket handles. Existing quiet-period and single-instance verification are retained.
- Export Log includes bounded recent SimHub native logs (up to four), with common credentials, GUIDs and IPv4 addresses redacted. Review before sharing.
- Actual Discord authorization, voice control and Windows restart behavior require live testing. Camera, screen share, soundboard, notification controls, and hold-to-talk/mute are not claimed by this build.

## 1.0.0-beta4 — independent text padding for declarative add-ons

- Add optional left, right, top and bottom padding expressions to API 2 actions, defaulting to the existing 5 logical pixels on each side. All alignment, auto-fit, overlap checking, previews and live faces use the same content rectangle; legacy manifests retain the original rendering.
- Digital Clock 1.2.4 adds the four independent settings and Reset Padding in Appearance across all seven clock display actions. All existing action and field IDs remain unchanged.
- Update SDK documentation and retain the beta3 signed update and restart verification workflow. Virtual XL remains pending.

## 1.0.0-beta3 — action testing, virtual full screen and publisher automation

- Add Run Action as a separate context-menu group for assigned executable RaceDash actions, using the existing device dispatch path and verifying scene, page and saved assignment before execution.
- Move Check for Updates to the Software Updates heading; retain aligned Update RaceDash and Rollback to Stable.
- Developer utility: build, verify, sign, and publish a release through authenticated GitHub CLI, then commit signed metadata and allowlisted public content only after the uploaded ZIP is verified. Confirm before publication; never overwrite an existing asset or force-push.
- Virtual RaceDash (both modes): optional Full Screen Mode using native SimHub display-ratio variants, shared geometry bindings for the shell and all 15 touch regions, and a short touch lockout while the layout changes. Default maintains the original aspect ratio. SimHub selects the closest available ratio; unusual displays may retain margins. Embedded variants preserve beta2 portable-package compatibility.
- Restart helpers wait for ten seconds with no SimHub host, then monitor the launched PID for 20 seconds and report duplicate instances; never retry a failed automatic launch. Preserve the beta2 add-on update system, license and layout storage and physical FIFINE device.

## 1.0.0-beta2 — add-on management and updates

- Move version and Free/Pro badge beside the brand, aligned to the bottom with 30 DIP spacing.
- Align installed version, author and available version columns across alphabetically sorted Built-in and Community Add-ons.
- Keep Delete and Configure; community add-ons with update metadata show GitHub Repository or Update when a newer verified release is available.
- New SDK packages include creator and public repository metadata. Legacy manifests remain compatible.
- Check update metadata off the UI thread; validate package identity, API, action IDs and SHA-256 before applying a data-only update; restart SimHub through the existing guarded restart workflow.
- Retain the signed beta1 update protocol, license and user settings.

## 1.0.0-beta1 — new RaceDash baseline

- Complete rename of active package, plugin DLL, helper assemblies, user paths, resources, virtual dashboard, internal identifiers and action names. One-time manual installation is required; the new signed portable manifest uses schema 3. Previous releases cannot install this beta via their updater.
- Start a fresh RaceDash activation with the existing creator signing key. The product and protected installation identity are now RaceDash-specific. Back up previous license and configuration data; saved control bindings using changed action names must be reassigned.
- Add-on and software update restarts share a process-wide operation gate and a named helper mutex. One normal SimHub Exit request; wait for the original process to finish and for a five-second quiet interval; check for an existing host immediately before direct launch. Never kill a SimHub process. Add restart PID and timing diagnostics to Export Log.
- Display Digital Clock and Digital Calendar by short names in the Add-ons toolbox and management panel, without modifying manifest IDs or action IDs.
- Restore a complete slanted outline in the sidebar icon. Virtual dashboard bindings and asset names use the same new branding.
- Free and Pro retain the same feature split: add-ons and SDK are free; only Virtual RaceDash requires Pro. Hardware transport and telemetry rendering are unchanged.
- Windows restart coordination tests are part of the publisher build. Actual SimHub restart and hardware behavior must be tested before a stable release.

The following entries are historical development milestones, retained for reference. The public product name is standardized throughout the history.

## 1.0.0-RC23 — RaceDash rebrand and migration

- RaceDash replaces the previous public name across the plugin, explorer, license UI, default wallpaper, Virtual RaceDash metadata and repository links. The RD badge and controller icon remain recognizable. GitHub repository is now `mmoraes80/racedash-plugin`.
- Signed transition package keeps the precise RC22 asset/assembly layout so existing installations can receive the rebrand. Retain the original signing key, native device/control IDs, profile/add-on format and licensing product identifier. On startup, verify a copied user configuration in the new RaceDash data directory; archive the former directory after the previous updater exits. Archive only known obsolete installer files, without removing the active bridge or other SimHub files. Existing destination conflicts are non-destructive.
- Set Volume uses the speaker/waves icon; Volume Level uses the original three-bar icon.
- Fit the profile import/export row to the available width with half-width Apply/Cancel controls; disable the horizontal scrollbar in Options and the import preview.
- Add-ons manager has distinct, alphabetical Built-in Add-ons and Community Add-ons cards. Update FIFINE AmpliGame D6 Stream Controller Deck wording.
- Populate the editable scene game chooser from SimHub's game catalog, detected installations first; match game name or stable game code. Add native per-device Previous Scene, Next Scene, Go to Default Scene and named scene mappings in Devices > Controls, routing virtual controls to the active virtual context.
- No signing key regeneration, license repurchase or add-on reinstalls intended. Windows package compilation, redirect compatibility and live SimHub migration/device tests remain required.

## 1.0.0-RC22 — Explorer refinement, page transfers and branding

- RaceDash Explorer automatically sizes to visible labels with available viewport limits. Theme-accent device headers; lighter gray scenes; dark gray pages/folders; only outer device groups have a thin neutral border. Leaf pages show a white page icon; parent pages/folders have a branching plus/minus icon. Device radio, Home marker, selected state and drag handles retained.
- Add-ons use matching neutral outlined categories, theme-colored headers without redundant arrows, and borderless action rows. Click the header to expand/collapse. Preserve icon and text alignment, sizes and drag grips.
- Duplicate Page, Move to Scene and Copy to Scene from Explorer and page indicator context menus; drag page grips to reorder or transfer, Ctrl-drag to copy. Independent physical/virtual scenes can exchange pages. Save native button JSON, RaceDash assignments, nested folders and appearance; assign unique destination page IDs and remap self-links. Moves retain recovery data and never remove an active Home page. Destination-dependent links and separate SimHub mappings may need review.
- Use a crossed speaker for Mute, state-aware button icon, a dial and target percentage for Set Volume, and a speaker with current volume percentage for Volume Level.
- Theme-aware RaceDash wordmark with “Your race. Your controls.”, aligned tagline and adjusted icon size. Exact FIFINE AmpliGame D6 Stream Controller Deck subtitle and description. Companion GitHub and SDK branding assets updated.
- Resolve the configured GitHub branch to one immutable commit before retrieving both signed metadata files. Retain signature, release-tag, asset digest and package verification. New commit timing diagnostics and parser/URI checks; GitHub propagation and rate restrictions can still delay discovery.
- Creator licensing, publisher identity, Free Add-ons/SDK policy, and existing transport unchanged. Windows compilation and live device acceptance testing required.

## 1.0.0-RC21 — Scenes, Media Controls and open add-on ecosystem

- Add device-specific Scenes above pages and folders in RaceDash Explorer. Preserve original RC20 layout and native IDs as the initial Default scene; new scenes use separate layout roots and native host IDs. The independent virtual device has a separate scene catalog; synchronized virtual shares the physical catalog.
- Right-click a device to create scenes; right-click scenes to activate, configure, duplicate, set default or delete. Drag-reorder scenes. Active scene is marked with a white check; device radio selection has a white outline and selected dot. Delete inactive, non-default new scenes; the original legacy scene remains protected and deleted layouts are recoverable on disk.
- Game-specific scene switching based on SimHub game identity. Switch once when entering a matching game, return to default when leaving it; manual switching remains possible. Add native Previous Scene, Next Scene, Go to Scene and Go to Default Scene buttons and per-device SimHub action mappings.
- Add native Media Controls: Play/Pause, Stop, Previous Track, Next Track, Volume Up, Volume Down, Mute, Set Volume and Volume Level. Control the default system audio endpoint; use real OS session playback and mute status when available. Unknown playback state uses a neutral icon. Command dispatch and state polling are separate from the USB and dashboard loops.
- Free and Pro both support all built-in and external add-ons and the SDK. Only Virtual RaceDash requires Pro. Preserve existing licenses, activation workflow, signed release verification and API validation.
- Align Export Log with update buttons (160 × 30). Add GitHub manifest, signature and release-tag verification timing to the diagnostic log. Retain update security checks and existing polling strategy.
- Existing profile import/export targets the active scene; retain device preferences and other scene catalogs. Add new scene folders to the updater's protected configuration backup.
- Integrated Add-on Store and additional independent virtual devices are deferred. Windows compilation and device testing are required.

## 1.0.0-RC20 — developer resources, device visibility and rollback

- Rename Device Settings to Button Settings; existing page markers remain unchanged. Replace the device-root selection dot with radio controls for RaceDash / Virtual RaceDash.
- Add GitHub Repository next to Join the Discord and SDK Documentation under General. Replace local Add-on Folder with Browse Add-ons (GitHub); Import Add-on remains Pro-gated. No integrated store yet (planned for RC21).
- Filter the native SimHub Devices collection view when Virtual RaceDash is disabled or synchronized alongside the physical deck. Retain its registered instance, identity, configuration, custom name/picture and mappings. Restore its display for Independent or synchronized virtual-only mode. Verify the native filter and empty state in SimHub; no device deletion.
- Extend version matching and publisher validation to alpha#, beta#, RC# and unsuffixed stable. Preserve one shared channel and strict numerical/stage upgrade ordering. Same signed latest-release schema for RC19 compatibility.
- Add Latest Stable Version and Rollback to Stable. Read an independent signed stable pointer, reject non-stable targets and unpublished/prerelease assets, revalidate at installation, retain protected profiles and license, create local configuration and binary backups, and suppress the declined development release until a newer version is published.
- Stable publisher builds additionally emit stable.json/stable.sig. Never overwrite these during pre-release publication. No stable release exists yet; rollback is disabled until an older official stable release is available.
- No changes to USB transport, virtual dashboard rendering, license issuer, Add-on API, or the existing portable file allowlist. Windows compilation and live integration testing are required.

## 1.0.0-RC19 — physical enable/disable, virtual-only and add-on picker

- Add the FIFINE AmpliGame D6 card at the top of RaceDash Options. Turn off physical USB and suspend its related settings, input and transport without deleting configuration or automatically re-enabling hardware when virtual mode changes.
- Hide the disabled physical Explorer branch. When only synchronized Virtual RaceDash is enabled, expose the shared physical layout as Virtual RaceDash and keep the original IDs and data. Independent mode continues to use its own layout and controls. Register the virtual native device when it is the sole active presentation; preserve existing native device entries.
- Match the active Explorer device dot to the page-indicator dot size. Use a larger current RaceDash brand mark for the virtual native Devices thumbnail while retaining SimHub's custom-picture precedence.
- Improve the add-on picker with *.rdplugin and *.rdplugin.zip and an All files option; the manifest-only package parser, API and license authorization are unchanged.
- Preserve physical live transport batching, virtual compositor cadence, licensing formats and signing keys. No automated email or purchasing workflow is included. Windows compilation/runtime testing required.

## 1.0.0-RC18 — Virtual RaceDash device icon

- Give Virtual RaceDash a dedicated monitor icon in SimHub's native Devices tab and add-device selector. Reuse the Explorer monitor geometry with a contrast outline and embed the asset in the plugin DLL. Keep native custom device picture support.
- No changes to the physical device, device IDs, independent/synchronized behavior, configuration data, licensing, telemetry refresh or portable payload layout.
- Windows compilation and native Devices-tab visual testing are required.

## 1.0.0-RC17 — dedicated Options and isolated device configuration

- Rename Physical RaceDash to RaceDash in Explorer and add space between the device glyph and label. Show Virtual RaceDash only if enabled in Independent mode; synchronized mode uses the existing RaceDash tree without a duplicate branch.
- Add an equally sized Options main tab between Add-ons and Updates. Fixed vertical navigation contains RaceDash, Virtual RaceDash, General and License Management. Reuse the existing action-editor card styling, aligned rows and theme accent, with a scrolling content pane. No collapsible Options expander.
- Physical and independent virtual RGB, power, sleep, startup wallpaper and profile controls act on their own context. The virtual category shows availability and mode controls only when appropriate; extra device settings appear only in enabled Independent mode. Shared badges and startup warning use the physical/root preference; Discord remains in General, licensing has its own section. Existing profiles and license data are unchanged.
- Preserve the FIFINE import preview: temporarily show the target device illustration and profile controls in Device Settings, block switching targets during preview, and return to the originating Options category after Apply or Cancel.
- Use the existing native SimHub button editor with one permanently scoped host snapshot per device. Stop the stock global host-list refresh on the scoped control; retain native Edit and Identify functions, separate navigation bindings and page-specific hosts. Scope checks use both the context's own host array and its distinct host-ID prefix; no Explorer selection is read by these editors.
- Register the Virtual RaceDash native device when Independent is enabled and the descriptor is available, using SimHub's normal device creation operation with duplicate checks and selection preservation. Do not navigate to Devices or remove an existing device when disabled. Log compatibility failures and permit manual device addition if necessary. Incompatible editor contracts fail closed.
- Preserve the RC16 USB transport, virtual compositor / 25 ms dashboard timing, original artwork, RD2 license verification, publisher identity and portable file allowlist. Optional RC18 version-only update test package. Compilation and live Windows/SimHub validation remain required.

## 1.0.0-RC16 — parallel Virtual RaceDash, device Explorer and virtual refresh

- Virtual RaceDash Pro supports Synchronized mode (the existing shared device layout) or Independent mode (its own 15-button native host, pages/folders, profiles, RGB, wallpaper, sleep and navigation state). Separate SimHub host IDs and a separate device descriptor make Virtual RaceDash available in Devices; its actual native editor grouping must be verified on Windows.
- RaceDash Explorer shows Physical RaceDash as a top-level branch. Enabling Virtual RaceDash automatically adds its branch. In Synchronized mode its pages mirror the physical branch; in Independent mode they come from the virtual profile. Click either branch or a page/folder to select its editing context without stopping the other device. Preserve per-device page order, nested folders, Home markers, search, and expand/collapse.
- Virtual rendering targets a 25 ms cadence (up to 40 frames per second) instead of 40 ms. Dash Studio image and touch binding minimum refresh intervals are also 25 ms. Honor the live coalescing deadline, reuse identical decoded faces and publish all 15 buttons plus ring in one complete image. The existing illustration, aspect ratio, touch positions and physical USB loop remain unchanged.
- Add RaceDash Community and Join the Discord immediately above License Management, accessible to both editions. Preserve RD2 license activation and publisher keys, add-on catalog and update workflow; existing physical data remains in NativeBridge, independent data in VirtualBridge.
- Include an optional RC17 version-only test package, with source validation and a dedicated RC16 test checklist. Windows compilation, actual device registration, simultaneous input and live Dash Studio performance remain to be tested.

## 1.0.0-RC15 — controlled update test

- Version-only RC14 target. Developer confirmed existing Pro activation persisted through update and restart, theme-aware logo alignment, update banner and responsive manual check. Cross-installation, demo expiry and withdrawn-release tests remain pending.

## 1.0.0-RC14 — installation activation, demo licenses, theme-aware branding and update reliability

- Add RD2 creator-signed RSA-3072/SHA-256 licensing. Create Request exports the registered email and public installation fingerprint; the private License Manager v1.3 issues an installation-bound Lifetime or Demo license. Ordinary updates retain the protected licensing files. A fresh user-data installation needs a new request; verified lifetime purchasers may receive unlimited personal activations. Preserve the original creator key. RD1 test licenses require reissue, with profiles, preferences and installed add-ons preserved.
- Demo licenses use a signed final-valid UTC date, fresh HTTPS UTC verification at startup/import/resume plus a ten-minute background refresh, monotonic elapsed time, and automatic suspension when expired or online verification fails. A successful fresh check restores unexpired demo access. Lifetime license activation and use require no online check. License Management shows current edition/status and demo expiration immediately. Remove License is removed; lifetime activation is one-way, demo licenses may be replaced.
- Restore automatic SimHub theme coloring for the existing RaceDash logo via separate foreground and accent opacity masks. Trim the visible logo bounds to match the version/description's left alignment without a fixed background or design change. Sidebar illustration remains unchanged.
- Verify signed metadata and the exact published GitHub release tag and portable ZIP asset before offering an update. Draft or missing releases, missing assets, and unavailable signed metadata clear the available version and banner. Temporary network or GitHub API restrictions remain retryable errors.
- Check for Updates stays enabled during metadata requests; repeat clicks queue at most one follow-up. While installation is prepared, checks remain disabled. Defer and coalesce UI rendering, retaining the 30-second watchdog and rejecting late results.
- Retain RC12 startup/view notifications, version-specific Skip, signed ZIP/hash verification, rollback and SimHub restart workflow. Add RC15 as an optional version-only test target.
- No physical transport or action editor redesign. Windows compilation and live testing required, including Wine/Bottles compatibility. Installation binding and online time are not immune to deliberate client tampering. Public time and GitHub endpoints are external dependencies.

## 1.0.0-RC13 — controlled update test

- Version-only target for RC12. Startup and view check triggers, banner display and Skip persistence across restart were confirmed; skipped RC13 stayed available in the Updates tab. The developer also identified stale signed metadata referencing withdrawn GitHub releases and intermittent check-button responsiveness.

## 1.0.0-RC12 — automatic update activation on startup and return

- Check for signed GitHub metadata when the actual RaceDash control is loaded, shown or revisited from another SimHub section; no last-check cooldown on navigation. Coalesce overlapping checks.
- Schedule a check two seconds after initialization, with recovery attempts at 12 and 45 seconds when no newer verified release is known. Keep the five-minute background schedule even if the plugin is not visible.
- Add a lightweight, loaded-view activation pulse to repaint a changed update state even if an event was missed; no repeated network request or repaint on unchanged pulses.
- Log the trigger of each check (startup, startup retry, startup final retry, view, periodic, manual). Add activation and revision regression tests to the developer verifier.
- Keep the confirmed working RC10 banner design, manual check, persistent Skip, signed metadata and RC9 installation/restart mechanism, settings, and artwork unchanged.
- Developer utility optionally produces RC13 as the version-only release for verifying automatic checks and banner behavior. Windows compilation and live testing required.

## 1.0.0-RC11 — controlled binary update test

- Version-only target for RC10. The developer confirmed RC10 recognizes RC11 and displays the update banner after a manual check. Settings were retained; automatic discovery on startup and view return required further work.

## 1.0.0-RC10 — update discovery and notification reliability

- Fetch the signed GitHub metadata pair via a new cache-busting identifier for each attempt. Retry once when a signature mismatch may indicate publication during a check; never use unsigned metadata.
- Keep the last verified version and full changelog visible while checking or after a failed check. Use a 30-second network cancellation deadline and independent UI-state watchdog; ignore any late worker completion. Enable installation only after a successful check.
- Observe the loaded RaceDash settings root for both update surfaces, rather than the initially collapsed banner. Check at startup, on reopening settings when stale, and every five minutes while SimHub runs. Retain version-based Skip.
- Update status, timestamp and buttons on the UI dispatcher. Batch changelog text into sections to avoid rebuilding thousands of WPF inline elements; retain the entire history.
- Tighten the transparent sidebar logo frame to make the existing mark slightly larger, maintaining the proportions and native SimHub sidebar layout.
- Preserve the RC9-tested portable installation, backup, signature/SHA-256 verification, and normal SimHub restart mechanism. Device functions, licensing and personal settings are unchanged.
- Developer utility can optionally generate an RC11 version-only test target. Windows compilation and live UI verification required.

## 1.0.0-RC9 — controlled binary update test

- Version-only target for RC8. The developer confirmed the GitHub binary update, automatic installation and SimHub restart worked. A manual check after restart was needed to recognize the new release; the notification banner did not appear. RC10 addresses these issues.

## 1.0.0-RC8 — binary GitHub releases, branding and troubleshooting

- Replace the local source-based update transport with signed GitHub release metadata and a precompiled, flat portable ZIP. No compiler, source files or package scripts are used on the customer PC.
- Run the updater from a protected staging copy so both the DLL and installed runtime helpers can be replaced, with the existing backup/normal SimHub restart and rollback mechanism.
- Developer-only Create-Portable-Package.cmd builds a fresh binary package and signs its metadata using a reusable password-protected publisher PFX kept outside the repository. Create-RC8-RC9-Test-Packages.cmd also produces the version-only RC9 target.
- Remove the Local Repository (Test) row, Browse button and stale previous-installation result line. Update checks use the developer-configured GitHub repository. Each check displays progress, result and last-checked time.
- Replace the header and sidebar branding with the actual GitHub preview artwork, signature red, and contrast-aware header backing. The device picture, version badges and native device illustration are retained.
- Device Settings, Add-ons and Updates tabs have equal fixed widths.
- Get a License returns to the enabled Free state immediately when Pro is removed. Until a real checkout URL is configured, clicking it displays an informative message.
- Add Troubleshooting in place of the local repo row, Export Log and an initially collapsed Show Log with recent RaceDash log entries. Export includes limited recent logs with common credential patterns redacted; no automatic sending.
- Preserve full release history, version-based Skip, creator license, profiles, physical transport and Virtual RaceDash. Windows build and live GitHub testing pending.

## 1.0.0-RC7 — controlled local update test

- Version-only target for the next-release reminder. Verify that skipping RC6 does not suppress RC7 and that the banner can initiate an update.
- No functional or device transport changes from RC5.

## 1.0.0-RC6 — controlled local update test

- Version-only target for RC5. Verify the automatic notification, persistent Skip and manual installation.
- No functional or device transport changes from RC5.

## 1.0.0-RC5 — startup update notification and complete release history

- Automatically check signed local release metadata on a background worker when SimHub initializes RaceDash.
- Show an independent themed update notification below the tabs for newer releases, in Free and Pro, without a startup pop-up.
- Skip persists the specific release version across SimHub restarts; only a newer release can trigger the notification again. Manual checks and updates remain available.
- Share availability, progress and failures between the banner and Updates tab; both use the same confirmed, verified installation/restart workflow.
- Changelog displays the entire recorded release history with scrollable headings, embedded in the installed plugin for offline access and refreshed from newer signed metadata.
- Preserve RC4's license anchor, profiles, actions, virtual dashboard, device transport and updater replacement/rollback behavior. Rotate only the private local test release trust anchor and extend the signed metadata bound to fit complete history. RC5 must be installed manually once.

## 1.0.0-RC4 — controlled local update test

- Version-only update target for RC3. The same functional fixes and license trust anchor as RC3; no further behavioral or transport changes.
- Verify the signed update path, normal SimHub restart, retained personal configuration and up-to-date result on the Updates tab.

## 1.0.0-RC3 — private release candidate

- Creator public RSA license anchor; live Free/Pro header, status, registered holder, Add-on entitlement and Virtual RaceDash refresh on license import/removal.
- Amber FREE and green PRO badges; License File, RaceDash Version and License Status rows; disabled Get a License placeholder until secure PayPal checkout is configured.
- Correct shared dual chase and comet phase wrapping independently of theme color and brightness. Physical transport remains unchanged.
- Add the built-in Screen Off action (toggles soft display off/on); preserve existing idle sleep.
- Open App uses the exact Windows shell catalog identity and its default launch verb, not a guessed executable path. Existing ambiguous assignments may need reconfiguration.
- Updates tab for signed local release metadata, changelog and explicit Check/Update. The standalone helper verifies the release and package, stages a local compilation and retains backups prior to the normal SimHub exit/restart. Installed profiles, settings and licenses are not replaced.
- Include UpdateHelper in installer and portable builder. Windows compile/runtime testing pending.

## 1.0.0-RC2 — internal release candidate

- RGB: SimHub theme matching changes only the effective color, preserving animation, Off and selected brightness. Rainbow modes retain their own colors.
- Virtual RaceDash: use pushed SimHub properties, per-instance non-cached frame binding, unique atomic high-quality JPEG frames, monotonic 40 ms target cadence and 25 ms coalescing of staggered native frames. Same shell, aspect ratio, hit zones and shared clock; no auxiliary screen text or new controls.
- Use the native dashboard next/previous action counters to invoke RaceDash's existing page navigation through two Pro-gated actions. Keep the existing wheel bindings and native menu, including Reload and Change.
- Options: virtual toggle and approved single-paragraph note, startup warning, then License Management. Consistent FREE/PRO badge style in header and panel; separate lifetime status and registered holder. Stock RC2 still trusts the RC test signing key.
- License issuer utility is delivered separately for the developer; it is not added to the redistributable. Existing transport batching and HID commands are unchanged. Browser performance and Windows compatibility remain test gates.

## 1.0.0-RC — internal release candidate

- Signed lifetime RC Pro entitlement; Free by default, green PRO badge on activation.
- Built-in Home Assistant for both editions; external API 1/2 add-ons gated by Pro, existing profiles preserved.
- SimHub-native Virtual RaceDash dashboard with full shared shell, RGB rendering, a single synchronized image and 15 native touch-action areas. No extra server.
- Standalone logical device and mirrored operation; RC taps are momentary pulses.
- Installer and portable builder include the dashboard. Windows compilation and regression testing pending.

## v0.9.148 — Portable release builder and reorder contrast

- Adds `utilities/Build-Redistributable.cmd` (with its PowerShell implementation). On Windows, build the versioned, verified drop-in ZIP directly from the current source and the existing SimHub/.NET Framework references. No installation, process restart or personal-profile access is performed.
- Release payload: RaceDashPlugin.dll, DevicesLogos, RaceDashRuntime (default wallpaper, restart helper, instructions and license/icon notices). The separate matching source ZIP contains the build inputs. No SimHub binaries, installed add-ons, personal settings, debug logs, profiles or old vendor DateTime sandbox files are bundled.
- Between Explorer pages and Add-on categories, the reorder marker uses a neutral light gray in dark themes or dark gray in light themes, based on the host window background/foreground. Individual actions inside expanded Add-ons keep the SimHub accent color. Source dimming and thickness are unchanged.
- Based on v0.9.147, confirmed working by the user; simultaneous telemetry flashing and its refresh rate also confirmed satisfactory. No transport or refresh changes, existing installer/build scripts untouched.
- Windows compilation and testing of the release utility are pending. See docs/V0.9.148-TEST.txt and docs/Redistributable.md.

## v0.9.147 — WPF input namespace compilation fix

- Add the missing `System.Windows.Input` import in Plugin.ActionEditor.cs to resolve the reported CS0103 errors for MouseButtonState and Mouse.
- No other functional changes from v0.9.146. Existing reorder indicators, action-editor gesture isolation and settings remain intact.
- Windows compilation and live testing pending; follow the v0.9.146 test checklist.

## v0.9.146 — Reorder feedback and action-editor gesture isolation

- Show one solid 3-DIP insertion line in the current SimHub accent color while reordering RaceDash Explorer pages, Add-on categories or individual actions inside an expanded Add-on. The source row/header dims until the drag ends; there is no dashed origin line.
- Reordering uses sibling list targets (including the spaces between rows). The exact before/after decision used by the indicator also controls insertion. Home remains fixed, nested Explorer folders are not reordered by page grips, and preferences/order identifiers are unchanged. The marker and dimming are removed on release, cancel or invalid target.
- Action drops now complete the WPF/OLE drag gesture before scheduling a modal configuration window. Every built-in and installed add-on source starts at most one action drag per mouse gesture. Context-menu configuration shares the same single-editor guard.
- Consume stale deck input during the editor lifetime and through the dispatcher input queue after Save/Cancel. Revalidate the original page and button before deferred assignment. This addresses potential click/drop-through and duplicate opening when Save overlaps an existing action.
- Based on v0.9.145. No change to the standard configuration window geometry, icon sizes, Open action, profile schema, add-on API, installer/relaunch or device transport. Static checks only: Windows compilation, visual and device testing required.

## v0.9.145 — Open (custom destination)

- Adds a built-in **Open** action to Add-ons > Toolbox, with the standard folder glyph, 24-DIP icon slot, drag/drop, search, badge and context menu. Existing Toolbox ordering IDs and actions are unchanged.
- General settings use the shared 744 × 700 DIP action editor with an editable file/folder/URL path, Browse File, Browse Folder and Refresh Icon. Open accepts existing absolute local paths (including executables, documents, shortcuts and folders), or HTTP/HTTPS URLs.
- Automatically fetches the selected destination's Windows icon or website favicon on a background thread. Typed/pasted paths are debounced; stale icon results are ignored. User-selected custom button artwork overrides the default icon.
- Opens the destination using the Windows shell on physical button-down only, with the appropriate working directory for portable apps. Missing or invalid targets are rejected rather than executed as commands. Raw shell commands, custom URI schemes, and UNC paths are not supported.
- Stores the destination and appearance through the existing assignment/profile lifecycle. Existing Open App and Open URL retain their behavior. Corrected the local Windows path check used by the icon-extraction fallback.
- Based on user-confirmed stable v0.9.144. No changes to device transport, renderer scheduling, add-on API, action-editor dimensions or installer/relaunch flow. Windows compilation and physical validation pending.

## v0.9.144 — Balanced action-editor side margins

- Fixed action editor is 744 × 700 DIP, slightly narrower than 143. The outer inset is symmetrical around the sidebar and right-hand settings cards.
- Place the existing themed scrollbar in the right outer inset; use a 12-DIP scrollbar rail and a 4-DIP card gap. Measure the actual gutter and keep both horizontal insets equal across themes, scaling and scrolling states. Preserve Save/Cancel alignment with the cards.
- Keep the scrollbar visible in every category, disabled when no scrolling is needed.
- Clarify the SimHub button badge legend with “(under Devices)” and a small USB symbol before Devices; append the location to the existing SH tooltip. Badge color and size are unchanged.
- No changes to the 200 × 32 DIP inputs, footer button sizes, vertical alignment, panel headings, settings or device communication.

## v0.9.143 — Final configuration UI polish

- Rename the bottom Device Settings panel to **Options**; keep the main **Device Settings** tab, the expander preference key, and all settings/controls unchanged.
- Align Save/Cancel with the actual right edge of the active settings cards, including the reserved scrollbar gutter. Alignment adapts to the measured layout rather than assuming a scrollbar width.
- Remove the footer divider. Retain light-gray dividers inside configuration panels.
- Preserve 142's bottom alignment, scrollbar behavior, HA information color, fixed window/control dimensions, saved settings, add-ons and device communication.

## v0.9.142 — Panel alignment and footer polish

- On each action-editor category, the last visible panel fills any unused vertical viewport space, with its controls staying top-aligned. If content overflows, natural card heights scroll normally and the last card aligns at maximum scroll. Empty categories also have a matching full-height panel.
- Preserve the existing scrollbar gutter width and hide its visual when content fits; the field column remains stationary.
- Restore the full-width light-gray divider just above Save/Cancel in the shared fixed footer.
- Home Assistant's successful entity-count information is light gray; errors, connection instructions and loading messages retain normal foreground color.
- No changes to version 141's action selection, dimensions, corner radii, add-ons, renderer behavior or USB transport.

## v0.9.141 — Action editor visual polish

- The shared action picker selects the exact dropped or saved action by ID on opening; includes navigation/RGB, API 1 / API 2 actions and Multi Action step types. Initial theme-driven selection changes cannot overwrite the draft.
- RaceDash-owned titleless dialog chrome has a 2-DIP border and the same 6-DIP rounded corners as its internal panels. The sidebar and settings panels use a subtle 1-DIP outline.
- All shared color selectors display a centered swatch and “Choose color” on one line, with unchanged 200 × 32 DIP editor control dimensions.
- All configuration-panel headings use #B0B0B0 with a matching thin divider underneath.
- The shared action-editor sidebar supplies one centered “Live Preview” caption in light gray wherever an actual preview is present. Internal Multi Action step dialogs without button previews do not show a misleading caption.
- No changes to Home Assistant alignment, saved settings, renderers, add-on packages, device/USB communication, or automatic SimHub startup.

## v0.9.140 — Standardized action configuration (test build)

- Fixed 760 × 700 DIP titleless action editor; permanent preview/sidebar with General, Appearance and Alignment. Independently scrollable card panels; last card uses zero bottom margin so its edge aligns with the sidebar at maximum scroll. Save/Cancel fixed below.
- Shared 200 × 32 DIP selection controls and 32 × 18 toggle switches; Font Outline wording and contextual outline fields.
- Navigation and RGB assignments use the same editor on drag-and-drop and right-click, including destination and brightness controls. Existing native SimHub assignments retained.
- Home Assistant connection panel first; entity/service controls in General; state appearance separate. Multi Action retains its sequence editing.
- API 1 / API 2 add-ons retain action IDs and stored settings. Optional API 2 field Section metadata overrides automatic category selection. Only settings already implemented by each renderer are exposed.
- RaceDash-owned Add-on messages, restart prompt, application picker, connection dialog and color picker use the same titleless border; OS file/color pickers and emergency native message fallback remain native.
- Startup banner now says “Configure SimHub buttons under Devices → FIFINE AmpliGame D6.”
- Transport, button artwork rendering, installed add-on manifests, device settings and SimHub automatic startup remain unchanged. Windows compilation and actual WPF/hardware validation are pending.

## v0.9.139 — Identification badge legend

- Adds a compact vertical legend with the standard information icon and "RaceDash badges:" heading directly below "Show RaceDash button identification badge", within its existing Device Settings group and before the divider and startup warning toggle.
- The four rows read RaceDash action, SimHub button, Folder, and Back Button (folder navigation). They reuse the actual 14-DIP deck badge renderer, RD/SH labels, folder glyph, white Undo vector and SimHub accent resource; the 12-DIP muted text matches the existing informational labels.
- The legend remains visible even when deck identification badges are hidden. No changes to the persisted setting, actual button artwork, other formatting, profiles, add-on API, hardware transport or installer.
- Based on v0.9.138. Static checks and archive verification completed; Windows compilation and visual/device validation pending.

## v0.9.138 — Optional identification badges

- Adds "Show RaceDash button identification badge" as its own Device Settings group immediately before "Do not show warning banner at startup", with the existing standard dividers, row height, toggle dimensions and label alignment.
- Defaults to enabled, preserving the v0.9.137 display. The setting is saved in the existing local UI preferences and restored when RaceDash is reopened or SimHub is restarted. The toggle immediately shows or hides all four physical-deck-preview corner badge types: RD, SH, folder and Back. It never alters actual LCD button artwork, existing hover tooltips, button actions, keyboard shortcuts or theme bindings.
- Based on v0.9.137. No other GUI formatting, USB/telemetry, RGB, profile, add-on API, asset or installer changes. SimHub automatic startup remains enabled after a successful install.
- Static source, packaging and independent behavior-model checks completed. Windows compilation and visual/device validation remain pending.

## v0.9.137 — Panel alignment and themed deck badges

- Removes the former Explorer layout wrapper and places Explorer and Add-ons directly in the same grid row, with identical top alignment and a one-way binding to the Add-ons border height. Both panels now use a single calculated height rather than separate height assignments. Existing widths, internal scrolling, margins, colors, fonts, headers, icons and action rows remain unchanged.
- Keys with no RaceDash action or folder assignment show the exact tooltip "Button used by SimHub", whether empty or assigned to SimHub. Existing RaceDash action, folder and reserved Back-button tooltips remain unchanged. Initial and live tooltips use the same stored-assignment logic; profile-preview tooltips are unchanged.
- Standardizes the four GUI corner badges: RD for any RaceDash/Add-on action, SH for SimHub-owned or unassigned buttons, the existing folder glyph for folders and a white left-facing vector Undo arrow for Back. Each uses the same original 14×14 DIP badge, position and theme-accent DynamicResource, so theme changes propagate without a plugin restart. Physical LCD artwork and Explorer artwork are unchanged.
- Based on v0.9.136. No USB transport, keyboard/context menu behavior, other GUI formatting, add-on API/rendering, assets or installer changes. Automatic SimHub startup remains in Install.cmd.
- Static checks and independent layout/tooltip behavior-model tests completed. Windows compilation and visual/device verification pending.

## v0.9.136 — Action button context menus

- Moves Configure Action and Delete Action to the right-click menu of each RaceDash action button in the deck preview, using the same native context-menu style introduced for page indicators. The clicked key is selected and its exact page ID is captured. Existing configuration dialogs, add-on types, and double-click/drag navigation behavior remain intact.
- Press Delete with an eligible action selected and the deck preview focused to use the same removal operation as the context menu. Both paths ask for confirmation and revalidate the page and assignment. Holding Delete does not repeat the operation. The former native SimHub action remains intact.
- Real folders and the reserved Back button remain configurable but are not eligible for the action-deletion shortcut. Real-folder deletion remains in its existing confirmation-protected editor. Empty/native-only buttons and import-preview keys are not treated as RaceDash actions.
- Removes the two Add-ons footer buttons and changes the existing footer label to "Drag an action onto a button and right click for options". Preserves existing button artwork, styles, sizes, side-panel height matching, Explorer Home icon color, page indicators, and other UI formatting.
- Install.cmd now launches SimHubWPF.exe from the resolved SimHub installation folder on successful installation and exits without a success pause. If SimHub is already running, it does not launch a duplicate. Failed installations do not start SimHub; a launch failure is identified separately.
- Based directly on v0.9.135 (and therefore the approved v0.9.128 transport). No display/USB, telemetry, wake/sleep, RGB, add-on rendering, API contract, assets or profile changes. Temporary-background verification remains deferred.
- Static source, packaging, and independent behavior-model checks completed. Windows compilation, actual context menu/keyboard behavior, launch behavior and physical device testing are pending.

## v0.9.135 — Page indicator management (v0.9.128 baseline)

- Removes the Page Management panel and expands RaceDash Explorer to the full height shared with the Add-ons panel. Explorer Home icon is white; all other existing panel styling, widths, search, tree rows, chevrons, icons, action rows, Device Settings and Add-ons formatting are unchanged.
- Places a compact Create Page (+) button immediately after the last live page indicator, using the existing compact Explorer button style. The centered marker row scrolls horizontally only when necessary. Adds "Right click page indicator for options" below it.
- Right-click any live page indicator to configure that exact page. Non-Home pages also offer Make this page Home and Delete Page. Home cannot be deleted. The existing page dialogs and left-click/arrow navigation are retained. Deletion confirmation identifies the selected page; deleting an inactive page preserves the active page, including an open folder.
- Profile import preview remains read-only: preview markers have no management menu or +, and the new hint is hidden. All management operations recheck device readiness and the target ID before changes.
- Based directly on the approved v0.9.128 archive; none of the experimental v0.9.129–134 USB changes are included. Background Probe verification remains deferred. USB, telemetry, RGB, sleep/wake, add-on API, installer, and assets are unchanged.
- Static source and behavioral-model checks completed; Windows compilation, actual WPF presentation, and physical device testing are pending.

## v0.9.128 — LCD transport profiling

- Adds lightweight per-report timing to the synchronized live LCD path. The existing 25 ms window, JPEG quality, packet sizes, packet sequence, write/flush order, and one STP commit remain unchanged.
- Every five seconds while live updates are occurring (including single-key updates), RaceDash.log records a `Transport live profile` line with preparation time, staged transfer time, JPEG payload bytes, HID report size/count, data/BAT/STP report counts, host report bytes, total synchronous Write and Flush times, command/data write time, and report write latency statistics.
- Profiling uses monotonic timestamps and in-memory counters, not a per-report disk trace. It is confined to live synchronized transactions; other transport paths run their original code. Full USB tracing can still be enabled separately, but it distorts timing, and the profile records whether tracing was enabled.
- These are host-side timings, not a direct measurement of physical USB bus utilization or firmware display latency. The diagnostic build does not claim a speed improvement; the next optimization will depend on measured report sizes and write/flush behavior.
- Device Settings, Add-ons, clock/API functionality, navigation, RGB and wake/restore code are unchanged. v0.9.127 remains the working synchronized rollback reference.
- Static source/packet checks passed. Windows compilation and physical testing pending.

## v0.9.127 — Synchronized live LCD refresh test

- Normal visible button updates now collect the latest changed frames over a bounded 25 ms interval, prepare JPEGs before staging, transfer all changed keys in one existing BAT transaction sequence and issue exactly one STP commit. No CLE is used for live refresh. Unchanged images are retained without retransmission.
- Pending USB input and page changes are checked before staging and between JPEG preparations. Once a group begins staging, complete it atomically at the existing display commit boundary before servicing pending input. Identical dirty faces reuse the prepared JPEG, while per-key frame caches remain populated.
- The former maximum-two-key incremental path remains available as a diagnostic opt-out. Page/navigation and modal full-page batches, modal incremental updates, dark-state behavior and one-key wake restore retain their established paths. RGB commands, device settings, Add-ons UI and APIs are unchanged.
- New trace/log markers record group size, coalescing delay and transfer time. Utilities/Disable-Live-Sync.cmd and Enable-Live-Sync.cmd switch the mode after SimHub restart.
- This is a test build, not a guarantee of hardware-level simultaneity: SimHub provides independent image callbacks. Frames arriving outside the coalescing interval can still land in a later batch. Test for visual flashing synchronization, input latency and device stability.
- Source checks and independent timing/count checks passed. Windows compilation and physical testing pending.

## v0.9.126 — Add-ons management layout

- Places Add-on Management, Import Add-on and Add-on Folder on one header row. Import remains theme-accent colored; Folder, Configure and Delete retain their existing neutral style.
- All five management buttons (including the conditional Restart SimHub button) share 116x30 DIP dimensions and right alignment. Existing installed add-on row artwork and 24x24 icon containers remain unchanged.
- Reuses the Device Settings information label and its original 16-DIP information glyph immediately above one divider. The old titled-group decoration is replaced with a flat section; the shared Device Settings separator is hidden only on the Add-ons tab, eliminating the extra lower line.
- When a restart is pending, the original warning text and Restart SimHub action occupy a conditional compact row below the divider. The installed list and Built-in labels remain intact. Narrow panels have horizontal scrolling to keep the fixed-size controls accessible.
- No changes to API 1/API 2, clock behavior, add-on import/replace/delete/restart handlers, hardware transport, device settings or other tabs. Source comparisons verified unchanged callbacks and icon/clock/API source files.
- Windows compilation and visual/hardware validation pending.

## v0.9.125 — Add-on API 2.0 (declarative display foundation)

- Introduces a generic manifest-driven field editor and text-layer renderer. API 2 add-ons declare their own fields, action IDs, visibility, time expressions, colors and layout; new display actions need no hardcoded core registration.
- Preserves API 1 handling, built-in actions, the prior six clock assignment IDs, and the standard fixed 640x700 titleless window, preview, theme binding and Save/Cancel layout.
- Digital Clock v1.2.0 is a separate API 2 package: standalone configurable Separator (default colon), independent AM and PM horizontal/vertical anchors, active-only or both indicators, inactive color, and existing typography/time fields. Existing clock settings migrate using generic legacy field names. No clock-specific Separator or indicator renderer is implemented in the core.
- Provides public API documentation and a second independent example add-on to validate the generic contract. The first API 2 milestone is data-only display actions; executable modules, permission isolation, network/telemetry access and press handling remain future work.
- No changes to RGB, USB transport, Device Settings, profile-management UI, restart utility, or other existing action editors. Missing/removed add-ons retain assignments under the existing lifecycle.
- Windows compilation, live SimHub UI validation, physical LCD testing and upgrade/downgrade testing pending.

## v0.9.124 — Single-row profile controls

- Placed all five Profile Management buttons on one 32-DIP row. Import FIFINE D6 Profile, Import RaceDash Profile and Export RaceDash Profile remain aligned with the shared settings column.
- Apply and Cancel are at the far right of the same row, separated from Export by a flexible spacer (minimum 32 DIP). The gap expands when the window has more space. The information note remains immediately below.
- All eight Device Settings buttons retain the existing shared automatic width and 26-DIP height. Narrow windows can use the existing horizontal scrollbar rather than wrapping, clipping or shrinking text/buttons.
- Apply remains neutral gray while disabled and theme-accent colored only when enabled. Native import/export and Cancel remain neutral. Profile import/preview handlers and everything else remain unchanged.
- Windows compilation and visual validation pending.

## v0.9.123 — Profile button colors

- All three import/export buttons consistently use neutral gray.
- Apply uses the live SimHub accent brush only while enabled (red with the current red theme). It returns to neutral gray when disabled; Cancel remains neutral.
- The same existing disabled opacity style, dimensions, labels, hover behavior, profile validation and Apply/Cancel state transitions are preserved. No functional or hardware changes.
- Windows compilation and visual validation pending.

## v0.9.122 — Clearer startup wallpaper controls

- Renamed Remove to Set to RaceDash Default and updated the associated information, status and error text.
- Wallpaper row now reads Browse / Set to RaceDash Default / Set to Blank. All eight buttons retain the same shared automatic width and height; the longest caption determines the shared width.
- Existing wallpaper state behavior is unchanged: the default button clears custom and blank overrides; it remains disabled when the default is already active. No changes to startup rendering, USB transport, profiles, or other configuration controls.
- Windows compilation and visual/hardware validation pending.

## v0.9.121 — Device Settings grouping and blank startup wallpaper

- Grouped RGB control and theme matching together, with the RGB information immediately below. Grouped Soft Button Turn Off and Sleep Mode together, with the restored and clarified wake-up information immediately below. Preserved wallpaper and profile management groups; moved the warning banner preference to the very bottom.
- Added Set to Blank next to Browse and Remove. All eight action buttons use the existing equal shared dimensions; all settings retain the 32-DIP row height, shared label column, and four standardized information rows.
- Set to Blank generates a persistent, fully black, opaque 800x480 PNG in a separate local wallpaper file, leaving the original image and any previous custom copy intact. Both preview and the two startup rendering paths select the blank override before the custom/default image. Browse switches to a valid newly selected custom image; Remove clears both local overrides and restores the default. Remove is available in custom or blank mode; Set to Blank is disabled when already blank.
- The setting applies on the next device initialization. It does not change the active page, button assignments, sleep/soft-off state or RGB ring. No new USB command, startup timing change or attempted fix for the pre-existing startup flicker. The current profile import persistence caveats remain; back up local data before testing real imports.
- Wallpaper files are written via a temporary PNG and atomic replacement. Existing file picker and 800x480 validation, profile actions and Apply/Cancel lifecycle, theme sync, and RGB transport are otherwise unchanged.
- Windows compilation and live SimHub/physical device tests pending.

## v0.9.120 — Consolidated Device Settings

- Unified the five toggles, startup wallpaper and Profile Management into one Device Settings expander, still expanded by default. Removed the separate Profile Management expander.
- Five non-wrapping labels in the approved order, using the exact approved wording; shared automatically sized label column and uniform 32-DIP rows, including Sleep Mode.
- Wallpaper and profile actions align at the same position as the toggles. All seven buttons use the same auto-sized shared width (minimum 120 DIP), and 26-DIP height, with the original 13-DIP button font. No caption wrapping or font-size reduction. Horizontal scrolling is available when the panel is too narrow for the single-row layout.
- Exact profile captions: Import FIFINE D6 Profile, Import RaceDash Profile, Export RaceDash Profile. Apply/Cancel align to the last two slots and remain visible but disabled until a valid FIFINE profile is staged; native profile operations retain their existing confirmation/guard behavior.
- Three matching neutral information rows (RGB mode, wallpaper dimensions/types and FIFINE import). Wallpaper active/default status and thumbnail are available by hovering over the wallpaper row; startup wallpaper rendering and file picker/validation are unchanged. Sleep explanation is now a tooltip.
- Existing preview navigation, file dialogs, import/export implementation, profile persistence behavior, manual RGB and theme sync, USB transport and action editors are unchanged. No actual profile changes were run in this build environment.
- Windows compilation and live SimHub layout/behavior testing pending. Existing release-audit profile import persistence warnings still apply: back up local data before testing real import operations.

## v0.9.119 — Match SimHub theme color

- Device Settings: added a matching toggle immediately below Enable RGB Ring control. Default off; preference persists across restarts.
- When enabled, both the virtual RGB ring and physical RGB output follow SimHub's current AccentColorBrush live, sampled on the UI dispatcher every 500 ms, including when RaceDash is not displayed. If the brush is not available yet, retain the last resolved theme accent (or use the existing manual output until first resolution).
- Theme matching uses a solid accent while the ring is on. The existing brightness and On / Off actions continue to work. Manual RGB settings are retained, including the selected effect, and become active again when theme matching is turned off. The existing manual mixer may temporarily preview its draft while open.
- The option is unavailable while Enable RGB Ring control is off, and keeps its previous checked state. Existing sleep/display behavior and RGB master control remain unchanged.
- Uses the existing serialized RGB transport and packet deduplication. No new HID commands, mode-switch attempts, USB timing changes, or repeated configuration writes on theme changes.
- Windows compilation, SimHub resource resolution at runtime and physical device testing pending. Custom RGB hardware mode may still require the established double press.

## v0.9.118 — Action editor font size and outline

- All RaceDash-owned action windows using the shared shell now have a subtle neutral gray, square-corner 1-DIP outline. Fixed 640 × 700 DIP dimensions and title-bar-free layout are unchanged.
- Font size dropdowns list whole numbers only, in 1-unit increments. The control is 90 DIP wide and left aligned. Existing supported ranges remain 6–40 for standard appearance and 8–90 for Clock, Calendar and DateTime add-ons.
- Existing fractional values are rounded to the nearest whole number for the editor draft (e.g. 63.9502754 → 64). Opening or cancelling the editor does not write changes. Save commits the selected size using the existing persistence path.
- Status label, hardware communication, all action logic, theme bindings, other controls, install scripts and native SimHub editors are unchanged from v0.9.117.
- Windows compilation and live SimHub visual tests pending.

## v0.9.117 — Connection status and standard action window

v0.9.117 test candidate from user-confirmed v0.9.116.
- Existing header status updates before loading/import early returns; no new header elements.
- Shared 640 x 700 DIP title-bar-free, non-resizable action window with fixed Save/Cancel footer, scrollable fields, theme inheritance and existing previews where available.
- All RaceDash-owned action editor routes: navigation, RGB, folder/back, Toolbox (app, URL, hotkey, text, Multi Action), Home Assistant, Clock, Calendar and generic DateTime add-ons; nested macro step editor also uses shell.
- Numeric font dropdown preserves existing size ranges (6–40 appearance, 8–90 clock/calendar) and existing fractional selections. Brightness/color sliders unchanged.
- Existing action-specific fields and persistence logic retained; this is shell standardization, not a unified appearance data model. Native SimHub editors and auxiliary pickers remain unchanged.
- Windows compilation and physical/UI validation pending.

## v0.9.116
- Visual-only: use one shared category icon renderer in Add-ons and Add-on Management, with the RGB Ring represented by a simple rounded rectangle.
- Existing category labels, action icons, assignments, and all behavior unchanged.

## v0.9.115
- Visual-only: Explorer Home icon uses user-approved neutral medium gray (#999999) rather than darkened theme accent. All other appearance and functionality unchanged.

## v0.9.114
- Visual-only: lighter theme-derived banner tint with a small inset, retaining the v0.9.113 warning content spacing.
- Explorer Home icon uses a fully opaque, 25% darker theme accent; page indicator Home icon unchanged.
- All unrelated behavior unchanged.

## v0.9.113
- Visual-only: warning banner top and bottom padding 12 → 18, horizontal padding unchanged.
- All behavior and unrelated source files preserved from v0.9.112.

## v0.9.112 — Font size selector and title outline
- Editable font-size dropdown (6–40), font border enable option, separate border color and thickness presets.
- Optional outline for single-line and multiline RaceDash titles, including Home Assistant.
- Existing appearance is unchanged when the border is disabled. No changes to action execution, installed add-ons, credentials or USB transport.
- Windows validation pending.

## v0.9.111 — Multiline titles
- Existing RaceDash title editor supports Enter, selection replacement and multiline editing.
- Measured multiline rendering in folder/custom image, default icon, Toolbox, Navigation, RGB and HA appearances; preserves single-line code paths.
- Explorer uses single-line labels without modifying the stored title.
- No changes to Send Text execution or device transport; Windows validation pending.

## v0.9.110 — Send Text multiline editor
- Dedicated multiline text entry explicitly handles Return at the caret, preventing dialog-level Enter handling from interfering.
- Standalone and Multi Action use the same editor; preserves actual line breaks and optional extra Enter after all text.
- Existing text playback, keyboard timing, HA, and hardware transport unchanged.
- Windows UI testing pending.

## v0.9.109 — Automatic Home Assistant icons
- Read-only registry icon lookup, state attribute icons, default domain/device-class icons and friendly names.
- Local embedded MDI masks, license and attribution; no separate download or package dependency.
- Supports custom pictures, state colors, individual icon color and existing remove/restore behavior.
- No change to Home Assistant v1.0.0 add-on manifest, device transport, banner or credential format.
- Windows compilation and live testing pending.

## v0.9.108 — Home Assistant test branch
- Based on v0.9.106, excluding the independent v0.9.107 visual-only warning banner task.
- Added separately imported Home Assistant manifest registration and native connector, entity/service search, connection configuration with DPAPI CurrentUser storage, configurable state-dependent appearance, read-only Entity State, and Home Assistant Multi Action step.
- Polls Home Assistant REST states while relevant keys are active; requests run outside the HID lock. No new executable add-on format, hardware transport or banner changes.
- Windows compile, Home Assistant server and device testing pending.

## v0.9.106
- Built-in Hotkey, Send Text and Multi Action Toolbox actions.
- Ordered editable step list, drag reordering, configurable delays, stop-on-error and profile persistence.
- Windows keyboard input with timed key release, physical layout and Unicode fallback, no clipboard; foreground change guard during text.
- Native SimHub source-button step, Open App/URL, existing Page Navigation and RGB commands.
- Preserve hardware loop and existing app-icon retrieval. RGB updates use the same shared state logic; no new HID packets.
- Windows compilation and physical validation pending.

## v0.9.105
- Improve automatic Open App icon extraction for desktop applications, registered Store applications and browsed executables.
- Use Windows Shell item image factory, registered icon resources and executable icon extraction with layered fallbacks.
- Refresh existing Open App assignments when Configure Action opens; add Refresh App Icon retry. Keep prior saved icon if refresh fails.
- Preserve appearance preferences, Save/Cancel, app launch implementation and hardware handling.
- Windows compilation and physical testing pending.

## v0.9.104
- Built-in Toolbox with wrench icon, Open App and Open URL, searchable and reorderable action rows.
- Windows AppsFolder chooser (registered desktop and Store apps), local executable browse, application icons and optional direct website favicon retrieval.
- Reuses native button appearance editor, live preview, transactional Save/Cancel, existing assignment/profile format, and physical key-down dispatch.
- Add-on Management lists Page Navigation, Toolbox and RGB Ring as permanent built-ins. External add-on package format unchanged.
- Preserve v0.9.103 RGB, startup, sleep and restart implementations. Windows compilation and physical verification pending.

## v0.9.103
- Local accent-aware templates for all four existing toggles and the new persistent startup warning preference (default off).
- Avoid redundant wallpaper transfer after successful pre-DIS staging; hardware startup behavior requires validation.
- Schedule bounded RGB resend from first actual packet, not from revision time. Hardware Custom mode switching remains unverified and is not implemented.
- Windows compilation and device testing pending.

## v0.9.102
- Transactional RGB color mixer with live preview, Confirm and Cancel.
- Bounded RGB resend on startup, reconnect and enable. No new USB commands.
- LCD startup unchanged.

## v0.9.101
- Persistent RGB transport enable toggle, default ON; re-enable forces resend.
- Keep loading state through startup RGB settings load.
- No new hardware mode command; startup flicker and mode activation remain open.

## v0.9.100
- Startup-only black JPEG batch and first active-page clear suppression; retain established wallpaper sequence.
- Reload saved RGB settings on connection. No unverified mode/backlight commands.
- Windows and hardware validation pending.

## v0.9.99
- Configurable Home page using persistent page order; existing page IDs preserved.
- Former legacy Home can be hidden without deleting its root data.

## v0.9.98
- Replace PowerShell restart script with standalone C# helper, readiness handshake, bounded exit wait and duplicate check. Preserve SimHub Exit handler.
- Windows compilation and restart validation pending.

## v0.9.97.2
- Center action instruction; dynamic shared side height based on visible list extent and viewport.
- 14 DIP banner text and 32 DIP warning icon; simplify add-on description to two rows.
- Windows validation pending.

## v0.9.97.1
- Startup banner with session dismissal and dynamic accent.
- Add-on management spacing, plus/minus controls, shared side column height increased 50%, Profile Management collapsed on view creation.
- Restart helper readiness handshake, shell launch and Restart.log diagnostics. Windows validation required.

## v0.9.97
- Add-on controls above installed list; simplified heading.
- Restart uses SimHub Exit handler with bounded external wait; pending state compares loaded and installed manifests.
- Restart dialog inherits owner theme. Windows validation required.

## v0.9.96

- Hide the deck illustration and its page navigation controls on the Add-ons tab; restore them on Device Settings.
- No changes to add-on packages or hardware communication.

## v0.9.95

- Move Digital Clock registration to the independent data-only Digital Clock add-on v1.0.0.
- Preserve legacy clock IDs, settings and ordering preferences.
- Clock rendering remains native; missing add-on retains assignments.
- Bind clock configuration window colors and typography to its existing owner.
- Windows compilation and hardware validation pending.

## v0.9.94

- Extend existing themed message helper to remaining RaceDash messages.
- Hide calendar-only labels in Digital Clock configuration.
- Preserve configuration windows and hardware logic. Windows runtime validation pending.

## v0.9.93
- Restore v0.9.91 baseline. Test isolated themed add-on management message dialogs only.
- Existing configuration windows, layout and hardware unchanged. Windows validation pending.

## v0.9.91 — Add-on naming and icons
- Rename user-facing RaceDash extensions and Toolbox to Add-ons.
- Optional allowlisted manifest Icon; shared native icon in Add-ons and Add-on Management.
- Preserve legacy IDs, preferences, package format and hardware behavior.

## v0.9.90 — GUI corrections
- Action tooltips use actual action categories and friendly names.
- Remove top-level Explorer navigation badge; retain nested folder and deck badges.
- Digital Calendar uses a calendar glyph bound to the category foreground.
- No hardware or navigation behavior changes.

## v0.9.89 — GUI cleanup
- Shared Home icon in Explorer and page indicators, dynamic SimHub accent.
- Removed numerical page counter in live and imported profile preview.
- Friendly extension action labels; retained internal IDs.
- Symmetric central deck column margins; visual verification pending.
- No USB, RGB or navigation behavior changes intended.

## v0.9.88 — Action appearance

- Render titles on RGB and navigation icons; unify folder and Back appearance previews.
- Persist default icon suppression and allow restoring default icons.
- Configure absolute brightness and increment/decrement steps in appearance dialog.
- Invalidate previous disk frame cache. Clock editor and USB transport unchanged.

## v0.9.85

v0.9.85: RGB recovery test. End incremental wake phase after an idle pass instead of requiring every LCD slot to have a frame; invalidate RGB packet cache on wake; log static RGB writes and effect changes. Existing CRTA packet and USB serialization retained. Windows/hardware validation pending.

## v0.9.84 — External navigation wake fix
- Reset the display inactivity timer for connected external navigation commands, including page boundaries.
- Preserve manual display-off, navigation guards and existing incremental LCD restore.
- Windows compilation and hardware testing pending.

## v0.9.83
- Restore automatic folder outline icons, including existing folders without custom pictures.
- Show folder icon color control and paintbrush on Choose picture.
- Refresh disk frame cache for updated artwork.
- Windows compilation and hardware testing pending.

## v0.9.82 — GUI alignment test
- Align Toolbox action labels and grips in fixed columns, preserving action icons.
- Equal-height Explorer and Toolbox headers; reserve a dimmed grip for fixed Home.
- Windows visual and compilation validation pending.

## v0.9.81 — experimental test
- Built-in clock actions and font settings; hidden Plugins tab; matching profile expander; Toolbox icons and reorder handles.
- Windows compilation and hardware testing pending. Home remains fixed; no insertion-line adorner yet.

## v0.9.80
- Refresh startup wallpaper status and preview after selection or removal; restore bundled default and disable Remove when no custom image exists.
- Load preview images without retaining file handles; report removal errors. No USB transport changes.

## v0.9.79
- Increase page navigation dot font size from 15 to 18.75 (+25%) in live and profile previews. Preserve theme bindings, padding and navigation behavior.

## v0.9.78
- Bind primary buttons, hover borders, tab separator and Device Settings header to the native dynamic accent resource.
- Preserve existing native expander styles and dynamic selection accents. No layout or transport changes.

## v0.9.77
- Move the horizontal separator below the complete Explorer, deck and Toolbox layout, above Profile Management.
- Preserve shared side-list height and page dot size.

## v0.9.76
- Extend both side lists using a shared height and 25% of the smaller baseline list area.
- Keep Page Management and Toolbox footer sizes unchanged.
- Increase page dot font size from 12 to 15 in live and import previews.

## v0.9.75
- Suspend automatic sleep while SimHub reports a running game.
- Restart inactivity countdown when game stops.
- Restore LCD incrementally after wake; defer RGB writes during restore.
- Preserve explicit display off and existing USB packet formats.

## v0.9.74
- Per-button Icon Color beside Font Color using the existing RaceColorPicker.
- Live preview and saved color for generated RGB and Home/Next/Previous navigation icons; custom images override generated art.
- Refresh generated frame cache.

## v0.9.73
- Shared brightness icon geometry: 3, 5 and 9 rays.
- Persist Device Settings, Toolbox and Explorer expansion states and sleep dropdown/toggle.
- Keep explicit action configuration Save/Cancel; invalidate generated frame cache.

## v0.9.72
- Automatic RGB deck icons and matching Toolbox icons.
- Next/Previous Color palette badges and reverse color cycling.
- Invalidate old frame cache; preserve LCD encoder and USB transport.

## v0.9.71
- Replace RGB Set Effect and Next Effect reel icons with sparkles.
- Preserve all other icons, hardware and layout.

## v0.9.70
- Refresh RGB Toolbox palette, bulb, reel and power icons; distinguish brightness increase/decrease.
- Preserve v0.9.69 hardware and layout.

## v0.9.69
- Restore package folder structure; no functional changes.

## v0.9.68 — v0.9.55 hardware baseline + v0.9.67 LCD alignment
- Backport only the LCD encoder; preserve v0.9.55 RGB and USB code.
- Use distinct cache keys to avoid stale LCD images.
- No telemetry integration.

## v0.9.40
See V0.9.40-TEST.txt.

## v0.9.39
See V0.9.39-TEST.txt.

## 0.9.37
- Add HID report diagnostics; preserve transport behavior.
- Correct RGB test flag instructions (NativeBridge subfolder).

## v0.9.35
- Align device toggles, increase spacing, add Sleep Mode enable toggle and rounded timeout selector.

## 0.9.35
- Flatten Device Settings: remove nested expanders, add plain headings and separators. Preserve existing controls and handlers.

## 0.9.32
- Unified Device Settings and Customization; bottom collapsible options.
- Local virtual RGB configuration persistence and refresh.
- No new physical RGB commands.
- Windows compilation and runtime testing pending.

# RaceDash changelog

## 0.9.18 — supplied baseline
- Correct native text font units and fit complete words; reimport required to regenerate drawings.
- Match Explorer action rows to Toolbox: 40 px rows, 24 px icons, consistent padding.
- Shared typography: 13 px buttons, 16 px container headings, 14 px category headings.
- Fixed Toolbox footer; action list scrolls.
- Windows compilation and visual validation pending per supplied notes.

## Earlier documented changes
- 0.9.15: Expand all / Collapse all, including nested folders; clear search and preserve location.
- 0.9.14: Explorer visual refinements.
- 0.9.12: Experimental Explorer navigation and partial/full profile import.

## Planned 0.9.19 (not implemented)
- RGB Ring built-in Toolbox actions, following existing formatting.
- Physical RGB protocol verification required.


## 0.9.19 RGB Ring preview
Added eight built-in Toolbox actions using existing WPF row styling and assignment storage. Physical RGB HID commands are not verified and are not sent. Windows build and physical testing pending. Existing installer unchanged. RGB preview state is session-only.

## 0.9.20 — temporary RGB mixer
Runtime-only LCD overlay, channel adjustment, step, white, reset, cancel and apply. Hardware ring remains preview-only. Windows compilation and hardware tests pending.


## 0.9.21 — graphical RGB mixer
Approved 5x3 layout: R-/gauge/R+/black/white; G-/gauge/G+/step/preview; B-/gauge/B+/cancel/OK. Standalone colored symbols, circular gauges only, black backgrounds. Black sets RGB zero without changing power. Cancel discards draft; OK commits session color. Existing overlay lifecycle and installer unchanged. Toolbox icon refinements, hold-repeat and physical RGB commands remain pending. Windows compilation and device validation not performed. Test each key, limits 0/255, step cycle, preview, cancel/OK and original page restoration.


## v0.9.22
RGB mixer icon sizing normalized to a 64-unit target on the 96-unit design grid; 6-unit control and gauge strokes. Existing mapping and behavior retained. Toolbox and other built-in icons not changed. Windows compilation and hardware validation pending; run Install.cmd on the SimHub PC.

## v0.9.23
RGB Ring Toolbox: white outline bulb icons with differentiated rays, palette icons for color, reel icons for effects. Existing power icon, 24 px icon slot, 40 px rows, drag/drop and mixer unchanged. Assigned LCD artwork unchanged. Windows compilation and visual testing pending.


## v0.9.24 effect picker test
14 selectable preset icons and Cancel; RGB Set Effect opens transient LCD page. Existing mixer retained. Spatial animations and physical ring HID output not implemented. Device telemetry integration pending. Windows compilation and hardware testing pending.


## v0.9.25 — live ring preview
All 14 presets rendered in software on the existing device shell at 20 Hz; mixer draft color preview and cancel restoration. Secondary color is fixed DeepPink for this test. Physical HID RGB, telemetry integration, Windows compilation and visual validation remain pending. Test each preset, brightness, off, mixer cancel/apply, and offline preview.

## v0.9.26
- Explicit horizontal icon alignment; configurable Create Folder toolbox action; device Controls panel and SimHub global navigation actions.
- Physical RGB and HID unchanged. Windows compilation and native action registration unverified.

## 0.9.27 — navigation and folder management
- Reordered Page Navigation Toolbox actions as requested.
- Removed standalone Folder Management container; existing Configure Action opens folder and Back appearance editor. Folder deletion is available inside the folder editor with confirmation.
- Home display name is editable; internal Home ID, first position and deletion protection remain unchanged.
- Existing Controls and RGB code retained. Windows compilation and device testing pending.

## 0.9.38
- Default-on experimental static RGB with opt-out.
- Group incremental LCD updates per scan; avoid immediate redundant scan after full batch.
- Retain diagnostics.

## v0.9.44
- Startup wallpaper, bounded page warmup, graceful shutdown blanking.

## v0.9.45
- Persistent startup frame and JPEG cache; remove global 12-second preload cutoff.

## 0.9.46
- Retain navigation controls during ordinary button events; throttle page tree scans and guard refresh reentrancy.
- Warm cached pages as well as uncached pages with bounded image settling; gate startup preview.

## 0.9.48 experimental
- Guard cached images against transient registration clears; omit empty frames from persistent page manifests.
- Keep page management enable state stable during ordinary button presses.

## 0.9.49
- Explicit startup black commit before wallpaper.
- Prioritize pending HID reads and bound incremental LCD bursts; full page batches unchanged.

## 0.9.50
- Experimental pre-DIS clear with opt-out; retain post-DIS clear.
- Direct Home resolution and same-page no-op; navigation host timing diagnostics.
- Existing rendering and RGB loop unchanged except diagnostic logging.

## 0.9.52
- Experimental pre-DIS wallpaper staging; post-DIS resend; opt-out script. Based on 0.9.50.

## 0.9.55
- Based on 0.9.52. Final host readiness polling from 0.9.54 without active-page cache rewrite; skip when soft-off. USB startup sequence unchanged.

## v0.9.88 experimental
Data-only extension manager and date/time rendering API. Restart required.

## 0.9.88
Calendar formats and combined styles; themed restart prompt; compiler warning cleanup. Windows testing pending.
