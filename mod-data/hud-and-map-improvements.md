# HUD and Map Improvements

## Introduction

HUD and Map Improvements publishes widget functionality states through [Gothic Inter-Mod Protocol (GIMP)](https://github.com/gcatellani/GIMP).

Data is held in native Unreal objects in memory. No companion mod or data files are required.

### Source

- [NexusMods](https://www.nexusmods.com/gothic1remake/mods/671)
- [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3836654133)

### Changelog

- `8.0.0-508` · Added `npcSpeech.enabled` and `playerSpeech.enabled`.
- `8.0.0-448` · Data version 2 replaced `dialog.enabled` with
  `conversationChoices.enabled` and added `conversationSubtitles.enabled`.
- `7.3.0-373` · Initial GIMP implementation / data version.

## Moddataversion 2 [HMI Version 8.0.0-448 - 8.3.0-1026]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `moddataversion` | Int | `2` |
| `generation` | String | GUID identifying the current endpoint instance |
| `values` | Object | Reference to the data Blackboard |

### Offered values

Each root key below is an Object referencing a widget Blackboard. Each widget Blackboard has one native **Bool** key, `enabled`, which can be `true` or `false`.

| Path under `values` | Since build | Meaning | Breaking Change |
|---|---|---|---|
| `minimap.enabled` | `8.0.0-448` | Minimap functionality enabled | |
| `compass.enabled` | `8.0.0-448` | Compass functionality enabled | |
| `clock.enabled` | `8.0.0-448` | Clock functionality enabled | |
| `markers.enabled` | `8.0.0-448` | Custom markers enabled | |
| `playerHealthBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | |
| `playerManaBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | |
| `oxygenBar.enabled` | `8.0.0-448` | Oxygen Bar functionality enabled | |
| `enemyHealthBar.enabled` | `8.0.0-448` | Enemy Health Bar functionality enabled | |
| `itemBar.enabled` | `8.0.0-448` | Item Bar functionality enabled | |
| `auxiliaryItemBar.enabled` | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | |
| `ammoIndicator.enabled` | `8.0.0-448` | Ammo Indicator functionality enabled | |
| `npcSearch.enabled` | `8.0.0-448` | NPC Search functionality enabled | |
| `conversationChoices.enabled` | `8.0.0-448` | Conversation Choices customization enabled | |
| `conversationSubtitles.enabled` | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | |
| `npcSpeech.enabled` | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | |
| `playerSpeech.enabled` | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | |
| `notifications.enabled` | `8.0.0-448` | Mod notifications enabled | |

These values describe configured functionality, not current screen visibility. For example, the Oxygen Bar can be enabled while hidden because the player is on land.

Health and Mana currently share one functionality toggle.
