# Regen Mana And Health

## Introduction

Regen Mana And Health publishes passive health and mana recovery state, rates, intervals and cooldowns. From 2.3.0, the endpoint can also advertise `MFRG.SharedTick.V1` for compatible Food & Potions Overhaul builds. Consumers of the Blackboard can use the published rates for display.

Build coverage verified on Gothic 1 Remake 1.1, Build106_CL176207. The tables cover the currently supported recovery fields. The 2.1.3 release uses an earlier field set under the same legacy version. Its bundled GIMP.txt documents those fields.

### Source

- [Nexus Mods](https://www.nexusmods.com/gothic1remake/mods/45)
- [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3832027009)

### Changelog

- [`2.3.0`](#release-2-1-4) · Added the optional shared-tick capability for Food & Potions Overhaul 2.4.0. While sharing is active, timing fields describe one-second ticks.
- [`2.1.4`](#release-2-1-4) · Published the supported 23-field passive recovery subset, retaining legacy data version 2.

<a name="release-2-1-4"></a>

## Moddataversion 2 [Mod Version 2.1.4 to LATEST]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `modid` | String | `misterflames.regen-mana` |
| `moddataversion` | Int | `2` |
| `generation` | String | GUID identifying the current endpoint instance |
| `values` | Object | Reference to the value Blackboard |

This legacy v2 envelope publishes the single integer `moddataversion`. The two additional SemVer keys are absent. All 23 fields below are direct keys on the value Blackboard. The dots are part of each key name.

Consumers can check availability and freshness using `available`, `publishedAtSeconds` and `ttlSeconds`. The provider refreshes at most four times per second. Per-key signals broadcast a borrowed typed Blackboard snapshot with `key`, `value`, `modid`, `moddataversion`, `generation`, `revision` and `sequence`. Copy values during the callback if needed later.

### Offered values

| Path under `values` | Native type | Meaning and allowed values | Changelog |
|---|---|---|---|
| `available` | Float | `1` while the provider has current player data, `0` while unavailable. | - |
| `contract` | String | `misterflames.recovery`. | - |
| `publishedAtSeconds` | Float | Real-time timestamp from `Gameplay::GetRealTimeSeconds()`. | - |
| `revision` | Float | Counter for published data changes. | - |
| `ttlSeconds` | Float | Maximum valid snapshot age in real-time seconds. | - |
| `regeneration.health.enabled` | Float | `1` if passive recovery is configured on for the resource, otherwise `0`. | - |
| `regeneration.health.state` | String | `active`, `idle` while eligible and waiting, or `inactive`. | - |
| `regeneration.health.ratePerSecond` | Float | Active passive recovery rate in points per second. Zero while inactive. | - |
| `regeneration.health.amountPerTick` | Float | Nominal passive points per configured tick. During shared timing, this is the nominal one-second share. | - |
| `regeneration.health.tickIntervalSeconds` | Float | Configured tick interval in active gameplay seconds. One during shared timing. | - |
| `regeneration.health.nextTickSeconds` | Float | Active gameplay seconds until the next eligible tick, including any remaining cooldown. | - |
| `regeneration.health.cooldownSeconds` | Float | Remaining cooldown in active gameplay seconds. | - |
| `regeneration.health.cooldownTotalSeconds` | Float | Configured cooldown in active gameplay seconds. | - |
| `regeneration.health.recoveryCap` | Float | Resource value that the current recovery cycle can reach. | - |
| `regeneration.mana.enabled` | Float | `1` if passive recovery is configured on for the resource, otherwise `0`. | - |
| `regeneration.mana.state` | String | `active`, `idle` while eligible and waiting, or `inactive`. | - |
| `regeneration.mana.ratePerSecond` | Float | Active passive recovery rate in points per second. Zero while inactive. | - |
| `regeneration.mana.amountPerTick` | Float | Nominal passive points per configured tick. During shared timing, this is the nominal one-second share. | - |
| `regeneration.mana.tickIntervalSeconds` | Float | Configured tick interval in active gameplay seconds. One during shared timing. | - |
| `regeneration.mana.nextTickSeconds` | Float | Active gameplay seconds until the next eligible tick, including any remaining cooldown. | - |
| `regeneration.mana.cooldownSeconds` | Float | Remaining cooldown in active gameplay seconds. | - |
| `regeneration.mana.cooldownTotalSeconds` | Float | Configured cooldown in active gameplay seconds. | - |
| `regeneration.mana.recoveryCap` | Float | Resource value that the current recovery cycle can reach. | - |
