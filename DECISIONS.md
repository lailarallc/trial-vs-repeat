# trial-vs-repeat (Leaky Bucket) — Decisions Log

Permanent record of choices that should survive session turnover.
If a decision is reversed, strike it through and add the replacement
below — don't delete.

---

## Format

Each entry:
- **Date** — when decided
- **Decision** — one sentence, imperative voice
- **Why** — the reasoning, including what was tried and rejected
- **Scope** — what this applies to (file, chunk, deliverable, or "global")
- **Do not** — explicit anti-instructions, if any

---

## Architecture & Pipeline

### 2026-07-06 — Vendor the shared packages into `packages/` (series pattern)
- **Why:** Fly's Docker build context is this repo only; it can't reach a sibling
  repo path. The established series pattern (Spin Rate, Decompose) vendors shared
  packages into each repo's `packages/` and pip-installs them in the Dockerfile.
  #4 vendors `lailara-palette`, `cinderhaven-store-universe`, and
  `cinderhaven-household-panel` from Decompose. The panel is a seed-locked
  deterministic generator, so the vendored copy produces identical data — no
  divergent dataset, honoring "reuse the shared package, no second copy of the data."
- **Scope:** global (build + deploy)
- **Do not:** edit the vendored panel here. If the canonical panel changes in
  Decompose (#3), re-sync the vendored copy under the canonical change protocol —
  it must not drift. Any change that would move canonical figures needs Shawn's approval.

### 2026-07-06 — Use the in-process `cinderhaven_household_panel` package; no database
- **Why:** Matches the architecture locked for Decompose (#3). Keeps Leaky
  Bucket off the cinderhaven-db fragility surface (cred sync, 503
  health-gate, pg health-check). One source of data, built/cached in memory
  at startup.
- **Scope:** global
- **Do not:** stand up Postgres, add DATABASE_URL, or copy the panel data.
  Health check is liveness only.

### 2026-07-06 — Keep folder name `trial-vs-repeat`; product name is "Leaky Bucket"
- **Why:** Shawn chose to keep the existing folder name. Product/branding
  and intended subdomain remain "Leaky Bucket" / `leakybucket.lailarallc.com`.
- **Scope:** global
- **Do not:** rename the folder or assume the subdomain is final — confirm
  subdomain with Shawn before deploy.

---

## Data & Schema

### 2026-07-06 — Panel must carry burn-in + two seeded launch stories (owned by #3)
- **Why:** #4 needs a burn-in period to identify first-ever purchases
  (trial), and the two contrasting launches (high-trial/~15% repeat doomed
  launch; modest-trial/45%+ repeat quiet winner) are the demo.
- **Scope:** shared panel package
- **Do not:** patch these in as a #4-local hack. If missing, it's a #3
  change under the canonical change protocol + Shawn's approval.

---

## Data & Schema (continued)

### 2026-07-06 — Repeat window default is 52 weeks, not the brainstorm's 8/12
- **Why:** Measured the shared panel's actual repeat timing (probe in HANDOFF.md).
  The panel models launch repeat spread across quarters (~0.5/quarter), so repeat
  within 8/12 weeks is near-zero (leaky 1.6%/3.5%, sticky 4.7%/10.3%) and the
  advertised "~15% doomed vs 45%+ winner" story only emerges at ~52 weeks (leaky
  14.3%, sticky 51.4% — matching #3's canonical 16%/55% "ever repeats"). These
  categories (pantry staples, snack bites) repeat on a quarterly cycle, so a 12-month
  window is the honest read. Window stays a parameter (options 8/12/26/52).
- **Scope:** `app/panel_data.py` DEFAULT_REPEAT_WINDOW_WEEKS, filter bar default.
- **Do not:** change the panel to hit the 8/12-week numbers — the panel is #3-owned
  and seed-locked. If Shawn wants the brief's 8/12 default, it's a one-constant change
  here; the sticky>leaky contrast holds at every window regardless.

### 2026-07-28 — Panel-measured households, not brand-scale
- **Decision:** This tool reports **panel-measured** household counts. It does not
  apply the panel's brand projection factor k (~164.07; see 2026-12-12). Ratified after the fact —
  the choice was made implicitly and is written down here so it stops being
  accidental.
- **SUPERSEDED in part (2026-12-12):** the "no absolute dollar figure anywhere" premise
  below no longer holds: since c978adc (2026-07-30) the verdict shows an in-panel
  trade-burn dollar figure, and that figure stays. The panel-measured ruling itself
  stands. See 2026-12-12 "Trade-burn dollar figure stays".
- **Why it's a choice and not a defect:** the tool displays **no absolute dollar
  figure anywhere** — zero literal `$` in `app/views/` or `app/layout.py`. Nothing
  in it is brand-scale, so there is no sibling view for panel-scale counts to be
  inconsistent with. Both scales are internally consistent; the numbers are not
  wrong under either. Adopting k would be porting a feature (this repo's pinned
  panel has no `get_projection_factor` at all) and would shift the Flow tab, the
  cohort triangle, and the trial curve — not a one-line change, and not one to
  make without a rendered review.
- **Root cause of the confusion:** panel **0.2.0 changed the meaning of its output**
  — `get_buyer_flow()` and the period metrics began multiplying absolute counts by
  k — and shipped that as a **minor** bump. The API signature did not move, so
  nothing flagged it. `test_whole_brand_flow_mirrors_panel` was the only detector,
  and it failed or passed purely on which vendored copy `sys.path` resolved, which
  is why it read as intermittent and went four cycles without diagnosis.
- **Versioning policy this implies:** for `cinderhaven-household-panel`, a change to
  **what the numbers mean** is a **major** version, regardless of whether the API
  signature changed. Output scale is part of the contract.
- **Scope:** `pyproject.toml` now pins `>=0.1.0,<0.2.0` — the upper bound is
  load-bearing, not caution. `trial_repeat.buyer_flow()` docstring no longer claims
  to mirror the panel's `get_buyer_flow()`. `test_whole_brand_flow_mirrors_panel`
  became `test_whole_brand_flow_matches_the_panel_transactions`, deriving its
  expectation from `get_transactions()` (never projected under either version) so it
  passes against both — verified against 0.1.0 and 0.2.0. Added
  `test_whole_brand_flow_is_panel_measured_not_brand_scale` to guard this entry.
- **Also fixed, and the more user-visible half:** panel-scale is defensible;
  *unlabelled* panel-scale is not. A reader seeing ~2,200 "Households" for a $25M
  brand either misreads the brand as tiny or cannot interpret it. Unlike Decompose,
  this tool has no glossary line disclosing the panel basis. Three axis labels now
  state it (`flow.py` ×2, `cohort.py` ×1), deriving the count from
  `panel_data.N_HOUSEHOLDS` rather than hard-coding it.
- **Do not:** "fix" the counts by multiplying by k without a rendered review of all
  three charts and Shawn's sign-off — it is a ~164x move on a live CFO-facing tool.
- **Known and deliberately not solved here:** there is no canonical
  `cinderhaven-household-panel` repo. It exists as two vendored copies at two
  versions, which is why 0.1.0 and 0.2.0 are both "current". Same vendoring problem
  as `lailara-frame`'s copies; belongs in that later pass. See PLAN.md "Panel
  vendoring divergence".

### 2026-12-11 — Build every repeat window as `pd.Timedelta(N, unit="W")`
- **Decision:** The repeat window is constructed positionally with a unit, never with the
  `weeks=` / `days=` keywords or a string such as `"52W"`.
- **Why:** Under pandas 2.3.3 + numpy 2.5.1 all three of those forms emit numpy's
  "generic unit" DeprecationWarning (probed 2026-12-11; positional + unit and
  `np.timedelta64` do not). numpy says the warning becomes an error, and CI/Docker install
  unpinned numpy, so the next numpy release would stop every repeat number. Same value
  either way (52 W == 364 D). Made by the /improve batch without the owner; reversible.
- **Scope:** every place this repo (outside vendored `packages/`) builds a Timedelta:
  `app/trial_repeat._window` (feeds `repeat_summary`, `failed_trial_burn`,
  `depth_of_repeat`), `client_mode.compute_trial_repeat`, and test oracles in
  `tests/test_trial_repeat.py` / `tests/test_client_mode.py`. Guarded by
  `test_window_builds_without_numpy_timedelta_deprecation` in both test files.
- **Do not:** add a `pd.Timedelta(weeks=|days=|hours=...)` or string-form Timedelta in
  `app/`, `client_mode.py`, `scripts/` or `tests/`; grep for `Timedelta(` before merging
  any change that adds one. The two guard tests only see the two existing call sites.

### 2026-12-11 — Note on "Panel-measured households" (2026-07-28): its premise changed
- **Fact:** That entry's "Why" says the tool displays no absolute dollar figure anywhere.
  Since c978adc (2026-07-30) the verdict shows a trade-support burn in dollars. It is
  in-panel and labelled "panel dollars, not universe-projected", so it does not contradict
  the panel-measured ruling, but the stated reason for the ruling no longer holds.
- **Safe default taken:** did not edit the 2026-07-28 entry or any figure; corrected only
  the `buyer_flow` docstring that repeated the stale claim. Whether a panel-dollar figure
  should sit in a $25M-brand story is logged for the owner (HANDOFF, Needs you).

### 2026-12-12 — Projection factor k is ~164.07
- **Decision:** k is ~164.07, as in `pyproject.toml`: the July re-anchor to verified
  CY2025, same as Decompose's panel. The ~166.5 citations in the 2026-07-28 entry and
  PLAN "Panel vendoring divergence" were stale and now read ~164.07 (and ~164x).
- **No figure moves:** this tool does not apply k (panel-measured ruling, 2026-07-28);
  docs only. Owner ruling via NEEDS-YOU #12.

### 2026-12-12 — Trade-burn dollar figure stays
- **Decision:** keep the in-panel trade-burn dollar figure the verdict has shown since
  c978adc (2026-07-30). The 2026-07-28 "no dollar figure anywhere" premise is marked
  superseded in place; the panel-measured ruling stands.
- **No figure moves:** docs only. Owner ruling via NEEDS-YOU #13.

### 2026-12-12 — client-mode CI installs lailara_engagement from the org
- **Decision:** `client-mode.yml` installs `lailara_engagement` from
  `lailarallc/lailara-engagement` @ v0.2.2 with the org-level `LAILARA_ENGAGEMENT_TOKEN`
  (same secret, same token-URL form). `MsShawnP/lailara-engagement` already redirects
  there (checked with `gh api`, tag v0.2.2 present), so the install resolves to the same
  code. Comment and step name now say v0.2.2; the empty-token error points at the org
  secret, not a repo-level `gh secret set`.
- **Call made without the owner:** no other fleet repo's client-mode.yml uses the
  `lailarallc/` URL yet (all ~20 still say `MsShawnP/`), so there was no org pattern to
  copy; kept their exact line and changed only the owner. Reversible.

### 2026-12-12 — Container runs as non-root, base image pinned by digest
- **Decision:** on branch `claude/container-hardening-2026-12-12` (feeds the Fly deploy,
  so not on the improve branch): `FROM python:3.11-slim@sha256:70328419…` (the tag's
  multi-arch index digest, read from the Docker Hub registry and the Hub tag API on
  2026-12-12, both agreeing) and `USER appuser` (uid 10001, Decompose's pattern).
- **Calls made without the owner:** pinned the index digest, not the amd64 manifest, so
  the pin stays valid if Fly builds on another arch. Not built locally (docker broken on
  this machine); the first deploy is the build check. Reversible.
- **Do not:** add a step that writes under `/app` at runtime without a `chown`; the
  process no longer owns it. Refresh the digest deliberately, not via a floating tag.

---

## Visualization

[Chart conventions inherited from Spin Rate / Void Finder shared template.
Log per-project chart decisions here as they're made.]

### 2026-07-27 — Cohort triangle retention is quarter-grain, distinct from the headline repeat rate
- **Why:** The Cohort Retention triangle measures "share of the cohort that bought again in
  a later *quarter*" — quarter-grain, no maturity cutoff, and *independent of the
  repeat-window slider*. The headline / verdict / depth measure "repeat within W weeks,
  mature triers only." The two answer different questions and will NOT match (e.g. sticky
  item's 51% headline vs its per-quarter triangle cells). A data/math review flagged that
  nothing on-screen reconciled them, so an in-app italic caption now states the difference.
- **Scope:** `app/views/cohort.py` (triangle), `app/trial_repeat.cohort_retention`.
- **Do not:** "fix" the triangle to respond to the repeat-window slider or to match the
  headline repeat rate — that is not a bug. The divergence is intentional and captioned.

### 2026-07-27 — Follow LAILARA_DESIGN_SYSTEM.md; local deviations fixed, type scale is series-level
- **Why:** A design-system audit (measured live computed styles) confirmed high conformance.
  Fixed three Leaky-Bucket-local deviations: secondary text → London-35 (`#595959`, was
  London-40 `#666`); purpose hero → 28px (DS benchmark-value step); retention heatmap light
  anchor → HK-85 `#b5e4d8` (DS reserves step 95 for surface fills, never data — added an
  `HK_85` token to constants.py since lailara-palette doesn't export it). The remaining
  type-scale drift lives in the shared template + vendored lailara-frame, so it was
  reconciled series-wide (commit `1c79467`, lailara-frame v1.2.0), not patched here alone.
- **Scope:** `assets/style.css`, `app/constants.py`, and (series) `assets/lailara-frame.css`.
- **Do not:** hard-code serif sizes inline (use the `.ll-*` type-scale classes from
  lailara-frame v1.2.0); use step-95 family fills as chart data; reintroduce London-40 for
  text. The canonical DS file is at `reference/lailara-design-system/` (global CLAUDE.md's
  path is stale).

---

## Output Formats

[Decisions about deliverable formats, structure, organization]

---

## Writing & Voice

[Voice/terminology decisions specific to this project — logged as made.]

---

## Reversed / Superseded

When a decision is overturned:
1. Strike through the original entry above (don't delete)
2. Add a new entry below with the replacement decision
3. Note the link in both directions
