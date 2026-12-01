# Mod Data Repository

Each provider has a page with its GIMP contract, build coverage, and changelog.
Check the provider's page before subscribing to a field.

## How to submit / update / remove a mod

1. [Fork GIMP](https://github.com/g1r-modcommunity/GIMP/fork).
2. For a new mod, copy the [mod page template](templates/mod-page.md)
   to `mod-data-repository/my-mod.md`. Use a lowercase, hyphenated filename. For an
   update, edit your existing page and add a changelog line. To remove an
   entry, delete its page from your fork.
3. Use your mod name as the first heading and its published `modid` in each
   Provider identification table. Document the covered builds and each exposed
   field's path, type and meaning. In the **Changelog** column, use `-` for
   unchanged fields, `NEW` for additions, `CHANGE` with a description, or
   `DELETED` with the old path struck through. Give the replacement path when
   a field was renamed, moved, or superseded.
   For a new data version, add a section with the first supported mod version
   and `LATEST` as the end of the range. In the previous section, replace
   `LATEST` with the last mod version that supported that data version.
4. Open a pull request from your fork into GIMP's `main` branch. The pull
   request check validates the entries and previews the generated index. Leave
   the table below to the index generator.

After a pull request is merged, GitHub Actions regenerates the index below.

## Mod Data Repository Overview

<!-- BEGIN GENERATED INDEX -->
| Mod | Provider ID |
|---|---|
| [HUD and Map Improvements](hud-and-map-improvements.md) | `gregory1985.hudandmapimprovements` |
<!-- END GENERATED INDEX -->
