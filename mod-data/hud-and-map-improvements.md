# HUD and Map Improvements

HUD and Map Improvements publishes widget functionality states through [Gothic Inter-Mod Protocol (GIMP)](https://github.com/gcatellani/GIMP).

Data is held in native Unreal objects in memory. No companion mod or data files are required.

## GIMP data version 2 · 8.0.0-448 through 8.3.0-1026

The latest published HMI build is `8.3.0-1024`. Coverage through
`8.3.0-1026` includes the current development build.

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

`moddataversion` describes this data contract independently of the mod’s release version.

### Offered values

Each root key below is an Object referencing a widget Blackboard. Each widget Blackboard has one native **Bool** key, `enabled`, which can be `true` or `false`.

| Path under `values` | Since build | Meaning |
|---|---|---|
| `minimap.enabled` | `8.0.0-448` | Minimap functionality enabled |
| `compass.enabled` | `8.0.0-448` | Compass functionality enabled |
| `clock.enabled` | `8.0.0-448` | Clock functionality enabled |
| `markers.enabled` | `8.0.0-448` | Custom markers enabled |
| `playerHealthBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled |
| `playerManaBar.enabled` | `8.0.0-448` | Player H/M Bars functionality enabled |
| `oxygenBar.enabled` | `8.0.0-448` | Oxygen Bar functionality enabled |
| `enemyHealthBar.enabled` | `8.0.0-448` | Enemy Health Bar functionality enabled |
| `itemBar.enabled` | `8.0.0-448` | Item Bar functionality enabled |
| `auxiliaryItemBar.enabled` | `8.0.0-448` | Item Bar functionality **and** Auxiliary Bar enabled |
| `ammoIndicator.enabled` | `8.0.0-448` | Ammo Indicator functionality enabled |
| `npcSearch.enabled` | `8.0.0-448` | NPC Search functionality enabled |
| `conversationChoices.enabled` | `8.0.0-448` | Conversation Choices customization enabled |
| `conversationSubtitles.enabled` | `8.0.0-448` | Conversation Subtitles customization enabled and Gothic subtitles enabled |
| `npcSpeech.enabled` | `8.0.0-508` | NPC Speech customization enabled and Gothic speech balloons enabled |
| `playerSpeech.enabled` | `8.0.0-508` | Player Speech customization enabled and Gothic player speech bubbles enabled |
| `notifications.enabled` | `8.0.0-448` | Mod notifications enabled |

These values describe configured functionality, not current screen visibility. For example, the Oxygen Bar can be enabled while hidden because the player is on land.

Health and Mana currently share one functionality toggle.

### Reading values

Discover actors tagged `GIMP` after the gameplay world is ready. Validate the provider identity, protocol version, data version and native field types before reading.

The structure uses nested `UBlackboardComponent` objects:

```text
Endpoint Blackboard
└── values → Blackboard
    └── compass → Blackboard
        └── enabled → Bool
```

The paths in the table describe this hierarchy; they are not flat Blackboard key names.

### Change notifications

Each widget Blackboard’s owner has a `USceneComponent` named `enabled`. Subscribe to its `OnComponentActivated` delegate.

Read the current value after subscribing. Subsequent notifications contain a separate Blackboard snapshot:

| Field | Type | Meaning |
|---|---|---|
| `key` | String | Changed path, such as `compass.enabled` |
| `value` | Bool | New enabled state |
| `modid` | String | Provider identity |
| `moddataversion` | Int | Data contract version |
| `generation` | String | Endpoint instance identifier |
| `sequence` | Int | Increasing notification counter within that generation |

Notifications are sent when a value changes. All changed values are updated before callbacks run.

The snapshot is borrowed and exists only during the synchronous callback. **Copy any fields you need before returning; do not retain the snapshot object.**

### Endpoint lifetime

Endpoints can be replaced during saving, loading or world changes. A replacement receives a new `generation`.

Consumers must check object validity, discard stale references, rediscover the endpoint and subscribe again. Missing or unsupported providers must be handled without preventing the consuming mod from working.

### Changelog

- `8.0.0-448` · Data version 2 replaced `dialog.enabled` with
  `conversationChoices.enabled` and added `conversationSubtitles.enabled`.
- `8.0.0-508` · Added `npcSpeech.enabled` and `playerSpeech.enabled`.
  The historical provider continued to advertise data version 2.

## GIMP data version 1 · 7.3.0-373 through 7.4.0-435

This initial implementation used protocol version 2 with `moddataversion` set
to `1`. Its envelope, nested Blackboard layout and notification fields match
the structure above. It exposed the common fields in the table except the two
conversation and two speech fields. It additionally exposed `dialog.enabled`
as a native Bool for dialogue customization.

### Changelog

- `7.3.0-373` · Initial GIMP implementation / data version.
