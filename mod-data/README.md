# Mod data repository

Each provider has a page with its GIMP contract, build coverage, and changelog.
Check the provider's page before subscribing to a field.

## Submit or update a mod

1. [Fork GIMP](https://github.com/gcatellani/GIMP/fork).
2. For a new mod, copy the [mod page template](../docs/mod-data-template.md)
   to `mod-data/my-mod.md`. Use a lowercase, hyphenated filename. For an
   update, edit your existing page and add a changelog line.
3. Use your mod name as the first heading and its published `modid` in each
   Provider identification table. Document the covered builds and each exposed
   field's path, type and meaning. Mark any breaking changes.
4. Open a pull request from your fork into GIMP's `main` branch. The pull
   request check validates the entries and previews the generated index. Leave
   the table below to the index generator.

After a pull request is merged, GitHub Actions regenerates the index below.
To regenerate it locally, run `python tools/update_mod_data_index.py`.

<!-- BEGIN GENERATED INDEX -->
| Mod | Provider ID |
|---|---|
| [HUD and Map Improvements](hud-and-map-improvements.md) | `gregory1985.hudandmapimprovements` |
<!-- END GENERATED INDEX -->
