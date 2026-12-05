# Food & Potions Overhaul

## Introduction

Food & Potions Overhaul publishes recovery state and rates for potions, meals, drinks and herbs, independently for health and mana. Potion rates describe native recovery, so count those sources once if combining rates.

Build coverage verified on Gothic 1 Remake 1.1, Build106_CL176207. The tables cover the currently supported recovery fields. The 2.1.2 release uses an earlier field set under the same legacy version. Its bundled GIMP.txt documents those fields.

### Source

- [Nexus Mods](https://www.nexusmods.com/gothic1remake/mods/725)
- [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3841139787)

### Changelog

- [`2.4.0`](#release-2-2-0) · Added optional shared recovery grants with Regen Mana And Health 2.3.0. The value Blackboard still publishes the 85 fields below.
- [`2.2.0`](#release-2-2-0) · Published the supported 85-field recovery subset, retaining legacy data version 2.

<a name="release-2-2-0"></a>

## Moddataversion 2 [Mod Version 2.2.0 to LATEST]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `modid` | String | `misterflames.potions-and-food-overhaul` |
| `moddataversion` | Int | `2` |
| `generation` | String | GUID identifying the current endpoint instance |
| `values` | Object | Reference to the value Blackboard |

This legacy v2 envelope publishes the single integer `moddataversion`. The two additional SemVer keys are absent. All 85 fields below are direct keys on the value Blackboard. The dots are part of each key name.

Consumers can check availability and freshness using `available`, `publishedAtSeconds` and `ttlSeconds`. The provider refreshes at most four times per second. Per-key signals broadcast a borrowed typed Blackboard snapshot with `key`, `value`, `modid`, `moddataversion`, `generation`, `revision` and `sequence`. Copy values during the callback if needed later.

### Offered values

| Path under `values` | Native type | Meaning and allowed values | Changelog |
|---|---|---|---|
| `available` | Float | `1` while the provider has current player data, `0` while unavailable. | - |
| `contract` | String | `misterflames.recovery`. | - |
| `publishedAtSeconds` | Float | Real-time timestamp from `Gameplay::GetRealTimeSeconds()`. | - |
| `revision` | Float | Counter for published data changes. | - |
| `ttlSeconds` | Float | Maximum valid snapshot age in real-time seconds. | - |
| `potion.health.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `potion.health.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `potion.health.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `potion.health.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `potion.health.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `potion.health.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `potion.health.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `potion.health.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `potion.health.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `potion.health.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `potion.mana.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `potion.mana.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `potion.mana.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `potion.mana.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `potion.mana.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `potion.mana.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `potion.mana.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `potion.mana.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `potion.mana.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `potion.mana.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `food.health.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `food.health.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `food.health.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `food.health.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `food.health.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `food.health.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `food.health.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `food.health.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `food.health.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `food.health.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `food.mana.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `food.mana.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `food.mana.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `food.mana.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `food.mana.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `food.mana.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `food.mana.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `food.mana.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `food.mana.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `food.mana.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `drink.health.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `drink.health.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `drink.health.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `drink.health.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `drink.health.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `drink.health.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `drink.health.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `drink.health.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `drink.health.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `drink.health.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `drink.mana.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `drink.mana.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `drink.mana.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `drink.mana.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `drink.mana.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `drink.mana.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `drink.mana.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `drink.mana.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `drink.mana.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `drink.mana.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `herb.health.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `herb.health.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `herb.health.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `herb.health.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `herb.health.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `herb.health.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `herb.health.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `herb.health.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `herb.health.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `herb.health.durationClock` | String | `world` for potions, `game` for nourishment. | - |
| `herb.mana.state` | String | `active` while this source can recover the resource, otherwise `inactive`. | - |
| `herb.mana.enabled` | Float | `1` if this category is configured on, otherwise `0`. | - |
| `herb.mana.present` | Float | `1` while the enabled recovery effect has time remaining, otherwise `0`. | - |
| `herb.mana.nativeRecovery` | Float | `1` for native potions, `0` for scripted nourishment. | - |
| `herb.mana.ratePerSecond` | Float | Active resource points per second. Zero while inactive. | - |
| `herb.mana.displayRate` | Float | Rate in the units given by `displayRateUnit`. Zero while the effect is absent. | - |
| `herb.mana.displayRateUnit` | String | `perSecond` for potions, `perMinute` for nourishment. | - |
| `herb.mana.remainingDuration` | Float | Seconds left on the clock given by `durationClock`. Zero while absent. | - |
| `herb.mana.totalDuration` | Float | Total effect seconds on the same clock. Zero while absent. | - |
| `herb.mana.durationClock` | String | `world` for potions, `game` for nourishment. | - |
