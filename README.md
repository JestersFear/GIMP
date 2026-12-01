<h1 align="center"><img src="assets/GIMP-Repository-Avatar.jpg" alt="" width="64" valign="middle"> Gothic 1 Remake Inter-Mod Protocol (GIMP) <img src="assets/GIMP-Repository-Avatar.jpg" alt="" width="64" valign="middle"></h1>

GIMP aims to let Gothic 1 Remake mods exchange structured information without
hardcoding other mods' script classes or requiring every provider to be installed. The idea is to achieve lower coupling.

**Current protocol version: 2**

### Changelog

- **2026-12-01 (Protocol v2)** — Defined integer major, minor, and patch fields for SemVer data contracts.
- **2026-12-01 (No Version Change)** — Added SemVer information and backward compatibility instructions. Started the [Mod Data Repository](mod-data-repository/).
- **2026-11-17 (Protocol v2)** — Defined the typed Blackboard endpoint and how consumers subscribe to value changes.
- **2026-11-17 (Protocol v1)** — Initial release of the GIMP specification.

## Mod Data Repository

The [mod data repository](mod-data-repository/) records each provider's full data
structure, the versions and builds that expose it, and its GIMP changelog.

See [submission guide](mod-data-repository/#how-to-submit--update--remove-a-mod) to contribute your own mod-data entry.

## How it works

### Basics

We distinguish:
- Providers: they offer data via a standard interface and format (GIMP)
- Consumers: they consume data provided by other mods using GIMP

A mod can be both at the same time, a provider and consumer.
A mod exposes data over __one__ interface.
A mod can consume from __multiple__ sources / providers.

```mermaid
flowchart LR
    Provider["Mod 1 (Provider)"] -->|Exposed mod data| Consumer["Mod 2 (Consumer)"]
```

### Provider

To provide GIMP-compatible data, a mod:

1. Creates its endpoint during `HandleReadyForPlay()` or earlier and gives the actor the `GIMP` tag.
2. Stores its identity and typed key/value data in the endpoint.
3. Updates a value and sends that key's change notification when the value changes.

The following illustrates the data structure. The actual data lives in Unreal objects in memory; no JSON file or JSON parsing is needed.

```json
{
  "protocol": "GIMP",
  "protocolversion": 2,
  "modid": "exampleauthor.regeneration",
  "moddataversion": 1,
  "moddataversion_minor": 0,
  "moddataversion_patch": 0,
  "generation": "endpoint-guid",
  "values": {
    "regeneration.health.state": "active",
    "regeneration.health.ratePerSecond": 0.2,
    "regeneration.mana.state": "idle",
    "regeneration.mana.ratePerSecond": 0.5
  }
}
```
- `protocol` identifies that the mod supports GIMP
- `protocolversion` specifies the GIMP format version (`2` for this specification).
- `modid` identifies the data source and stays stable across updates.
- `moddataversion`, `moddataversion_minor`, and `moddataversion_patch` are native Int fields for the data contract's major, minor, and patch versions. The data contract is versioned independently of the mod's release version.
- `generation` distinguishes endpoint instances; it is **not a shared game-session UUID**. Providers generate a new one when replacing their endpoint.
- `values` holds documented key/value pairs. Consumers recognize supported contracts and ignore unknown fields.

### Consumer

To consume GIMP-compatible data, a mod:

1. Discovers providers the next gameplay tick after `HandleReadyForPlay()` by calling `Gameplay::GetAllActorsWithTag(n"GIMP", Endpoints)`. An optional second scan after 10 gameplay seconds catches delayed providers; it cannot guarantee finding providers that appear later still.
2. Checks `protocol == "GIMP"` and `protocolversion == 2` before reading v2-specific fields or subscribing. Skip other versions unless a separate compatibility implementation supports them.
3. Checks `modid` to identify sources, then validates the native types and compares the data contract's major, minor, and patch numbers.
4. It then checks the key/data-store `values` for keys it wants to subscribe to.
5. When a value changes, the provider informs the registered consumer of which key changed and provides the change in the form: `key`, `value`. The consumer can then either act on that information directly, defer it to a queue or discard the value and poll the data himself upon receiving the notification.

## Technical details

The discovery tag stays `GIMP` for every protocol version; the endpoint's `protocolversion` decides how it must be read. `moddataversion` remains separate: adopting GIMP v2 does not by itself change a mod's data contract version.

### How data is stored

The current tested representation uses native `UBlackboardComponent` objects:
- The tagged actor's Blackboard stores `protocol`, `modid`, and `generation` as native Strings. It stores `protocolversion` and all three data version fields as native Ints. Validate each Blackboard entry type before reading it.
- Its `values` entry holds an object reference to another Blackboard containing the actual key/value pairs.
- Value keys have explicit types: string or number (`float32` in this implementation). For example, use `GetValueAsString()` and `GetValueAsFloat()` to read them.
- Providers define the key names and types in `UBlackboardData` and initialize each Blackboard through `AAIController.UseBlackboard()`. This is the tested carrier; consumers only need native ModKit types, not the provider's custom script classes. Both sides must agree on each key's meaning, type and units. A notification therefore needs no separate `type` field: consumers use the supported data contract and validate the native entry type before reading it.

### How subscriptions and updates work

For each key that offers notifications, the provider creates a native `USceneComponent` on the value Blackboard's owner actor. The tested example uses a key named `random` and a signal component named `random`. Its `OnComponentActivated` delegate is used explicitly to deliver updates; it does not automatically observe Blackboard writes.

The consumer finds that component and binds its own callback:

```cpp
auto Signal = USceneComponent::Get(Values.GetOwner(), n"random");
if (IsValid(Signal))
    Signal.OnComponentActivated.AddUFunction(this, n"OnRandomChanged");
```

Read the current stored value once after subscribing. Subsequent notifications carry a separate native Blackboard snapshot containing `key` and its typed `value`. The event's component parameter refers to this snapshot, not the provider's current value store. If a snapshot includes the data contract version, include all three native Int fields with the same values as the envelope.

Declare the callback as `UFUNCTION() void OnRandomChanged(UActorComponent Component, bool Reset)`. Cast `Component` to `UBlackboardComponent`, validate it, then read the key and value using the type defined by the data contract.

The provider first updates its current value, prepares the snapshot and sends it:

```cpp
Signal.OnComponentActivated.Broadcast(Snapshot, false);
```

Only notify when the value changes. Each key has its own signal. This explicit `Broadcast()` does not activate or deactivate the component.

Callbacks run synchronously. The snapshot is borrowed for the callback: **copy its fields before returning** if you want to keep the update or put it in a queue. The provider can release the snapshot afterward. Later updates do not change the consumer's copied values. Keep callbacks short and bound any queue's size.

Unsubscribe with `Signal.OnComponentActivated.Unbind(this, n"OnRandomChanged")` when no longer interested or before discarding a valid endpoint. Missing or unsupported providers simply mean unavailable data; the consumer must still work without them.

## Data compatibility and versioning

The data contract version follows [Semantic Versioning (SemVer)](https://semver.org/)
independently of the mod's release version. Use `MAJOR.MINOR.PATCH` and increment:

- `MAJOR` for incompatible contract changes, such as removing an exposed field.
- `MINOR` for backward-compatible additions, such as exposing a new field.
- `PATCH` for backward-compatible fixes.

For example, from `1.2.3`, a breaking change gives `2.0.0`, a compatible addition
gives `1.3.0`, and a compatible fix gives `1.2.4`. Compare versions using
the three non-negative integers in order. For example, `2.10.0` sorts after
`2.9.0`. Incrementing major resets minor and patch to zero. Incrementing minor
resets patch to zero.

### Legacy integer revisions

Earlier GIMP v2 providers published only the integer `moddataversion`.
When both new keys are absent, consumers can default minor and patch to zero
for a legacy provider revision they explicitly support. If either new field is
present, require both to exist and validate all three as non-negative Ints.
Providers adopting this specification publish all three fields, including zeros.

### Mod release versions and subscribed fields

For changes to a GIMP data contract, providers should increase the mod's **major release version**
only when they remove an exposed field, move it in the hierarchy, rename it,
change its type, or change its bounds or allowed values. For example, putting
a previously top-level value under another key changes its path and breaks
existing subscriptions. Increment `moddataversion` for those contract changes.
Adding fields alone should increment the data contract's minor version
(`moddataversion_minor`) and reset its patch version to zero.

Consumers should check the provider's **minor release version** as well as its
major version and the three data version fields. The GIMP v2 envelope does not carry
the mod release version, so use the provider's release metadata when available.
On discovery, upgrade, and endpoint replacement, verify that each previously
subscribed field still exists at the expected path with the expected type and
signal. Treat a missing or incompatible field as unavailable and keep valid
subscriptions working.

## Reference implementation

Try the small provider and consumer to see pushed values and delayed queue processing in game:

- [Provider ZIP](reference-implementation/2/GIMP-Push-Provider-0.0.1.zip)
- [Consumer ZIP](reference-implementation/2/GIMP-Push-Consumer-0.0.1.zip)
- [Complete source ZIP](reference-implementation/2/GIMP-Reference-Sources-0.0.1.zip)
- [Installation and usage](reference-implementation/2/README.md), [browse the source](reference-implementation/2/#read-and-rebuild), [checksums](reference-implementation/2/SHA256SUMS.txt)

These examples use **protocolversion 2** and publish only the legacy integer `moddataversion`. Their source and ZIPs demonstrate the earlier layout. Notification types come from the supported data contract; no separate `type` field is sent. The package0.0.1 downloads have been refreshed in place for v2. They are test references, not a production-ready library: allocation costs and save/world-transition cleanup still need validation.

## References
GIMP is compatible with the [Official Gothic 1 Remake ModKit](https://github.com/AlkimiaInteractive/G1R-Modkit)
