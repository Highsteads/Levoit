#! /usr/bin/env python
# -*- coding: utf-8 -*-
# Filename:    vesync_client.py
# Description: The one place that talks to VeSync, through pyvesync 3.x. pyvesync
#              is asyncio and aiohttp; Indigo plugins are threads. So this owns
#              ONE event loop and runs every call to completion on it, from the
#              plugin's worker thread only. Nothing else may call it.
# Author:      CliveS & Claude Opus 5.5
# Date:        10-12-2026
# Version:     1.1.1
#
# Checked against pyvesync 3.4.2 as installed (24-10-2026), not from memory:
# VeSync(username, password, country_code=...); await login() -> bool, raising
# VeSyncLoginError; await update() fetches the device list then every device;
# devices.air_purifiers; the Core 400S is VeSyncAirBypass, whose control calls
# are all coroutines returning bool. clear_timer() only works once get_timer()
# has read the timer's id, and the aiohttp session is created inside the first
# call, so it belongs to this loop.

import asyncio

import levoit_logic as L
from levoit_logic import DEFAULT_COUNTRY

CALL_TIMEOUT_SECONDS = 30


class VeSyncProblem(Exception):
    """Anything that stopped a VeSync call. The message is fit for the log."""


class NotInstalled(VeSyncProblem):
    pass


class AuthError(VeSyncProblem):
    pass


class RateLimited(VeSyncProblem):
    pass


class Unavailable(VeSyncProblem):
    pass


class NotFound(VeSyncProblem):
    pass


class CommandRefused(VeSyncProblem):
    pass


def _class_names(exc):
    return {k.__name__ for k in type(exc).__mro__}


def _translate(exc):
    """Map a pyvesync, aiohttp or timeout error to one of ours, by class name,
    so this module never has to import pyvesync to recognise its errors."""
    names = _class_names(exc)
    if "VeSyncLoginError" in names:
        return AuthError(f"VeSync turned down the sign-in ({exc})")
    if "VeSyncRateLimitError" in names:
        return RateLimited("VeSync says the account is asking too often")
    if "VeSyncTokenError" in names:
        return Unavailable("the VeSync sign-in expired")
    if isinstance(exc, asyncio.TimeoutError) or "TimeoutError" in names:
        return Unavailable("VeSync did not answer in time")
    # VeSync sometimes answers with a reply pyvesync cannot read, such as a device
    # list with "result": null (24-Oct-2026). pyvesync's data classes come from
    # mashumaro, which raises its own errors; that is VeSync's fault, not ours (1.0.1).
    if any(k.__module__.split(".")[0] == "mashumaro" for k in type(exc).__mro__):
        return Unavailable("VeSync sent a reply that could not be read")
    if "VeSyncError" in names or "ClientError" in names or isinstance(exc, OSError):
        return Unavailable(f"cannot reach VeSync ({type(exc).__name__}: {exc})")
    return None


def _bad_reply(device):
    """Why pyvesync's last reply for this device was an error, or None. pyvesync
    does not raise for these: it records them and leaves the old readings. A
    reply saying the device is offline is not one - that shows in its state."""
    last = getattr(device, "last_response", None)
    if last is None or getattr(last, "device_online", None) is False:
        return None
    if getattr(last, "code", 0) in (0, None):
        return None
    return str(getattr(last, "message", "") or f"VeSync error {last.code}")


def model_entry(device_type):
    """pyvesync's PurifierMap for a VeSync device type ('Core400S',
    'LAP-V102S-WEU'), or None when pyvesync is missing or does not know it.
    Pure data: no network, safe from any thread."""
    text = str(device_type or "").strip()
    if not text:
        return None
    try:
        from pyvesync.device_map import get_purifier
    except Exception:
        return None
    try:
        return get_purifier(text)
    except Exception:
        return None


def model_name(device_type):
    """'Core 400S' for 'Core400S'; the device type itself if pyvesync does not know it."""
    entry = model_entry(device_type)
    return str(getattr(entry, "model_name", "") or "").strip() or str(device_type or "").strip()


def model_capabilities(device_type):
    """What a model can do (levoit_logic.capabilities), from its device type alone."""
    entry = model_entry(device_type)
    return L.capabilities(entry, model_name(device_type)) if entry is not None else None


def device_capabilities(device):
    """What a pyvesync purifier can do, from the lists pyvesync gave it."""
    return L.capabilities(device, model_name(getattr(device, "device_type", "")))


def _default_factory(username, password, country_code):
    try:
        from pyvesync import VeSync
    except ImportError as exc:
        raise NotInstalled(
            "the pyvesync library is not installed. Indigo installs it from requirements.txt when the "
            "plugin starts; restart the plugin, and if this stays, check the plugin's log for pip errors"
        ) from exc
    return VeSync(username, password, country_code=country_code)


class VeSyncClient:

    def __init__(self, username, password, country=DEFAULT_COUNTRY,
                 timeout=CALL_TIMEOUT_SECONDS, manager_factory=None):
        self.username = username
        self.password = password
        self.country = country
        self.timeout = timeout
        self.factory = manager_factory or _default_factory
        self.loop = None
        self.manager = None
        self.failed = {}        # cid -> why its status could not be read at the last refresh
        self.unread = None      # why the read-back after the last command failed, or None

    # ── running coroutines ──

    def _run(self, make_coro):
        if self.loop is None or self.loop.is_closed():
            self.loop = asyncio.new_event_loop()
        try:
            return self.loop.run_until_complete(asyncio.wait_for(make_coro(), self.timeout))
        except VeSyncProblem:
            raise
        except Exception as exc:
            ours = _translate(exc)
            if ours is None:
                raise
            if "VeSyncTokenError" in _class_names(exc) or isinstance(ours, AuthError):
                self.manager = None                # sign in afresh next time
            raise ours from exc

    async def _signed_in(self):
        if self.manager is None:
            manager = self.factory(self.username, self.password, self.country)
            if not await manager.login():
                raise AuthError("VeSync turned down the sign-in")
            self.manager = manager
        return self.manager

    async def _drop_manager(self):
        manager, self.manager = self.manager, None
        if manager is not None:
            try:
                await manager.__aexit__(None, None, None)
            except Exception:
                pass

    async def _check_signed_in(self, manager):
        """pyvesync clears manager.enabled when signing in again fails, and its
        update() then does nothing without raising: stale readings would pass
        as current ones."""
        if not getattr(manager, "enabled", True):
            await self._drop_manager()
            raise Unavailable("the VeSync sign-in has lapsed; signing in afresh next time")

    async def _update_all(self, manager):
        """What manager.update() does, but each purifier's failure is kept:
        pyvesync's own update_all_devices swallows them."""
        if await manager.get_devices() is False:
            await self._drop_manager()
            raise Unavailable("VeSync did not give the device list")
        devices = list(manager.devices.air_purifiers)
        results = await asyncio.gather(*(d.update() for d in devices), return_exceptions=True)
        failed = {}
        for device, result in zip(devices, results):
            if isinstance(result, BaseException):
                ours = _translate(result) if isinstance(result, Exception) else None
                if isinstance(ours, (AuthError, RateLimited)) or "VeSyncTokenError" in _class_names(result):
                    raise result                    # the account's trouble, not this purifier's
                failed[device.cid] = str(ours) if ours else type(result).__name__
            else:
                why = _bad_reply(device)
                if why:
                    failed[device.cid] = why
        await self._check_signed_in(manager)
        return devices, failed

    # ── what the plugin calls ──

    def refresh(self):
        """Sign in if needed, fetch every device, return the air purifiers."""
        async def go():
            manager = await self._signed_in()
            await self._check_signed_in(manager)
            devices, self.failed = await self._update_all(manager)
            return devices
        return self._run(go)

    def purifiers(self):
        """The purifiers from the last refresh, without asking VeSync."""
        if self.manager is None:
            return []
        try:
            return list(self.manager.devices.air_purifiers)
        except Exception:
            return []

    def send(self, cid, command, value):
        """Carry out one command on the purifier with this cid, then read it
        back. Returns the pyvesync device; raises VeSyncProblem if the command
        was not accepted. If it was accepted but the read-back failed,
        self.unread says why and the device's state is not to be trusted."""
        self.unread = None
        async def go():
            manager = await self._signed_in()
            device = next((d for d in manager.devices.air_purifiers if d.cid == cid), None)
            if device is None:
                await manager.update()
                await self._check_signed_in(manager)
                device = next((d for d in manager.devices.air_purifiers if d.cid == cid), None)
            if device is None:
                raise NotFound("VeSync does not list that purifier on this account any more")
            ok = await self._apply(device, command, value)
            if not ok:
                raise CommandRefused("VeSync did not accept the command")
            return device

        async def read_back(device):
            await device.update()
            if self.manager is not None:
                await self._check_signed_in(self.manager)

        device = self._run(go)
        # A call of its own: from here on the command HAS been accepted, so
        # nothing that goes wrong may be reported as the command failing.
        try:
            self._run(lambda: read_back(device))
            self.unread = _bad_reply(device)
        except Exception as exc:
            self.unread = str(exc) or type(exc).__name__
        return device

    async def _apply(self, device, command, value):
        state = device.state
        if command in ("fanSpeed", "mode", "autoPreference"):
            # The device's own lists, from pyvesync's map of its model: the
            # last word before anything is sent, whatever the plugin checked.
            caps = device_capabilities(device)
            try:
                value = L.check_command(command, value, caps=caps)
            except ValueError as exc:
                raise CommandRefused(str(exc)) from None
        if command == "power":
            return await device.toggle_switch(bool(value))
        if command == "fanSpeed":
            return await device.set_fan_speed(int(value))
        if command == "mode":
            # pyvesync's set_pet_mode and set_turbo_mode are set_mode("pet")
            # and set_mode("turbo"); set_mode("manual") sets the fan speed.
            return await device.set_mode(value)
        if command == "autoPreference":
            room = getattr(state, "auto_room_size", None) or 800
            return await device.set_auto_preference(value, room_size=int(room))
        if command == "childLock":
            return await device.toggle_child_lock(bool(value))
        if command == "display":
            return await device.toggle_display(bool(value))
        if command == "timer":
            if value:
                return await device.set_timer(int(value) * 60)
            await device.get_timer()               # clear_timer needs the timer's id
            if getattr(state, "timer", None) is None:
                return True                        # nothing set, so nothing to clear
            return await device.clear_timer()
        if command == "resetFilter":
            return await device.reset_filter()
        raise CommandRefused(f"unknown command {command!r}")

    def close(self):
        """Close the aiohttp session and the loop. Safe to call twice."""
        manager, self.manager = self.manager, None
        if self.loop is None or self.loop.is_closed():
            return
        try:
            if manager is not None:
                self.loop.run_until_complete(
                    asyncio.wait_for(manager.__aexit__(None, None, None), 10))
        except Exception:
            pass
        finally:
            self.loop.close()
