---
title: Actions and triggers
nav_order: 4
---

# Actions and triggers

## Switching on and off

Use Indigo's own **Device Actions → Light/Appliance Controls → Turn On / Turn Off / Toggle**, as for any switch.

## The plugin's actions

Choose **Levoit Purifier** in an action's type menu, then one of these:

| Action | What it does |
|---|---|
| **Set Fan Speed** | Sets one of the purifier's own speeds: 1 to 4 on a Core 400S, 1 to 3 on a Core 200S or Everest Air. This also switches the purifier on and puts it in manual mode. |
| **Set Mode** | One of the purifier's own modes: automatic, manual and sleep on most, plus pet on a Vital 100S or 200S and turbo on an Everest Air. A Core 200S has manual and sleep only. |
| **Set Automatic Mode Setting** | Default, efficient or quiet, on the models that have them (the LV-PUR131S and LV-RH131S have none). The room size held in the Levoit app is kept. |
| **Set Child Lock** | On, off or toggle. |
| **Set Display** | On, off or toggle. |
| **Set Switch-Off Timer** | The purifier switches itself off after this many minutes. 0 clears a timer already set. |
| **Reset Filter Life** | Sets the filter life back to 100%. Only after fitting a new filter. |
| **Refresh All Purifiers Now** | Reads every purifier straight away instead of waiting for the next check. |

The speed, mode and setting menus list what the chosen purifier has, taken from pyvesync's description of its model; the table of models is in the [README](https://github.com/Highsteads/Levoit#which-purifiers-it-works-with). Choose the device first, then the value; if you change the device afterwards and the menu still shows the old purifier's list, close the action and open it again. Saving checks the value against the chosen purifier either way. The plugin knows a purifier's model from VeSync, and also from the model saved on the device once it has been linked, so a linked purifier's menus are its own straight away, even just after the plugin starts. Only when no device is chosen yet, or the model is one pyvesync does not know, do the menus list every mode, speeds 1 to 4 and all three automatic settings.

A new action opens on automatic mode, fan speed 2 or the default setting, unless the chosen purifier does not have it: a Set Mode action for a Core 200S, which has no automatic mode, opens on manual, and a Set Automatic Mode Setting action for an LV-PUR131S says it has no settings.

Every action is checked before it is sent. A value the purifier does not have, such as pet mode on a Core 400S or speed 4 on an Everest Air, is refused with a line in the Event Log naming what it does have, and nothing is sent. Saving such an action is refused in the dialog too.

Once VeSync accepts a command the device shows it straight away. VeSync's own status can take a few minutes to catch up, and the device keeps showing what you asked for in the meantime; see [How it works](how-it-works.md). If VeSync refuses, the Event Log says what could not be done and why, and the states stay as they were.

## Triggers

Every state on the [devices page](devices.md) can start a trigger. Some that work well:

- **pm25 becomes greater than** 25: turn the purifier up, or on.
- **filterLife becomes less than** 10: send yourself a reminder.
- **deviceOnline becomes false**: tell you the purifier has dropped off.

## From Dashboards

The Dashboards plugin's Air page uses these same actions, so a fan speed set there is checked and logged in the same way.
