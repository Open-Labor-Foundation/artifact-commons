#!/usr/bin/env node
/**
 * The certification gate for board-addins/: a pack cannot be trusted as a
 * real, working artifact until it passes these checks. Mirrors
 * labor-commons-curator's model (test scenarios derived from the record's
 * own stated claims, GOVERNANCE.md's ratified model for platform-level
 * trust) applied to what an artifact actually is here -- a manifest making
 * claims (artifact_types, seeds) that have to be backed by real files, not
 * just plausible-looking JSON.
 *
 * No JSON Schema library dependency on purpose: this repo is otherwise
 * just data files (no package.json, no node_modules) and the checks below
 * don't need a generic schema engine -- schemas/addin-manifest.schema.json
 * documents the real shape (matching commons-board's actual AddinManifest
 * type, the real consumer), and this script enforces it directly against
 * that documented shape plus the cross-file consistency checks a generic
 * validator couldn't do anyway (catalog.json vs. manifest.json drift,
 * seed files actually existing).
 *
 * Exit non-zero on any failure -- that's what makes this a gate, not just
 * a report.
 */
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const addinsDir = path.join(repoRoot, "board-addins");
const errors = [];

function fail(context, message) {
  errors.push(`${context}: ${message}`);
}

function readJson(filePath, context) {
  if (!existsSync(filePath)) {
    fail(context, `missing file ${path.relative(repoRoot, filePath)}`);
    return null;
  }
  try {
    return JSON.parse(readFileSync(filePath, "utf8"));
  } catch (err) {
    fail(context, `invalid JSON in ${path.relative(repoRoot, filePath)}: ${err.message}`);
    return null;
  }
}

const ID_PATTERN = /^[a-z0-9][a-z0-9-]*$/;

function validateManifestShape(manifest, context) {
  const required = ["id", "version", "name", "description", "artifact_types"];
  for (const field of required) {
    if (manifest[field] === undefined) fail(context, `manifest missing required field "${field}"`);
  }
  if (typeof manifest.id === "string" && !ID_PATTERN.test(manifest.id)) {
    fail(context, `id "${manifest.id}" does not match ^[a-z0-9][a-z0-9-]*$`);
  }
  if (manifest.artifact_types !== undefined) {
    if (!Array.isArray(manifest.artifact_types) || manifest.artifact_types.length === 0) {
      fail(context, "artifact_types must be a non-empty array");
    }
  }
  const knownTopLevel = new Set(["id", "version", "name", "description", "author", "cb_min_version", "artifact_types", "nav", "pages", "seeds"]);
  for (const key of Object.keys(manifest)) {
    if (!knownTopLevel.has(key)) fail(context, `unknown top-level field "${key}" -- not part of commons-board's AddinManifest shape`);
  }
}

function validateSeedsExist(manifest, packDir, context) {
  for (const seedRef of manifest.seeds ?? []) {
    const seedPath = path.join(packDir, seedRef);
    if (!existsSync(seedPath)) {
      fail(context, `manifest claims seed "${seedRef}" but ${path.relative(repoRoot, seedPath)} does not exist`);
    }
  }
}

function validateArtifactTypeSchemas(manifest, packDir, context) {
  const schemasDir = path.join(packDir, "schemas");
  for (const artifactType of manifest.artifact_types ?? []) {
    const schemaPath = path.join(schemasDir, `${artifactType}.schema.json`);
    if (!existsSync(schemaPath)) {
      fail(context, `artifact_types declares "${artifactType}" but schemas/${artifactType}.schema.json does not exist`);
      continue;
    }
    const schema = readJson(schemaPath, context);
    if (schema && typeof schema === "object" && !schema.type && !schema.properties && !schema.$schema) {
      fail(context, `schemas/${artifactType}.schema.json does not look like a JSON Schema (no type/properties/$schema)`);
    }
  }
}

function validateCatalogEntryMatchesManifest(entry, manifest, context) {
  const fieldsToMatch = ["id", "name", "version"];
  for (const field of fieldsToMatch) {
    if (entry[field] !== manifest[field]) {
      fail(context, `catalog.json's "${field}" ("${entry[field]}") does not match manifest.json's "${field}" ("${manifest[field]}")`);
    }
  }
  const entryTypes = [...(entry.artifact_types ?? [])].sort();
  const manifestTypes = [...(manifest.artifact_types ?? [])].sort();
  if (JSON.stringify(entryTypes) !== JSON.stringify(manifestTypes)) {
    fail(context, `catalog.json's artifact_types [${entryTypes.join(", ")}] does not match manifest.json's [${manifestTypes.join(", ")}]`);
  }
}

function main() {
  const catalog = readJson(path.join(repoRoot, "catalog.json"), "catalog.json");
  if (!catalog) {
    console.error(errors.join("\n"));
    process.exit(1);
  }
  if (!Array.isArray(catalog.packs)) {
    fail("catalog.json", '"packs" must be an array');
  }

  const packDirs = existsSync(addinsDir)
    ? readdirSync(addinsDir).filter((name) => statSync(path.join(addinsDir, name)).isDirectory())
    : [];

  for (const entry of catalog.packs ?? []) {
    const context = `board-addins/${entry.id}`;
    if (!packDirs.includes(entry.id)) {
      fail("catalog.json", `pack "${entry.id}" is listed but board-addins/${entry.id}/ does not exist`);
      continue;
    }
    const packDir = path.join(addinsDir, entry.id);
    const manifest = readJson(path.join(packDir, "manifest.json"), context);
    if (!manifest) continue;

    validateManifestShape(manifest, context);
    validateSeedsExist(manifest, packDir, context);
    validateArtifactTypeSchemas(manifest, packDir, context);
    validateCatalogEntryMatchesManifest(entry, manifest, context);
  }

  const catalogIds = new Set((catalog.packs ?? []).map((entry) => entry.id));
  for (const dirName of packDirs) {
    if (!catalogIds.has(dirName)) {
      fail("catalog.json", `board-addins/${dirName}/ exists but is not listed in catalog.json -- unreachable through commons-board`);
    }
  }

  if (errors.length > 0) {
    console.error(`Certification gate failed with ${errors.length} error(s):\n`);
    for (const error of errors) console.error(`  - ${error}`);
    process.exit(1);
  }

  console.log(`Certification gate passed: ${catalog.packs?.length ?? 0} pack(s) validated.`);
}

main();
