# Contributing to artifact-commons

> **A note on contributions:** This repository is public for transparency, but is not yet accepting external issues or pull requests directly. Issues are disabled repo-wide, and pull requests from outside collaborators aren't reviewed at this stage. In-product publishing (from inside a running commons-board, no git required) is the intended long-term path and isn't built yet either — see [open-labor-foundation/ARCHITECTURE.md](https://github.com/Open-Labor-Foundation/open-labor-foundation/blob/main/ARCHITECTURE.md) for where this fits.

## What belongs here

A solution built by one business isn't scoped to that business — the same reuse principle [labor-commons](https://github.com/Open-Labor-Foundation/labor-commons) applies to specialist definitions, one layer up. Today that means [commons-board](https://github.com/Open-Labor-Foundation/commons-board) addins: a functional pack — governance rules, artifact schemas, seed data, UI routes — that installs into a running board and adds capability specific to an industry, org shape, or operating model.

## How a board-addin is structured

Each addin is a folder under `board-addins/` containing:

- `manifest.json` — id, version, description, the artifact types it defines, navigation entries, UI pages, and any seed scripts. This is the same `AddinManifest` shape commons-board's `addin-registry.ts` already parses — nothing new to design here, reuse it exactly.
- `schemas/` — one JSON Schema per artifact type the addin introduces.
- `seeds/` (optional) — scripts that populate starter data for the addin's artifact types.
- `README.md` — what the addin does and who it's for.

`catalog.json` at the repo root indexes every pack (see the existing two for the exact shape).

## Certification gate

`node scripts/validate-catalog.mjs` runs in CI on every push and PR and has to pass: every artifact type declared in a manifest needs a matching `schemas/{type}.schema.json`, every seed file a manifest claims has to actually exist, and `catalog.json`'s entry for a pack has to match that pack's real `manifest.json` (id, name, version, artifact_types). Run it locally before opening a PR.

## License

By contributing, you confirm that you have the right to contribute this content and that you agree to license it under [AGPL-3.0](LICENSE). This means anyone can use, run, and build on it — as long as they share their modifications under the same terms.
