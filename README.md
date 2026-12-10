# Levoit Purifier for Indigo

**Watch and control Levoit air purifiers from Indigo, through your VeSync account.**

**Version:** 1.1.1 | **Author:** CliveS & Claude | **Needs:** Indigo 2025.2 or later and a VeSync account

**[Read the full guide](https://highsteads.github.io/Levoit/)** — setting up, what everything means, and what to do when something goes wrong.

---

## What it does

This plugin lets [Indigo](https://www.indigodomo.com) show and control Levoit air purifiers. It signs in to your VeSync account, the same one the Levoit app uses, and reaches each purifier through VeSync's servers, so the Mac that runs Indigo needs to reach the internet.

- **Shows each purifier as an Indigo device** — on or off, PM2.5, air quality, fan speed, mode and how much life the filter has left, and which modes, speeds and automatic settings its model has, for other plugins to read.
- **Switches it on and off** like any other Indigo device, from schedules, triggers, control pages and Dashboards.
- **Sets everything the Levoit app sets** — fan speed, mode (including pet mode on the Vital 100S and 200S and turbo on the Everest Air), the automatic-mode setting, child lock, display, a switch-off timer, and resetting the filter after you fit a new one.
- **Checks every minute** (you can choose how often, down to 30 seconds). A command shows in Indigo at once and is held there while VeSync's own status catches up, which can take a few minutes.
- **Tells you in the Event Log** when a purifier drops off VeSync, and when its filter needs changing.

It is built on [pyvesync](https://github.com/webdjoe/pyvesync), which Indigo installs for you when the plugin first starts.

## Which purifiers it works with

Each model has its own modes, fan speeds and automatic-mode settings, and the plugin takes them from pyvesync's description of that model. The action menus list only what the chosen purifier has, and a command it does not have is refused with a line in the Event Log naming what it does have, so nothing is sent.

| Model | Modes | Fan speeds | Status |
|---|---|---|---|
| Core 400S | automatic, manual, sleep | 1 to 4 | Proven here |
| Core 200S | manual, sleep | 1 to 3 | Built from the documents, not yet proven |
| Core 300S | automatic, manual, sleep | 1 to 3 | Built from the documents, not yet proven |
| Core 600S | automatic, manual, sleep | 1 to 4 | Built from the documents, not yet proven |
| Vital 100S, Vital 200S | automatic, manual, sleep, pet | 1 to 4 | Built from the documents, not yet proven |
| Everest Air | automatic, manual, sleep, turbo | 1 to 3 | Built from the documents, not yet proven |
| Sprout Air | automatic, manual, sleep | 1 to 3 | Built from the documents, not yet proven |
| LV-PUR131S, LV-RH131S | automatic, manual, sleep (no automatic-mode settings) | 1 to 3 | Built from the documents, not yet proven |

The lists come from pyvesync 3.4.2 and 3.6.0, which agree on every model above. pyvesync 3.6 also knows the Vital Pet, Vital Pet Pro, Core 300S MaxAQ and Eleva 500X; a new install gets the newest 3.x, and those models then appear with their own lists, also built from the documents and not yet proven. When you add a purifier of a model nobody has reported on, the Event Log says so once. If you have one, please say how it behaves in the [issues](https://github.com/Highsteads/Levoit/issues).

## Installing

1. Go to the [Releases page](https://github.com/Highsteads/Levoit/releases/latest) and download `Levoit.indigoPlugin.zip`
2. Unzip the downloaded file — you will get `Levoit.indigoPlugin`
3. Double-click `Levoit.indigoPlugin` — Indigo will install it automatically

## Setting it up

1. Put your VeSync email address and password in `IndigoSecrets.py` as `VESYNC_USERNAME` and `VESYNC_PASSWORD`, or open **Plugins → Levoit Purifier → Configure** and fill them in there. Set the account's country if it is not the UK.
2. Choose **Plugins → Levoit Purifier → Test Connection**. The Event Log should say the test passed and list your purifiers.
3. Create a **New Device**, choose **Levoit Purifier** and **Levoit Air Purifier**, pick your purifier from the list and click **Save**.

The [full guide](https://highsteads.github.io/Levoit/) goes through each step, explains every reading and setting, and covers what to do if something does not work.

## What's new

**v1.1.1** — Faults found in a review. A purifier VeSync will not give a status for, or a sign-in that has lapsed, no longer shows old readings as current. A command VeSync accepts is not called a failure when the read-back fails. Switch on when power returns no longer undoes the switch-off timer. While VeSync has refused the sign-in or asked the plugin to slow down, nothing at all is sent to it until the wait is over or the password changes. A command that has waited more than a minute is dropped.

**v1.1.0** — Each purifier now gets its own modes and fan speeds. Before, the plugin refused every mode but automatic, manual and sleep before it asked the purifier, so pet mode on a Vital 100S or 200S and turbo on an Everest Air could never be set, and every purifier was offered four speeds. The Set Fan Speed, Set Mode and Set Automatic Mode Setting menus now list what the chosen purifier has, taken from pyvesync's description of its model, and anything else is refused with the reason. Three new device states, supportedModes, supportedFanLevels and supportedAutoPreferences, list the same choices for other plugins, such as Dashboards' Air page. A Core 400S is offered exactly what it was before, and gains the three new states.

**v1.0.1** — A reply from VeSync that cannot be read is now treated like any other moment when VeSync is out of reach. On 24 October VeSync answered once with an empty device list, and the Event Log showed a red error with a full traceback. Now the plugin simply tries again, and warns only if VeSync stays unreadable, as it does when VeSync cannot be reached.

Every version is listed in the [version history](https://highsteads.github.io/Levoit/changelog.html).

## Authors & licence

Vibed into existence by **CliveS**, who knew what he wanted, argued until he got it, and tested it on a real house. Typed at inhuman speed by **Claude** (Anthropic), who mostly did as it was told.

© 2026 CliveS · [MIT licence](LICENSE) — copy it, fork it, bend it, break it, fix it, ship it. If it breaks, you get to keep both pieces.
