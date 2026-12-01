# Mod name

## Introduction

Describe what your mod publishes through GIMP.

### Source

- [Mod download or source](https://example.com/)

### Changelog

- `1.0.0-1` · Initial GIMP implementation / data version.

## Moddataversion 1.0.0 [Mod Version 1.0.0-1 - 1.0.0-1]

### Provider identification

| Field | Native type | Value |
|---|---|---|
| Discovery actor tag | Name | `GIMP` |
| `protocol` | String | `GIMP` |
| `protocolversion` | Int | `2` |
| `modid` | String | `exampleauthor.examplemod` |
| `moddataversion` | Int | `1` |
| `moddataversionminor` | Int | `0` |
| `moddataversionpatch` | Int | `0` |
| `generation` | String | Endpoint instance identifier |
| `values` | Object | Reference to the data Blackboard |

### Offered values

**Note:** Include removed fields at their old paths and strike them through.
In the **Breaking Change** column, mark them **Yes** and explain whether they
were removed, renamed, moved, or superseded. Give the new field or path when applicable.

| Path under `values` | Native type | Meaning and allowed values | Breaking Change |
|---|---|---|---|
| `example.enabled` | Bool | Feature enabled, true or false | |
