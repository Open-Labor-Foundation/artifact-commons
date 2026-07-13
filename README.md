# artifact-commons

A peer catalog to [labor-commons](https://github.com/Open-Labor-Foundation/labor-commons), holding not professional boundaries but previously built solutions. The same reuse principle applies one layer up: a solution built by one business isn't scoped to that business. Any other operator can use it as-is or adapt it, without needing to know the catalog exists — that responsibility sits with the platform ([commons-board](https://github.com/Open-Labor-Foundation/commons-board) / [commons-crew](https://github.com/Open-Labor-Foundation/commons-crew)), not the user.

> **Status: scaffolded, not yet wired up.** See [open-labor-foundation/ARCHITECTURE.md](https://github.com/Open-Labor-Foundation/open-labor-foundation/blob/main/ARCHITECTURE.md) for the full ecosystem picture. This repo holds the real board-addin content moved over from [commons-artifacts](https://github.com/Open-Labor-Foundation/commons-artifacts) — its addin-economy role is moving here permanently, per that repo's own README. What's not built yet: commons-crew's matching tool (check artifact-commons for an exact or close match before building from scratch — architecturally resolved in `ARCHITECTURE.md`, not implemented), a certification gate for artifacts (the model is ratified in [open-labor-foundation/GOVERNANCE.md](https://github.com/Open-Labor-Foundation/open-labor-foundation/blob/main/GOVERNANCE.md), extending labor-commons-curator's), and in-product publishing from a running commons-board (no git required). Today, commons-board's `addin-registry.ts` still defaults to reading `commons-artifacts/ca-board-addins/catalog.json` — repointing it at this repo's `catalog.json` is a deliberate follow-up, not bundled into this scaffolding.

## What's here

`board-addins/` — commons-board addins: a functional pack (governance rules, artifact schemas, seed data, UI routes) that installs into a running board and adds capability specific to an industry, org shape, or operating model. Each addin folder contains a `manifest.json` in the exact `AddinManifest` shape commons-board's `addin-registry.ts` already parses — this repo reuses that schema rather than inventing a new one. `catalog.json` at the repo root indexes every pack.

Two real packs migrated from commons-artifacts, both `status: "available"` with working schemas and seed data:

- **gig-cooperative** — service catalog, member interaction protocol, earnings distribution model, dispute resolution, onboarding tracks, professional review gate. For platform-based gig worker delivery cooperatives.
- **startup-launch** — venture profile, launch plan, tooling tracker, financial policy with spend controls. For founder-stage companies.

commons-artifacts also lists several `status: "roadmap"` packs — descriptions of hypothetical future functionality with no real manifest or schema behind them yet. Those stayed in commons-artifacts rather than moving here: an artifact catalog should hold artifacts, not placeholders for ones that don't exist.

## What's not here (yet)

- **Standalone deliverables** — commons-artifacts' other category (a generated deliverable, unzip and run, no board required) isn't migrated. It may belong here eventually under the same reuse principle; it wasn't moved in this pass.
- **Matching** — `ARCHITECTURE.md` resolves this as a commons-crew tool (search artifact-commons before build-from-scratch, through the same governed propose/approve/execute loop `delegate_to_child` already uses), not a separate service. Not implemented.
- **Certification** — an artifact shouldn't be surfaced as a trusted match on description alone. `GOVERNANCE.md` states the model this needs to extend; the gate itself doesn't exist yet.

## License

By contributing, you confirm that you have the right to contribute this content and that you agree to license it under [AGPL-3.0](LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md).
