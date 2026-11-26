## Summary
<!-- What component(s), dressed toolhead(s), material(s), curve(s), or physics reference(s) does this PR add or update? -->

## Provenance & Verification
- **Verification tier(s):** `measured` / `datasheet` / `cad_estimate` / `calculated` / `community_reported`
- **Sources:**
  - <!-- Link to official vendor datasheet / archive.org mirror / measurement setup notes -->

## Checklist
- [ ] Searched existing records (`data/`) and aliases to avoid duplicates.
- [ ] Every file `id` matches its relative path under `data/` (lowercase `[a-z0-9-]`).
- [ ] Every numeric field uses a canonical unit suffix from `ARCHITECTURE.md` (and any converted datasheet values are noted).
- [ ] No copyrighted vendor PDFs or binary files were committed (`local/` and `build/` remain untracked).
- [ ] Ran `printdb validate --community-only` and `printdb lint --community-only` with zero errors.
- [ ] If Pydantic models in `src/printdb/models/` changed, ran `printdb export-schemas` and updated docs (`ARCHITECTURE.md` / `docs/agent/*`).
- [ ] Ran `pytest`.
