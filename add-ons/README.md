# RaceDash Add-ons

Compatible community packages work in Free and Pro. Download the .rdplugin from the add-on folder, then import it through RaceDash → Add-ons and restart SimHub.

| Add-on | Current version | Author |
| --- | --- | --- |
| [Digital Calendar](calendar-test/) | 1.1.4 | MM SimRacing |
| [Digital Clock](digital-clock/) | 1.2.4 | MM SimRacing |
| [Discord](discord-control/) | 1.0.1 | MM SimRacing |
| [SDK example](api2-example/) | 1.0.0 | MM SimRacing |

RaceDash beta2 checks the creator’s public GitHub repository for update metadata. See the [SDK](../sdk-documentation/) for publishing instructions.

Digital Clock 1.2.4 adds independent Left, Right, Top and Bottom padding (0–45 logical pixels). **RaceDash 1.0.0-beta4 or later is required for the padding controls to affect rendering.** Earlier hosts retain 5 px fixed rendering.

## Discord (beta5 or later)

Experimental direct Discord desktop voice control. Import the package in RaceDash and restart SimHub. Configure your own Discord OAuth2 application using the Developer Portal; add `http://localhost` under OAuth2 Redirects. RaceDash uses local Discord IPC and requires your authorization plus Discord RPC permissions (or tester eligibility). Never share your client secret. Voice actions operate on the real Discord desktop voice state. Camera, screen sharing, soundboard and notification toggles are not available in this test.
