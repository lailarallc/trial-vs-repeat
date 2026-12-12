# trial-vs-repeat (Leaky Bucket) — Current Work Plan

The current arc of work. Updated when the arc changes, not every
session. For session-by-session state, see HANDOFF.md.

---

## ✅ SHIPPED — Leaky Bucket is LIVE (2026-07-06)

The build arc below is **complete**. Leaky Bucket is deployed, reviewed, and
live at **https://leakybucket.lailarallc.com** (Fly, HTTPS). 47 app + 49 panel
tests green, ruff clean, 5-agent review resolved. **All five Cinderhaven
penetration tools are now live** — the series is done.

**Only non-code follow-ups remain (Shawn's):** copy pass on `docs/launch/`
(blog + work-card); `/publish` to flip the repo public; place the work-card on
lailarallc.com/work; optional `/ce:compound`. No open engineering work.

See "Arc history" below for the completed build arc.

---

## Improvement arc — 2026-12-11 (overdue /improve batch)

**Goal:** Improvement pass: keep the repeat math computing on the next numpy
release, and bring stale docs back in line with the code.

**Why this arc, why now:** Scheduled review, overdue since 2026-10-27. No owner
interview (batch run); open items from HANDOFF/PLAN stood in as concerns. Audit
found one latent break: `pd.Timedelta(weeks=N)` emits numpy's "generic unit"
DeprecationWarning under pandas 2.3 + numpy >=2.5 (65 warnings per test run), and
numpy says it will become an error. Every repeat rate, maturity cutoff and trade
burn goes through that call, and CI/Docker install unpinned numpy.

**Tasks:**
- [x] Build the repeat window as `pd.Timedelta(N, unit="W")` in `app/trial_repeat._window`
      and `client_mode.compute_trial_repeat`; regression test on each path.
- [x] Correct the `buyer_flow` docstring (it said the tool shows no dollar figure).
- [x] Clear the three ruff E702 findings in `client_mode.py`.
- [x] Code review (ce-code-review, report-only) and fix confirmed findings.
- [x] Update PLAN / DECISIONS / HANDOFF / FAILURES.

**Out of scope:**
- Container hardening (non-root user, base image by digest): changes the production
  image; Docker is broken on this machine so it can't be verified. Owner call.
- Re-ruling the panel-dollar trade burn against DECISIONS 2026-07-28 (see Needs you
  in HANDOFF): first-order figure, owner call.
- Data-review finding 4 (heatmap formats NaN before masking): harmless nit, unchanged.
- Vendored package lint (E741 in `packages/cinderhaven-household-panel/tests`): vendored, not edited here.
- Merge/deploy: a push to main deploys to Fly. Owner merges.

**Definition of done:** CI commands pass (drift gate, golden, client-mode); full
suite passes with zero DeprecationWarnings; both new guards fail on the old
`weeks=` form; `ruff check app tests client_mode.py wsgi.py scripts` clean.
All met 2026-12-11 on `claude/improve-2026-12-11`.

---

## Goal (this session)

Produce a scoped, parked build plan for Leaky Bucket — and build nothing
until #3 locks the shared panel.

**Status:** ✅ Done. Scaffold complete, arc planned below, blocker recorded.

## Goal (the parked build arc)

Ship the Leaky Bucket app — a CEO/CFO analyzer that separates real
adoption from expensive sampling — on the Spin Rate stack, reading the
locked in-process panel, deployed to `leakybucket.lailarallc.com` (confirm
subdomain first).

## Why this arc, why now

It's the final tool in the 5-part penetration series and the integrity
check on Decompose: #3 says how many buyers, #4 says whether they stuck.
Parked now because the foundation (the shared panel) isn't locked — see
blocker above.

## Business question this arc answers

Of the people who tried us, how many came back — and is our penetration
growth real adoption or just expensive sampling?

## Tasks (parked build arc — do not start until un-park trigger is met)

Work in vertical slices — one output end-to-end before the next.
Visualizations get reviewed in their own slice, not deferred to polish.

**Slice 0 — prep / reuse setup**
- [ ] Read carried-in memory + report what's carried in: infra notes,
      Spin Rate / Void Finder / Decompose HANDOFF + FAILURES, chart-config
      + design notes.
- [ ] Confirm the locked panel exposes what #4 needs (burn-in, both launch
      seeds, deterministic figures); document the panel interface #4 relies on.
- [ ] Vendor/reuse Spin Rate's shared chart template, design tokens, and
      header/footer chrome. Apply LAILARA_DESIGN_SYSTEM.md. Don't rebuild.
- [ ] Pull in the UCI Report 1 cohort machinery (`online-retail-analysis`);
      don't re-derive it.

**Slice 1 — metric core (tested)**
- [ ] Trial rate (cumulative first-ever-buyer curve).
- [ ] Repeat rate (% of triers who buy again within window N).
- [ ] Maturity-cutoff / right-censoring logic: repeat window a parameter
      (8/12 wks); summary numbers count only fully-matured cohorts; cutoff
      stated in-app. **Tests required** — this is the credibility make-or-break.
- [ ] Repeat purchase frequency; depth of repeat (1x / 2x / 3x+).
- [ ] Bucket flow: new in / lapsed out / net per period.

**Slice 2 — the four outputs (each reviewed as its own slice)**
- [ ] Cohort retention heatmap/triangle (handles right-censoring visually).
- [ ] Trial & repeat curves per item (launch vs established handled differently).
- [ ] Leaky-bucket flow chart (buyers in vs out per period, net line).
- [ ] "Promotion or brand?" verdict per item (trial-heavy/repeat-light flagged).
- [ ] Cinderhaven demo: the two contrasting launches side by side.

**Slice 3 — exec shell + chrome**
- [ ] Headline number in plain CFO-proof language; every number labeled
      with its timeframe; tooltips on every metric + filter; "why this
      matters" panel; glossary; synthetic-data disclosure.
- [ ] Tabs render distinct content + regression test on the tab-content callback.
- [ ] Tables: never truncate key ID column; scores as %/High-Med-Low;
      tooltips on computed columns.
- [ ] Verify every chart: no label clipping (automargin); correct,
      non-duplicate, evenly-spaced currency ticks; bottom legends; bold
      data labels. Check at 1440px AND 375px.

**Slice 4 — ship**
- [ ] Gunicorn + Docker + Fly.io (shared-cpu-1x, iad). Health check =
      liveness only. Confirm name/subdomain with Shawn before deploy.
- [ ] `/ce:compound` + multi-agent code review; drive findings to resolution.
- [ ] Work-page card (Door Math / Spin Rate / Void Finder format).
- [ ] Blog post draft pairing with the Decompose reveal ("penetration up ≠ growth").
- [ ] HANDOFF + FAILURES + memory updated; tests green.

## Out of scope for this arc

- Anything requiring a database — architecture is in-process panel, no DB.
- Panel changes (burn-in, seeded launches) — those belong to #3 Decompose.
- Building against the current unlocked panel (rework risk — ruled out).

## Definition of done

**This session:** ✅ scaffold created, parked arc written, #3 dependency
recorded, no code touched.

**The build arc:** app deployed to its subdomain; the two-launch demo
reads clearly; maturity-cutoff logic tested and stated in-app; every chart
verified; Work card + blog draft done; review findings resolved; tests green.

---

## Arc history

When an arc completes, archive its goal, completion date, and outcome
here. Then start a new arc above.

### 2026-07-06 — Build & ship Leaky Bucket (trial vs repeat analyzer)
- Outcome: Built the full app on the Decompose template (in-process shared panel,
  no DB) — trial/repeat math with maturity cutoff, cohort triangle, leaky-bucket
  flow, promotion-or-brand verdict. Deployed live to leakybucket.lailarallc.com.
  5-agent code review resolved (2 real bugs: empty-slice false "Promotion",
  cohort empty-frame crash). 96 tests green, ruff clean. Final tool in the
  5-part penetration series — all five now live.
- Tag: v0.1-foundation (scaffold). Consider a v1.0 ship tag.
- Remaining (non-code, Shawn): copy pass on docs/launch/, /publish, work-card placement.

---

## Improvement history

Track when this project was reviewed and improved via /improve.

<!-- Entries are added by /improve — don't delete this section -->

### 2026-07-27 — Improvement pass
- **Trigger:** user-initiated (`/improve`). Concerns: (1) 30-second exec comprehension for
  a CEO/CFO; (2) confidence the Claude-authored code is good / best-practice.
- **What was reviewed:** all of `app/` (read every module), the live page top-to-bottom as
  a cold exec, tests + ruff, and two independent background reviews (security; data/math
  correctness).
- **What was fixed:** added a purpose hero line as the first content on the page (30s fix);
  named the promotion/brand in the verdict headline in product terms, not SKU (+`line_name`
  column, +1 regression test); added a caption reconciling the cohort triangle's
  quarter-grain retention with the windowed headline repeat rate (review finding 1); added a
  depth-chart "shopping trips" caption (finding 2). 48 tests green, ruff clean, verified at
  1440px + 375px.
- **Verdict on the code:** independent review confirmed it — security clean; math
  "trustworthy for exec-facing numbers" (maturity-cutoff logic correct/centralized, merges
  cardinality-safe, denominators right). No calculation bugs.
- **Also this session:** ran the ui-review-skill (scaffolded `review.yaml`; 8/8 DOM pass;
  FAILs were `.venv`/Plotly noise — tool bug flagged as a task); ran a Lailara design-system
  audit (high conformance; fixed London-35 text, 28px hero, HK-85 heatmap anchor; flagged the
  series type-scale drift, which a spawned task then reconciled in `1c79467`); **deployed to
  Fly and verified live** at leakybucket.lailarallc.com (/health 200).
- **Deferred:** security container hardening (non-root user, pin base image by digest);
  data-review findings 3 & 4 (cosmetic / NaN-format nit — harmless with current data); fix
  the stale DS path in global CLAUDE.md.
- **Next review:** 2026-10-27 (stable/shipped cadence — 90 days — unless it changes sooner).

### 2026-12-11 — Improvement pass
- **Trigger:** scheduled review (overdue since 2026-10-27), run by the /improve batch with no owner interview.
- **What was reviewed:** app/, client_mode.py, scripts/, tests, CI workflows, Dockerfile,
  workflow files, gitleaks over full history (61 commits, clean) and tree (clean), a
  hand security pass, a data pass on the trial/repeat/burn math, and ce-code-review
  (6 reviewers, report-only).
- **What was fixed:** repeat window built without the deprecated Timedelta keyword path
  (app + client mode, 2 regression tests); stale `buyer_flow` docstring; ruff E702 x3.
  Tests 61 -> 63 passed, warnings 65 -> 0.
- **Deferred:** container hardening; burn-vs-DECISIONS re-ruling; heatmap NaN nit; vendored
  lint. All listed in the arc's Out of scope.
- **Next review:** 2027-01-08 (active cadence, 4 weeks: commits landed 2026-12-07 to 12-10).

## Panel vendoring divergence (open)

`cinderhaven-household-panel` is vendored separately by this repo and by
Decompose, and the two copies have diverged. Decompose's `get_buyer_flow()`
ends by scaling `PROJECTED_FLOW_COLUMNS` by the brand projection factor
k (~166.5); this repo's copy has no `get_projection_factor` at all.

- This repo: `metrics.py` md5 `db5a405`, 104 lines, raw panel counts, int64.
- Decompose: `metrics.py` md5 `2c3037f`, 126 lines, projected, float64.

`buyer_flow()` here recomputes from `panel.get_transactions()` (always raw), so
running against the projected panel yields raw ints from this repo and
projected floats from the package — a 166x value difference, not a dtype nit.
`test_whole_brand_flow_mirrors_panel` is the only detector; it now fails with an
explicit provenance message instead of a dtype error.

Decision taken 2026-07-28: **pin to the unprojected panel.** It is what this
repo's `.venv` already resolves to, what the deployed site runs, and what the
pinned constants (176/1,234 triers, 14.26% repeat) assume. Verified passing
under pandas 2.3.3/numpy 1.26 and pandas 3.0.2/numpy 2.4 against this repo's
own copy.

Open, not urgent: the Flow tab therefore shows panel-scale household counts
while Decompose's shows brand-scale, and neither states which. Adopting the
projected panel is a feature decision on a working tool, not a bug fix.
