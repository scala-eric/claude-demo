#!/usr/bin/env python3
"""Set iTerm2 keybindings on the Default profile.

Cmd+Alt+S       -> split horizontally
Cmd+Alt+Shift+S -> split vertically
Cmd+Alt+T       -> new tab
Cmd+Alt+H       -> select pane left
Cmd+Alt+J       -> select pane below
Cmd+Alt+K       -> select pane above
Cmd+Alt+L       -> select pane right
"""

import iterm2
import json

PROFILE_NAME = "Default"


async def main(connection):
    all_profiles = await iterm2.PartialProfile.async_query(connection)
    target = None
    for p in all_profiles:
        if p.name == PROFILE_NAME:
            target = p
            break

    if target is None:
        print(f"Profile '{PROFILE_NAME}' not found.")
        print("Available profiles:")
        for p in all_profiles:
            print(f"  - {p.name}")
        return

    full_profile = await target.async_get_full_profile()
    profile_guid = full_profile.guid
    print(f"Profile GUID: {profile_guid}")

    mappings = full_profile.key_mappings or {}
    print("Current key_mappings:")
    print(json.dumps(mappings, indent=2))

    # Cmd+Alt+S -> split horizontally
    kb_horiz = iterm2.KeyBinding(
        character=ord("s"),
        modifiers=[iterm2.Modifier.COMMAND, iterm2.Modifier.OPTION],
        keycode=iterm2.Keycode.ANSI_S,
        action=iterm2.BindingAction.SPLIT_HORIZONTALLY_WITH_PROFILE,
        param=profile_guid,
        version=None,
        label=None,
    )

    # Cmd+Alt+Shift+S -> split vertically
    kb_vert = iterm2.KeyBinding(
        character=ord("S"),
        modifiers=[
            iterm2.Modifier.COMMAND,
            iterm2.Modifier.OPTION,
            iterm2.Modifier.SHIFT,
        ],
        keycode=iterm2.Keycode.ANSI_S,
        action=iterm2.BindingAction.SPLIT_VERTICALLY_WITH_PROFILE,
        param=profile_guid,
        version=None,
        label=None,
    )

    # Cmd+Alt+T -> new tab
    kb_tab = iterm2.KeyBinding(
        character=ord("t"),
        modifiers=[iterm2.Modifier.COMMAND, iterm2.Modifier.OPTION],
        keycode=iterm2.Keycode.ANSI_T,
        action=iterm2.BindingAction.NEW_TAB_WITH_PROFILE,
        param=profile_guid,
        version=None,
        label=None,
    )

    # Cmd+Alt+H/J/K/L -> select pane left/below/above/right
    pane_bindings = [
        ("h", iterm2.Keycode.ANSI_H, iterm2.BindingAction.SELECT_PANE_LEFT),
        ("j", iterm2.Keycode.ANSI_J, iterm2.BindingAction.SELECT_PANE_BELOW),
        ("k", iterm2.Keycode.ANSI_K, iterm2.BindingAction.SELECT_PANE_ABOVE),
        ("l", iterm2.Keycode.ANSI_L, iterm2.BindingAction.SELECT_PANE_RIGHT),
    ]
    kb_panes = []
    for char, keycode, action in pane_bindings:
        kb_panes.append(iterm2.KeyBinding(
            character=ord(char),
            modifiers=[iterm2.Modifier.COMMAND, iterm2.Modifier.OPTION],
            keycode=keycode,
            action=action,
            param="",
            version=None,
            label=None,
        ))

    mappings[kb_horiz.key] = kb_horiz.encode
    mappings[kb_vert.key] = kb_vert.encode
    mappings[kb_tab.key] = kb_tab.encode
    for kb in kb_panes:
        mappings[kb.key] = kb.encode

    print("\nSetting key_mappings:")
    print(json.dumps(mappings, indent=2))

    await full_profile.async_set_key_mappings(mappings)
    print(f"\nDone. Keybindings set on profile '{PROFILE_NAME}'.")

    # Read back to verify
    full_profile = await target.async_get_full_profile()
    print("\nVerification - key_mappings after set:")
    print(json.dumps(full_profile.key_mappings or {}, indent=2))


iterm2.run_until_complete(main)
