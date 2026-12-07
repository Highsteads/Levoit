---
title: Home
nav_order: 1
---

# Levoit Purifier for Indigo

This plugin brings Levoit air purifiers into [Indigo](https://www.indigodomo.com). It signs in to your VeSync account, the same one the Levoit app uses, and shows each purifier as an Indigo device you can switch on and off, with its PM2.5, air quality, fan speed, mode and filter life, and actions for everything else the app can set.

Everything goes through VeSync's own servers, the same way the Levoit app does, so the Mac that runs Indigo needs to reach the internet and each purifier needs to be on Wi-Fi and showing in the app.

It was written for the Core 400S, which is proven on a real house. The other Levoit purifiers pyvesync knows (Core 200S, 300S and 600S, Vital 100S and 200S, Everest Air, Sprout Air and the LV131S models) each get their own modes and fan speeds, built from the documents and not yet proven; the [README](https://github.com/Highsteads/Levoit#which-purifiers-it-works-with) lists them.

## What it does for you

- **Shows each purifier in Indigo** — on or off, how clean the air is, the fan speed, the mode and how much life the filter has left.
- **Switches it on and off** like any other Indigo device, so schedules, triggers, control pages and Dashboards can all use it.
- **Sets the fan speed, mode, child lock, display and a switch-off timer**, and resets the filter life after you fit a new filter.
- **Reads the purifier back after every command**, so the device shows what the purifier is doing, not what was asked for.
- **Tells you when a purifier drops off VeSync** and when its filter is nearly worn out.

## Where to go next

| If you want to... | Read |
|---|---|
| Install the plugin and add your first purifier | [Getting started](getting-started.md) |
| Know what each reading means | [Your devices](devices.md) |
| Control a purifier from triggers, schedules and action groups | [Actions and triggers](actions-and-triggers.md) |
| Know what every setting does | [Settings](settings.md) |
| Know what each item in the Plugins menu does | [The plugin menu](plugin-menu.md) |
| Understand what the plugin is doing behind the scenes | [How it works](how-it-works.md) |
| Sort out a problem | [When something goes wrong](troubleshooting.md) |
| See what changed in each version | [Version history](changelog.md) |

## Download

The latest version is always on the [Releases page](https://github.com/Highsteads/Levoit/releases/latest).
