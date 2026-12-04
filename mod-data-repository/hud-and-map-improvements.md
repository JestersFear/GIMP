# HUD and Map Improvements

## Introduction

HUD and Map Improvements publishes widget functionality states and player bar geometry through [Gothic Inter-Mod Protocol (GIMP)](https://github.com/g1r-modcommunity/GIMP).

Data is held in native Unreal objects in memory. No companion mod or data files are required.

### Source

- [NexusMods](https://www.nexusmods.com/gothic1remake/mods/671)
- [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3836654133)

### Changelog

- [`10.0.0-1130`](#hmi-10-0-0-1130) · Data version `3.1.0` adds damage, critical damage, and healing text settings for Player Health and Enemy Health.
- [`9.0.1-1070`](#hmi-9-0-1-1070) · Data version `3.0.1` adds `experienceBar.orientation` using the same integer values as Health and Mana.
- [`9.0.0-1069`](#hmi-9-0-0-1069) · Data version `3.0.0` separates Health and Mana functionality states and adds Experience Bar enablement and geometry.
- [`8.4.0-1030`](#hmi-8-4-0-1030) · Data version `2.1.0` adds health and mana bar geometry and publishes the minor and patch version fields.
- [`8.0.0-508`](#hmi-8-0-0-508) · Added `npcSpeech.enabled` and `playerSpeech.enabled`.
- [`8.0.0-448`](#hmi-8-0-0-448) · Data version 2 replaced `dialog.enabled` with
  `conversationChoices.enabled` and added `conversationSubtitles.enabled`.
- [`7.3.0-373`](#hmi-7-3-0-373) · Initial GIMP implementation / data version.

<a name="hmi-10-0-0-1130"></a>

## Moddataversion 3.1.0 [HMI Version 10.0.0-1130 to LATEST]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `3` |
| `moddataversionminor` | Int | `1` |
| `moddataversionpatch` | Int | `0` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |



### Offered values

Each root key is an Object referencing a widget Blackboard. The `enabled`
fields describe configured functionality. Health, mana, and experience each
have an independent functionality toggle. These values describe settings independently of current on-screen visibility.

The combat text booleans describe configuration independently of the parent bar’s
functionality toggle. The critical damage field follows **Custom Critical Damage
Visuals** when regular damage text is enabled and **Show Critical Damage Text**
otherwise. With custom critical visuals off, critical hits can still appear as
regular damage text.

The geometry fields use DPI-adjusted viewport UI units with the origin at the
viewport’s top-left. They describe the HMI bar layout even when a bar is hidden
and exclude labels, regeneration icons, and other decorations outside the bar.

| Path under `values` | Native type | Since build | Meaning | Changelog |
|---|---|---|---|---|
| `ammoIndicator.enabled` | Bool | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | Bool | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | Bool | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | Bool | `8.0.0-448` | Conversation Choices customization enabled | - |
| `conversationSubtitles.enabled` | Bool | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | - |
| `enemyHealthBar.criticalDamageTextEnabled` | Bool | `10.0.0-1130` | Dedicated critical damage text enabled | NEW |
| `enemyHealthBar.damageTextEnabled` | Bool | `10.0.0-1130` | Regular damage text enabled | NEW |
| `enemyHealthBar.enabled` | Bool | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `enemyHealthBar.healingTextEnabled` | Bool | `10.0.0-1130` | Healing text enabled | NEW |
| `experienceBar.enabled` | Bool | `9.0.0-1069` | Experience Bar functionality enabled | - |
| `experienceBar.height` | Float | `9.0.0-1069` | Height along the viewport Y axis after rotation | - |
| `experienceBar.orientation` | Int | `9.0.1-1070` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `experienceBar.width` | Float | `9.0.0-1069` | Width along the viewport X axis after rotation | - |
| `experienceBar.x` | Float | `9.0.0-1069` | X coordinate of the bar’s top-left corner | - |
| `experienceBar.y` | Float | `9.0.0-1069` | Y coordinate of the bar’s top-left corner | - |
| `itemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | Bool | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | Bool | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | Bool | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | Bool | `8.0.0-448` | NPC Search functionality enabled | - |
| `npcSpeech.enabled` | Bool | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | - |
| `oxygenBar.enabled` | Bool | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.criticalDamageTextEnabled` | Bool | `10.0.0-1130` | Dedicated critical damage text enabled | NEW |
| `playerHealthBar.damageTextEnabled` | Bool | `10.0.0-1130` | Regular damage text enabled | NEW |
| `playerHealthBar.enabled` | Bool | `8.0.0-448` | Player Health Bar functionality enabled independently of Mana | - |
| `playerHealthBar.healingTextEnabled` | Bool | `10.0.0-1130` | Healing text enabled | NEW |
| `playerHealthBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerHealthBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerHealthBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerHealthBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerHealthBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerManaBar.enabled` | Bool | `8.0.0-448` | Player Mana Bar functionality enabled independently of Health | - |
| `playerManaBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerManaBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerManaBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerManaBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerManaBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerSpeech.enabled` | Bool | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | - |

<a name="hmi-9-0-1-1070"></a>

## Moddataversion 3.0.1 [HMI Version 9.0.1-1070 - 9.0.2-1080]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `3` |
| `moddataversionminor` | Int | `0` |
| `moddataversionpatch` | Int | `1` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |



### Offered values

Each root key is an Object referencing a widget Blackboard. The `enabled`
fields describe configured functionality. Health, mana, and experience each
have an independent functionality toggle. These values do not describe current
on-screen visibility.

The geometry fields use DPI-adjusted viewport UI units with the origin at the
viewport’s top-left. They describe the HMI bar layout even when a bar is hidden
and exclude labels, regeneration icons, and other decorations outside the bar.

| Path under `values` | Native type | Since build | Meaning | Changelog |
|---|---|---|---|---|
| `ammoIndicator.enabled` | Bool | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | Bool | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | Bool | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | Bool | `8.0.0-448` | Conversation Choices customization enabled | - |
| `conversationSubtitles.enabled` | Bool | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | - |
| `enemyHealthBar.enabled` | Bool | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `experienceBar.enabled` | Bool | `9.0.0-1069` | Experience Bar functionality enabled | - |
| `experienceBar.height` | Float | `9.0.0-1069` | Height along the viewport Y axis after rotation | - |
| `experienceBar.orientation` | Int | `9.0.1-1070` | `0` horizontal, `1` vertical, `2` vertical inverted | NEW |
| `experienceBar.width` | Float | `9.0.0-1069` | Width along the viewport X axis after rotation | - |
| `experienceBar.x` | Float | `9.0.0-1069` | X coordinate of the bar’s top-left corner | - |
| `experienceBar.y` | Float | `9.0.0-1069` | Y coordinate of the bar’s top-left corner | - |
| `itemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | Bool | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | Bool | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | Bool | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | Bool | `8.0.0-448` | NPC Search functionality enabled | - |
| `npcSpeech.enabled` | Bool | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | - |
| `oxygenBar.enabled` | Bool | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.enabled` | Bool | `8.0.0-448` | Player Health Bar functionality enabled independently of Mana | - |
| `playerHealthBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerHealthBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerHealthBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerHealthBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerHealthBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerManaBar.enabled` | Bool | `8.0.0-448` | Player Mana Bar functionality enabled independently of Health | - |
| `playerManaBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerManaBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerManaBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerManaBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerManaBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerSpeech.enabled` | Bool | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | - |

<a name="hmi-9-0-0-1069"></a>

## Moddataversion 3.0.0 [HMI Version 9.0.0-1069 - 9.0.0-1069]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `3` |
| `moddataversionminor` | Int | `0` |
| `moddataversionpatch` | Int | `0` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |



### Offered values

Each root key is an Object referencing a widget Blackboard. The `enabled`
fields describe configured functionality. Health, mana, and experience each
have an independent functionality toggle. These values do not describe current
on-screen visibility.

The geometry fields use DPI-adjusted viewport UI units with the origin at the
viewport’s top-left. They describe the HMI bar layout even when a bar is hidden
and exclude labels, regeneration icons, and other decorations outside the bar.

| Path under `values` | Native type | Since build | Meaning | Changelog |
|---|---|---|---|---|
| `ammoIndicator.enabled` | Bool | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | Bool | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | Bool | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | Bool | `8.0.0-448` | Conversation Choices customization enabled | - |
| `conversationSubtitles.enabled` | Bool | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | - |
| `enemyHealthBar.enabled` | Bool | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `experienceBar.enabled` | Bool | `9.0.0-1069` | Experience Bar functionality enabled | NEW |
| `experienceBar.height` | Float | `9.0.0-1069` | Height along the viewport Y axis after rotation | NEW |
| `experienceBar.width` | Float | `9.0.0-1069` | Width along the viewport X axis after rotation | NEW |
| `experienceBar.x` | Float | `9.0.0-1069` | X coordinate of the bar’s top-left corner | NEW |
| `experienceBar.y` | Float | `9.0.0-1069` | Y coordinate of the bar’s top-left corner | NEW |
| `itemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | Bool | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | Bool | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | Bool | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | Bool | `8.0.0-448` | NPC Search functionality enabled | - |
| `npcSpeech.enabled` | Bool | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | - |
| `oxygenBar.enabled` | Bool | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.enabled` | Bool | `8.0.0-448` | Player Health Bar functionality enabled independently of Mana | CHANGE<br>Breaking semantic change: now follows the dedicated Health toggle instead of the shared Player H/M Bars toggle. |
| `playerHealthBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerHealthBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerHealthBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerHealthBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerHealthBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerManaBar.enabled` | Bool | `8.0.0-448` | Player Mana Bar functionality enabled independently of Health | CHANGE<br>Breaking semantic change: now follows the dedicated Mana toggle instead of the shared Player H/M Bars toggle. |
| `playerManaBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | - |
| `playerManaBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | - |
| `playerManaBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | - |
| `playerManaBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | - |
| `playerManaBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | - |
| `playerSpeech.enabled` | Bool | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | - |

<a name="hmi-8-4-0-1030"></a>

## Moddataversion 2.1.0 [HMI Version 8.4.0-1030 - 8.4.0-1030]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `2` |
| `moddataversionminor` | Int | `1` |
| `moddataversionpatch` | Int | `0` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |



### Offered values

Each root key is an Object referencing a widget Blackboard. The `enabled`
fields describe configured functionality. Health and mana share one
functionality toggle.

The geometry fields use DPI-adjusted viewport UI units with the origin at the
viewport’s top-left. They describe the HMI bar layout even when a bar is hidden
and exclude labels, regeneration icons, and other decorations outside the bar.

| Path under `values` | Native type | Since build | Meaning | Changelog |
|---|---|---|---|---|
| `ammoIndicator.enabled` | Bool | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | Bool | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | Bool | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | Bool | `8.0.0-448` | Conversation Choices customization enabled | - |
| `conversationSubtitles.enabled` | Bool | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | - |
| `enemyHealthBar.enabled` | Bool | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `itemBar.enabled` | Bool | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | Bool | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | Bool | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | Bool | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | Bool | `8.0.0-448` | NPC Search functionality enabled | - |
| `npcSpeech.enabled` | Bool | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | - |
| `oxygenBar.enabled` | Bool | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.enabled` | Bool | `8.0.0-448` | Player H/M Bars functionality enabled | - |
| `playerHealthBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | NEW |
| `playerHealthBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | NEW |
| `playerHealthBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | NEW |
| `playerHealthBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | NEW |
| `playerHealthBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | NEW |
| `playerManaBar.enabled` | Bool | `8.0.0-448` | Player H/M Bars functionality enabled | - |
| `playerManaBar.height` | Float | `8.4.0-1030` | Height along the viewport Y axis after rotation | NEW |
| `playerManaBar.orientation` | Int | `8.4.0-1030` | `0` horizontal, `1` vertical, `2` vertical inverted | NEW |
| `playerManaBar.width` | Float | `8.4.0-1030` | Width along the viewport X axis after rotation | NEW |
| `playerManaBar.x` | Float | `8.4.0-1030` | X coordinate of the bar’s top-left corner | NEW |
| `playerManaBar.y` | Float | `8.4.0-1030` | Y coordinate of the bar’s top-left corner | NEW |
| `playerSpeech.enabled` | Bool | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | - |

<a name="hmi-8-0-0-508"></a>

## Moddataversion 2 [HMI Version 8.0.0-508 - 8.3.0-1026]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `2` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |

### Offered values

Each root key below is an Object referencing a widget Blackboard. Each widget Blackboard has one native **Bool** key, `enabled`, which can be `true` or `false`.

| Path under `values` | Since build | Meaning | Changelog |
|---|---|---|---|
| `ammoIndicator.enabled` | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | `8.0.0-448` | Conversation Choices customization enabled | - |
| `conversationSubtitles.enabled` | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | - |
| `enemyHealthBar.enabled` | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `itemBar.enabled` | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | `8.0.0-448` | NPC Search functionality enabled | - |
| `npcSpeech.enabled` | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled | NEW |
| `oxygenBar.enabled` | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | - |
| `playerManaBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | - |
| `playerSpeech.enabled` | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled | NEW |

These values describe configured functionality, not current screen visibility. For example, the Oxygen Bar can be enabled while hidden because the player is on land.

Health and Mana currently share one functionality toggle.

<a name="hmi-8-0-0-448"></a>

## Moddataversion 2 [HMI Version 8.0.0-448 - 8.0.0-507]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `2` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |

### Offered values

Each root key below is an Object referencing a widget Blackboard. Each widget Blackboard has one native **Bool** key, `enabled`, which can be `true` or `false`.

| Path under `values` | Since build | Meaning | Changelog |
|---|---|---|---|
| `ammoIndicator.enabled` | `8.0.0-448` | Ammo Indicator functionality enabled | - |
| `auxiliaryItemBar.enabled` | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled | - |
| `clock.enabled` | `8.0.0-448` | Clock functionality enabled | - |
| `compass.enabled` | `8.0.0-448` | Compass functionality enabled | - |
| `conversationChoices.enabled` | `8.0.0-448` | Conversation Choices customization enabled | NEW |
| `conversationSubtitles.enabled` | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled | NEW |
| ~~`dialog.enabled`~~ | `7.3.0-373` | Dialogue customization enabled | DELETED<br>Replaced by `conversationChoices.enabled` in `8.0.0-448`. |
| `enemyHealthBar.enabled` | `8.0.0-448` | Enemy Health Bar functionality enabled | - |
| `itemBar.enabled` | `8.0.0-448` | Item Bar functionality enabled | - |
| `markers.enabled` | `8.0.0-448` | Custom markers enabled | - |
| `minimap.enabled` | `8.0.0-448` | Minimap functionality enabled | - |
| `notifications.enabled` | `8.0.0-448` | Mod notifications enabled | - |
| `npcSearch.enabled` | `8.0.0-448` | NPC Search functionality enabled | - |
| `oxygenBar.enabled` | `8.0.0-448` | Oxygen Bar functionality enabled | - |
| `playerHealthBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | - |
| `playerManaBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled | - |

These values describe configured functionality, not current screen visibility. For example, the Oxygen Bar can be enabled while hidden because the player is on land.

Health and Mana currently share one functionality toggle.

<a name="hmi-7-3-0-373"></a>

## Moddataversion 1 [HMI Version 7.3.0-373 - 7.4.0-435]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `generation` | String | GUID identifying the current endpoint instance |
| `moddataversion` | Int | `1` |
| `modid` | String | `gregory1985.hudandmapimprovements` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `values` | Object | Reference to the data Blackboard |

### Offered values

Each root key is an Object referencing a widget Blackboard. Each widget
publishes one native Bool, `enabled`, which describes configured functionality.

| Path under `values` | Since build | Meaning | Changelog |
|---|---|---|---|
| `ammoIndicator.enabled` | `7.3.0-373` | Ammo Indicator functionality enabled | NEW |
| `auxiliaryItemBar.enabled` | `7.3.0-373` | Item Bar functionality **and** Auxiliary Bar enabled | NEW |
| `clock.enabled` | `7.3.0-373` | Clock functionality enabled | NEW |
| `compass.enabled` | `7.3.0-373` | Compass functionality enabled | NEW |
| `dialog.enabled` | `7.3.0-373` | Dialogue customization enabled | NEW |
| `enemyHealthBar.enabled` | `7.3.0-373` | Enemy Health Bar functionality enabled | NEW |
| `itemBar.enabled` | `7.3.0-373` | Item Bar functionality enabled | NEW |
| `markers.enabled` | `7.3.0-373` | Custom markers enabled | NEW |
| `minimap.enabled` | `7.3.0-373` | Minimap functionality enabled | NEW |
| `notifications.enabled` | `7.3.0-373` | Mod notifications enabled | NEW |
| `npcSearch.enabled` | `7.3.0-373` | NPC Search functionality enabled | NEW |
| `oxygenBar.enabled` | `7.3.0-373` | Oxygen Bar functionality enabled | NEW |
| `playerHealthBar.enabled` | `7.3.0-373` | Player H/M Bars functionality enabled | NEW |
| `playerManaBar.enabled` | `7.3.0-373` | Player H/M Bars functionality enabled | NEW |
