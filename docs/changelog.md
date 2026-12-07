---
title: Version history
nav_order: 9
---

# Version history

The newest version is at the top.

## 1.0.2 — 7 December 2026

Each purifier now gets its own modes and fan speeds.

- Before, the plugin refused every mode but automatic, manual and sleep before it asked the purifier, so pet mode on a Vital 100S or 200S and turbo on an Everest Air could never be set, although the guide said each purifier's own modes were checked. Every purifier was also offered four fan speeds.
- The plugin now takes each model's modes, fan speeds and automatic-mode settings from pyvesync's description of it, and checks every command against them. A command the model does not have is refused with a line in the Event Log naming what it does have, for example "the Core 400S has no pet mode (its modes are automatic, manual and sleep)".
- The Set Fan Speed, Set Mode and Set Automatic Mode Setting menus list what the chosen purifier has. Saving one of those actions with a value its purifier does not have is refused in the dialog.
- A new action opens on a value the chosen purifier has: a Set Mode action for a Core 200S, which has no automatic mode, opens on manual.
- A model whose description in pyvesync does not say which automatic settings it has is still allowed the usual three (default, efficient and quiet), as before. Only a model listed with none, such as the LV-PUR131S, is refused them.
- When a purifier of a model nobody has reported on is linked to a device, the Event Log says so once and asks for a report. Only the Core 400S is proven; the others are built from the documents.
- Nothing changes for a Core 400S: it is offered exactly what it was before.

## 1.0.1 — 3 December 2026

A reply from VeSync that cannot be read is now treated like any other moment when VeSync is out of reach. On 24 October VeSync answered once with an empty device list, and the Event Log showed a red error with a full traceback. Now the plugin simply tries again, and warns only if VeSync stays unreadable, as it does when VeSync cannot be reached.

## 1.0.0 — 24 October 2026

First release.

- Each Levoit air purifier on the VeSync account can be an Indigo switch device, with PM2.5, air quality, fan speed, mode, filter life, child lock, display and whether it is connected as states.
- Actions for fan speed, mode, the automatic-mode setting, child lock, display, a switch-off timer and resetting the filter, each checked before it is sent. The device shows a command at once and holds it while VeSync's status catches up, which on a Core 400S takes one to four minutes.
- Switches the purifier back on after its power has been off (a Core 400S comes back switched off), seen from the plug it runs from or from VeSync.
- A plug that measures power can be named in the device's settings, for the power-cut check and for the Dashboards Air page's power and cost.
- Test Connection, List Account Devices, Refresh All and Show Plugin Info in the Plugins menu.
