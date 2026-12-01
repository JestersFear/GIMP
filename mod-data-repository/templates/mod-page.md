# Mod name

## Introduction

Describe what your mod publishes through GIMP.

### Source

- [Mod download or source](https://example.com/)

### Changelog

Link each changelog entry to its data version section. For each new section,
use a unique anchor based on its first supported mod build.

- [`1.0.0-1`](#mod-1-0-0-1) · Initial GIMP implementation / data version.

<a name="mod-1-0-0-1"></a>

## Moddataversion 1.0.0 [Mod Version 1.0.0-1 to LATEST]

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

**Note:** Use one of these statuses in the **Changelog** column:

- `-` is the default for an unchanged field.
- `NEW` marks an added field.
- `CHANGE` marks a changed field. Add a line describing the change, using
  `<br>` to start the description on a new line in the table cell.
- `DELETED` marks a removed field or path. Show the old path struck through.
  If it was renamed, moved, or superseded, give the new field or path.

| Path under `values` | Native type | Meaning and allowed values | Changelog |
|---|---|---|---|
| `example.enabled` | Bool | Feature enabled, true or false | NEW |
