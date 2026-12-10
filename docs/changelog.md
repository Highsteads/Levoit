---
title: Version history
nav_order: 9
---

# Version history

The newest version is at the top.

## 1.1.1 — 10 December 2026

Faults found in a review of the code. None of this has yet been tried on a purifier.

- If signing in to VeSync again failed, the library stopped fetching without saying so, and old readings went on showing as current. The plugin now treats that as VeSync being out of reach and signs in afresh.
- A purifier whose status cannot be read keeps its other purifiers' updates going, is not written with old readings, and after three checks in a row shows "not answering".
- A command VeSync accepts is no longer reported as failed because reading the status back failed. The Event Log says it was accepted and the status is not known.
- Switching off from Indigo is remembered before the command is sent, so a lost reply cannot let the power restore switch it on again.
- A switch-off timer set from Indigo is remembered, so **Switch on when power returns** does not switch the purifier back on when the timer ends. A timer set in the Levoit app is not known to the plugin.
- While VeSync has refused the sign-in, or said it is being asked too often, no action, menu item or retry calls it until the wait is over. Changing the password ends the wait at once.
- A command that has waited more than 60 seconds is dropped with a warning, and no more than five are sent at a time.

## 1.1.0 — 7 December 2026

Each purifier now gets its own modes and fan speeds.

- Before, the plugin refused every mode but automatic, manual and sleep before it asked the purifier, so pet mode on a Vital 100S or 200S and turbo on an Everest Air could never be set, although the guide said each purifier's own modes were checked. Every purifier was also offered four fan speeds.
- The plugin now takes each model's modes, fan speeds and automatic-mode settings from pyvesync's description of it, and checks every command against them. A command the model does not have is refused with a line in the Event Log naming what it does have, for example "the Core 400S has no pet mode (its modes are automatic, manual and sleep)".
- The Set Fan Speed, Set Mode and Set Automatic Mode Setting menus list what the chosen purifier has. Saving one of those actions with a value its purifier does not have is refused in the dialog.
- A new action opens on a value the chosen purifier has: a Set Mode action for a Core 200S, which has no automatic mode, opens on manual.
- Automatic-mode settings are checked against each model's own list, like the modes. Every model pyvesync knows has such a list; the LV-PUR131S has none, so it is refused them, as pyvesync itself would refuse them.
- Each purifier device has three new states listing what its model has: supportedModes (for example `auto,manual,sleep,pet`), supportedFanLevels (`1,2,3`) and supportedAutoPreferences (`default,efficient,quiet`, or empty on a model with none). Other plugins can read them; Dashboards' Air page does, from 3.77.0. They are filled from the saved model as soon as the plugin starts, before VeSync first answers.
- When a purifier of a model nobody has reported on is linked to a device, the Event Log says so once and asks for a report. Only the Core 400S is proven; the others are built from the documents.
- A Core 400S is offered exactly the modes, speeds and settings it was before, and gains the three new states.
- Version 1.0.2 was never released; its changes are part of 1.1.0.

## 1.0.1 — 3 December 2026

A reply from VeSync that cannot be read is now treated like any other moment when VeSync is out of reach. On 24 October VeSync answered once with an empty device list, and the Event Log showed a red error with a full traceback. Now the plugin simply tries again, and warns only if VeSync stays unreadable, as it does when VeSync cannot be reached.

## 1.0.0 — 24 October 2026

First release.

- Each Levoit air purifier on the VeSync account can be an Indigo switch device, with PM2.5, air quality, fan speed, mode, filter life, child lock, display and whether it is connected as states.
- Actions for fan speed, mode, the automatic-mode setting, child lock, display, a switch-off timer and resetting the filter, each checked before it is sent. The device shows a command at once and holds it while VeSync's status catches up, which on a Core 400S takes one to four minutes.
- Switches the purifier back on after its power has been off (a Core 400S comes back switched off), seen from the plug it runs from or from VeSync.
- A plug that measures power can be named in the device's settings, for the power-cut check and for the Dashboards Air page's power and cost.
- Test Connection, List Account Devices, Refresh All and Show Plugin Info in the Plugins menu.
