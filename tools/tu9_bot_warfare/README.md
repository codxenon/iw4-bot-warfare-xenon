# Bot Warfare on MW2 TU9: in-game test

The plugin and loose GSC mod are built for the verified IW4 TU9 executable.
Restart Xenia completely so the new plugin is loaded, then start a local match.
Rust or Afghan are useful first tests; the supplied CSV waypoints cover stock
maps and several custom maps. The default fill is six total players, including
you. The first player has Bot Warfare host/menu access.

The Bot Warfare menu opens/closes with D-pad Down. LT/RT navigate, A selects.
Allow the normal ten-second host wait for bots to join. Check walking, aiming,
shooting, weapon switching, respawning, then end/start another match.

Install `xenia/plugins/41560817/codxe.xex` in the Xenia plugin folder, and copy
`game/_codxe/mods/bot_warfare_tu9` into the game's `_codxe/mods` folder. Select
`bot_warfare_tu9` as `active_mod` in `_codxe/codxe.json` (preserve other settings).
The working TU6 `bot_warfare` folder and previous global compiler/HUD demo are
preserved. This package starts through `scripts/init.gsc`, after native gametype
initialization, without replacing the stock `_callbacksetup` script.

Native extensions: named test-client spawning, button actions, stop/reset,
movement, aiming, melee parameters, remote-control angles, console output,
file read/write/existence, and line-by-line waypoint file access. Native retail
IDs remain unchanged. The TU6 bot hold-to-use fix, selected/alternate weapons,
and zero ping behavior are carried over to TU9.

The TU9-only source overlay adds unrecovered stock utility exports from the
stock raw scripts, and normalizes `getplayerviewheight` to `getviewheight` and
method `radiusdamage` to `entityradiusdamage`. `playsoundinspace` uses TU9's
native `playsoundatpos(origin, sound)`. TU6 source files are unchanged.
The optional waypoint editor's developer renderer is not enabled by this test;
the normal bot AI, menu and CSV waypoint loading are included.

Validation: Xbox Release build; all 11 source modules linked with real recovered
TU9 stock/native addresses (mock string IDs on PC); 481 functions and 42,468
instructions decoded with checked branch/switch targets; actual bot-control
C++ tested through a fake engine boundary. Linked bytecode is 87,459/229,384
bytes. Xbox layouts and hook instructions are checked against the TU9 IDB.
These checks do not replace gameplay testing. This build has not been run in
a match yet. Physical Xbox 360 behavior is also untested.

Logs: `[codxe][TU9][Bots]` reports hook installation; `[codxe][TU9][GSC]`
reports 14 extension registrations, source paths, compilation and READY;
`[codxe][TU9][GSC:script]` reports Bot Warfare startup.
