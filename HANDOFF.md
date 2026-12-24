# trial-vs-repeat (Leaky Bucket) — Handoff Log

Session-by-session state. Updated by /log mid-session and /wrap at
session end.

For durable choices, see DECISIONS.md.
For the current work arc, see PLAN.md.
For things that didn't work, see FAILURES.md.

---

## 2026-12-12 (NEEDS-YOU batch): owner rulings applied

- 2026-12-12 #12: k is ~164.07 (pyproject); DECISIONS 07-28 and PLAN "Panel vendoring
  divergence" no longer say ~166.5. Docs only, no figure moves (tool does not apply k).
- 2026-12-12 #13: trade-burn $ figure stays; DECISIONS 07-28 "no dollar figure" premise
  marked superseded, pointing at c978adc (07-30). Docs only, no figure moves.
- 2026-12-12 #19: client-mode.yml installs lailara_engagement from
  `lailarallc/lailara-engagement` @ v0.2.2 with the org secret; comment/step name fixed.
- 2026-12-12 #67: removed the PLAN Slice 0 item pointing at archived
  `online-retail-analysis`, and (after code review) the same pointer in CLAUDE.md
  "Building and proposing".
- 2026-12-12 #24: container runs as non-root `appuser` and `python:3.11-slim` is pinned
  by digest, on its own branch `claude/container-hardening-2026-12-12` (worktree
  `trial-vs-repeat-container-hardening-2026-12-12`; feeds the Fly deploy). Not built
  locally (docker broken); owner merges, first deploy is the build check.

---

## 2026-12-11 (/improve batch): numpy deprecation fix, docs brought current

**Started from:** origin/main `38d2919`. PR #2 from the 12-07 entry has merged; the
`trial-vs-repeat-pb-375` worktree is gone. Review was overdue since 2026-10-27.

**Branch:** `claude/improve-2026-12-11`, worktree
`C:\Users\mssha\projects\published\trial-vs-repeat-improve-2026-12-11`. Local commits
only: not pushed, not merged. A push to main deploys to Fly, so the owner merges.

**Did:**
- `_window` and `client_mode.compute_trial_repeat` build the window as
  `pd.Timedelta(N, unit="W")`. The `weeks=` form warns under pandas 2.3 + numpy >=2.5
  (65 warnings per run) and numpy says it will error. Two regression tests, both
  verified red on the old form.
- `buyer_flow` docstring no longer claims the tool shows no dollar figure.
- ruff E702 x3 in `client_mode.py`.
- gitleaks: history (61 commits) and tree clean.
- ce-code-review (report-only, 6 reviewers): 0 P0-P2; 1 P3 kept after the gate (client
  mode had no warning guard) and fixed; the rest P3 advisory at anchor 25-50.

**State:** drift gate clean; golden 1 pass; client-mode 10 pass; full suite 63 pass,
0 warnings; ruff clean on app/tests/client_mode/wsgi/scripts.

**Catch-up (not logged here before):** 2026-07-28 to 11-05 landed panel-basis labels,
trade-burn dollarization (07-30), Fly auto-deploy on push (07-30), vendored canon +
drift gate (08-01, refreshed 10-01), client mode + CI (08-05 to 08-10), frame v1.5.x
fonts (08-26), OG card (09-05), gitleaks pre-commit (09-23), scale-to-zero (11-05).
See `git log`.

**Needs you:**
1. Merge `claude/improve-2026-12-11` (deploys to Fly on push). Until then the live
   image will break when numpy turns the deprecation into an error.
(Items 2-5: DONE 2026-12-12 as #13, #24, #19, #12; see the entry above.)
2. Ruling: DECISIONS 2026-07-28 says the tool shows no dollar figure; the verdict has
   shown an in-panel trade-burn dollar since 07-30. Keep it as is, or re-rule.
3. Container hardening (non-root user, pin `python:3.11-slim` by digest), deferred
   since 07-27. Changes the production image.
4. `client-mode.yml` installs `lailara_engagement` from `MsShawnP/lailara-engagement`
   (pre-org owner) via the token URL; its comment says v0.2.1 but it pins v0.2.2. CI
   passes; credential path left unchanged.
5. k is cited as ~166.5 in DECISIONS (07-28) and PLAN "Panel vendoring divergence",
   ~164.07 in pyproject.toml. History text not edited; confirm which stands.

**Next:** owner merges; next review 2027-01-08.

---

## 2026-12-07 16:47 (wrap): Prompt B wording and display fixes

**Started from:** Prompt B, job 5: the cohort chart title overlapped the axis at 375px.

**Did:** PR #2 (`pb/narrow-375`). Title on two lines, pinned top, top margin 72 to 136px. Found `FONT_SANS` had an unquoted `Source Sans 3`; a family name ending in a digit is invalid CSS, so every chart fell back to Open Sans and the y-axis title landed on the tick labels. Quoted it (owner accepted). Heatmap keeps a 760px minimum in a scroll wrapper (overlapping cell-label pairs at 375: 130 to 0); y-axis title standoff 16.

**State:** PR #2 open, not merged; pytest 61 pass; CI client-mode, drift x2, golden pass.

**Next:** Owner merges PR #2. Remove worktree `trial-vs-repeat-pb-375` after merge.

## 2026-07-27 16:30 — Session wrap

**Started from:** Shipped + live; Shawn ran `/improve` (concerns: 30-second exec
comprehension; is the code good).

**Did:** Added a purpose hero + named the verdict; two independent reviews (both clean);
ran ui-review + a Lailara design-system audit and fixed the local deviations; a spawned
task reconciled the display type scale; **deployed to Fly and verified live**. Detail in
the three dated sub-entries below.

**State:** All work LIVE at https://leakybucket.lailarallc.com (/health 200). 48 tests
green, ruff clean, working tree clean, HEAD `bfce9fe` → then this wrap commit.

**Next:** (optional) fix the stale DS path in global CLAUDE.md; deferred security container
nits + data-review findings 3/4; the ui-review `.venv` task may have landed in its own repo.

---

## 2026-07-27 — /improve pass: exec 30-second comprehension + independent review

**Started from:** LIVE, stable. Shawn ran `/improve`. Two concerns: (1) can a CEO/CFO
grasp the tool's purpose and read in 30 seconds; (2) is the Claude-authored code actually
good / best-practice.

**Log brought current:** 8 polish commits landed after the 2026-07-06 wrap and were never
logged here — README, MIT license, repo cleanup, ag-grid stripe, retention-scale/border
fixes, .gitattributes (CRLF), genuine 700/600 fonts (bold had been a byte-copy of 400),
a11y `html lang`. Working tree was clean at session start.

**Did (all verified in browser at 1440px + 375px, no console errors):**
- **Purpose block (30s fix):** new hero line as the *first* content on the page, above the
  tabs — "Of the households that tried this brand, how many came back?" + a stakes subline.
  Previously the first things a cold exec read were a date and a synthetic-data disclaimer;
  the actual purpose was buried in the footer + collapsed "Why this matters". `layout.py`
  `_build_page_intro()` + `.page-intro*` CSS (responsive: 30px desktop / 24px mobile).
- **Named the winner:** verdict headline was "One of these launches is a brand. The other
  is a promotion." → now "The Snack Bites launch is a promotion. The Pantry Staples launch
  is a real brand." Added a `line_name` column to `trial_repeat.item_verdict` (human
  product-line name, not the SKU) and rewrote `verdict._headline_children` to name items.
  +1 regression test (`test_headline_names_the_promotion_and_the_brand`).
- **Independent review (2 background agents):**
  - *Security:* **clean** — no secrets, no injection, no XSS, safe prod config. Only two
    LOW container nits (gunicorn runs as root; base image floating tag).
  - *Data/math:* **"Trustworthy for exec-facing numbers"** — maturity-cutoff/right-censoring
    correct, centralized, consistently applied; both `tx.merge(mature…)` joins are
    cardinality-safe (many-to-one); denominators correct. No calc/join/off-by-one errors.
- **Review fixes folded in (copy only, no math):**
  - *Finding 1:* the Cohort Retention triangle uses a different "repeat" definition than the
    headline (quarter-grain, window-independent). Added an italic reconciliation note under
    the triangle so a CFO doesn't think the 51% headline and the triangle should match.
  - *Finding 2:* added a caption on the depth chart clarifying depth = distinct purchase
    occasions (shopping trips), so "2×" isn't misread.

**State:** 48 app tests green (was 47), ruff clean, working tree has the above changes
(uncommitted at time of writing → committed this session). Dev-server verified. NOT yet
redeployed to Fly.

**Deferred (not done — Shawn's call):** security container nits (non-root user, pin base
image by digest); data-review findings 3 (cosmetic: trial_reach shown next to n_mature —
harmless with current data) and 4 (nit: heatmap formats NaN before masking). None block.
**Redeploy** to pick up these UI changes when ready.

### Same session — UI review + Lailara design-system audit

**UI review (ui-review-skill):** scaffolded `review.yaml` (points at the dev server), ran it.
DOM checks 8/8 PASS. The FAILs/warnings were all noise: content hits were 100% inside
`.venv` third-party libs (the tool can't skip dot-dirs / recursive globs — flagged as a
task), and the "overflow" FAILs are benign (sub-pixel text descenders + Plotly
`cliponaxis=False` SVG labels; page does not horizontally scroll). `screenshots/` gitignored.

**Design-system audit** (measured live computed styles vs LAILARA_DESIGN_SYSTEM.md at
C:\Users\mssha\projects\reference\lailara-design-system\). Note the DS path in CLAUDE.md is
stale — it's under `lailara-design-system/`, not the project reference root. **High
conformance:** warm canvas #f5f3ee, 1200px centered container, 2px radius, perfect
serif/sans boundary, palette-token colors (no ad-hoc hex), chart rules all pass.
**Fixed (Leaky-Bucket-local):**
- Six secondary-text colors were falling back to London-40 `#666` (undefined `--ll-reference`
  alias) → now `var(--ll-london-35, #595959)`, the DS secondary-text color (also better
  contrast).
- Purpose hero 30px → **28px** (DS benchmark-value step; was off-scale).
- Retention heatmap light anchor `#e4f5f0` (HK-95, DS: step-95 is surface-only) → **HK-85**
  `#b5e4d8`, the lightest usable data stop, via a new `HK_85` token in constants.py.
**Flagged as a separate task (series-level, not this tool):** the type-scale drift — view
titles 26px (DS 22), stat numbers 30px (DS 28), verdict headline 40px (off-scale), wordmark
22px (DS 26) — all inherited from the shared Decompose/Spin Rate template + vendored
lailara-frame. Fixing here alone would desync the 5-tool series.

**State:** 48 tests green, ruff clean. DS fixes verified in-browser (28px hero, #595959 text,
heatmap anchor swapped, no overflow).

### Same session — DEPLOYED

The spawned type-scale task (task_6e807fd7) committed `1c79467` (view-title 22px, verdict
64px, metric 28px, wordmark 26px, lailara-frame v1.2.0, loading-brand 26px — typography
only, no data/logic). Waited for it per Shawn, verified clean HEAD + 48 tests green, then
**`flyctl deploy`** — machine started, health checks passed, DNS verified (image 106 MB).
**Verified live at https://leakybucket.lailarallc.com:** /health 200; purpose hero, named
verdict (64px, callback-rendered), cohort + depth captions, 26px wordmark all present; no
overflow. All of today's work (comprehension pass, review fixes, DS fixes, type-scale
reconciliation) is now LIVE. HEAD = 1c79467.

**Open (Shawn's call):** stale DS path in global CLAUDE.md (offered to fix); deferred
security container nits + data-review findings 3/4. The ui-review `.venv` task
(task_aa9f3752) is still running in its own session (different repo).

---

## 2026-07-06 — Project initialized

**Started from:** New project setup (`/new-project`). Tool #4 of 5 in the
Cinderhaven penetration series — the final project.

**Did:** Created repo scaffold — CLAUDE.md, PLAN.md, HANDOFF.md,
DECISIONS.md, FAILURES.md, README.md, .gitignore, src/ and tests/ with
their CLAUDE.md conventions. Tier: Heavy. Stack: Python 3.11 / Dash 3.x /
Plotly 6.0. Private GitHub repo. Resolved naming: keeping folder name
`trial-vs-repeat`; product/branding name is "Leaky Bucket" with intended
subdomain `leakybucket.lailarallc.com` (confirm before deploy).

**State:** Foundation in place. PLAN.md is a stub awaiting `/clarify`.

**Next:** Run `/clarify` to scope the first arc. Then `/office-hours`
(Heavy tier) to stress-test the concept before building.

---

## 2026-07-06 — Un-parked: #3 Decompose shipped

**Started from:** Post-/clarify parked state (blocked on #3).

**Did:** Confirmed #3 Decompose is fully shipped (built, code-review passed
2026-07-06, custom domain set up). Verified the shared
`cinderhaven_household_panel` now carries everything #4 needs: burn-in (4q
2023 + 8q analysis 2024-25), both launch seeds computed via `LAUNCH_ITEMS`
(`CHP-SB-010` leaky / `CHP-PS-010` sticky, gated by `test_seeded_stories.py`),
deterministic seed-lock. Un-parked PLAN.md, updated memory.

**State:** #4 un-blocked and ready to build at Slice 0. No app code written yet.

**Next:** Decide whether to start the build (Slice 0: install/verify panel,
read carried-in memory, vendor Spin Rate chrome, pull UCI cohort machinery)
or run `/office-hours` first to stress-test the concept.

---

## 2026-07-06 — Session wrap: Leaky Bucket built, reviewed, LIVE

**Started from:** Empty folder + brainstorm. Scaffold → /clarify → build.

**Did:** Scaffolded the project; /clarify parked it (blocked on #3), then un-parked when
#3 shipped; built Slices 0–4 (foundation, trial/repeat math, charts+3 views, exec shell,
deploy); deployed live to leakybucket.lailarallc.com; ran a 5-agent review and resolved
every finding (+25 tests); wrote work-card + blog drafts.

**State:** LIVE at https://leakybucket.lailarallc.com serving the reviewed build. 47 app +
49 panel = 96 tests green, ruff clean. Private repo, all on main. No code outstanding.
**All five Cinderhaven penetration tools are now live.**

**Next:** Copy pass on docs/launch/ (blog + work-card); `/publish` to flip repo public;
place work-card on lailarallc.com/work; optional `/ce:compound`.

---

## 2026-07-06 — Slice 4b: 5-agent code review, all findings resolved

**Ran the multi-agent review** (correctness, kieran-python, maintainability, testing,
project-standards). Drove every real finding to resolution:

**Real bugs fixed:**
- **Empty-slice false "Promotion" verdict** (correctness): a Product line / Retailer
  filter that excluded a launch item made it read as a decisive "Promotion" with 0
  triers, and the headline said "Neither launch kept its triers." Added a distinct
  **"No data"** verdict state (item_verdict) + handled it in headline, cards, scatter,
  and a data-derived cutoff note.
- **cohort._build_triangle KeyError on empty frame** (testing): `drop_duplicates`
  before the len-guards crashed on an empty cohort slice. Added `_empty_figure` guard.

**Quality/standards fixed:** metric-card tooltips (exec rule); bold flow + trial-curve
value labels; flow y-axis "Households (per quarter)" + explicit non-duplicate dtick;
`#e6e4dd` → `GRIDLINE` token (3 spots); deleted dead code (get_metrics, launch_items,
count_yaxis→nice_dtick, fmt_signed_number, VERDICT_MIXED, REPEAT_COLOR, ALL_QUARTERS);
extracted `_mature_triers` (one maturity definition); derived the verdict cutoff note
from data; typed all filter params `str | None`; stable sort in `_first_purchase`.

**Tests added (+25):** No-data verdict regression, empty-slice safety for every math
fn + every figure builder (incl. the cohort crash), buyer_flow accounting identities +
panel mirror, parse_filter_state + scope_sku, product_line/retailer filter path,
figure builders exercised, exec-content contract (headline/why/glossary/synthetic),
filter tooltips; tightened launch-story assertions (bounded both sides + pinned trier
counts 1234/428). **47 app + 49 panel = 96 green, ruff clean.**

**Verified in browser:** all 5 charts paint, cards carry tooltips, no JS errors.

**Next:** redeploy the fixed code; `/publish` when Shawn's ready; her copy pass on drafts.

---

## 2026-07-06 — Slice 4a: DEPLOYED and LIVE

**Deployed and LIVE at https://leakybucket.lailarallc.com** (HTTPS, Let's Encrypt cert
Issued/verified). Also `trial-vs-repeat.fly.dev` (1 machine, iad, shared-cpu-1x,
1024mb, image 106 MB). `/health` → `200 {"status":"ok"}`; production `_dash-layout`
has all chart targets + synthetic disclosure. Deploy-first was Shawn's call.

**Custom domain via Cloudflare API** (token at `~/.config/lailara/cloudflare-dns-token`,
zone 53d54c95…, see [[cloudflare-dns-token]]). Created two DNS-only CNAMEs:
`leakybucket → 12kxz62.trial-vs-repeat.fly.dev` and
`_acme-challenge.leakybucket → leakybucket.lailarallc.com.12kxz62.flydns.net`. Cert
validated in ~15s.

**Remaining Slice 4:** multi-agent code review (Shawn: review AFTER deploy) + drive
findings to resolution; work-page card + blog draft (docs/launch/); `/publish` when ready.

---

## 2026-07-06 — Slices 2 & 3 built (charts, views, exec shell) — app runs

**Did:**
- **charts.py** — reused Decompose's Economist template; added `pct_yaxis` /
  `count_yaxis` helpers (round, non-duplicate ticks).
- **components.py** — view heading, stat cards (metric-card DOM), why-this-matters,
  and a trial/repeat glossary.
- **filters.py** — Leaky Bucket's filter bar: Scope (whole brand / launch item),
  Repeat window (8/12/26/52w), Product line, Retailer; shared filter-state contract.
- **Three views:** `verdict.py` (default tab — headline + two-launch stat cards +
  trial-reach-vs-repeat scatter with brand line), `cohort.py` (retention triangle
  heatmap + depth-of-repeat bars), `flow.py` (leaky-bucket in/out/net + cumulative
  trial curve).
- **layout.py** — frame, 3 tabs, filter bar, pre-rendered panels, tab-visibility
  callback. Loading overlay watches `#verdict-chart`.
- Vendored self-hosted fonts; dev server `threaded=True`.

**Verified in-browser** (dev server): default tab renders with correct numbers
(leaky CHP-SB-010 → 14.3% Promotion / 24.7% reach; sticky CHP-PS-010 → 51.4% Brand /
8.6% reach at 52w). All 5 charts paint (verdict scatter, cohort heatmap, depth, flow,
trial curve). No JS errors. Deployed-UI gate: 1200px centered container, no horizontal
overflow at 1440px or 375px, filter bar wraps on mobile, charts fit on fresh mobile load.

**Tests:** +3 layout/tab-regression tests → **22 app tests + 49 vendored panel = 71 green.**

**Note:** the preview *screenshot* tool times out on this Plotly-heavy page (tool quirk,
not the app — verified via accessibility snapshot + preview_inspect/eval instead).

**State:** App builds, runs, and renders correctly end to end. Not yet: `/ce:compound`
+ code review, deploy, work card, blog (Slice 4).

**Next:** Slice 4 — review, deploy to leakybucket.lailarallc.com (confirm subdomain),
work-page card, blog draft.

---

## 2026-07-06 — Slices 0 & 1 built (foundation + metric core)

**Did:**
- **Slice 0 (foundation):** vendored the three shared packages (lailara-palette,
  cinderhaven-store-universe, cinderhaven-household-panel) from Decompose into
  `packages/`; created app factory + branded loading overlay, constants (palette
  tokens + trial/repeat vocabulary), `panel_data.py` data seam (warm cache, no DB),
  Dockerfile/fly.toml/wsgi mirroring Decompose. Smoke-tested: panel warms (5000 hh,
  4 burn-in + 8 analysis q, 53.8k tx), both stories reproduce.
- **Slice 1 (metric core):** `app/trial_repeat.py` — first-ever-purchase trial curve,
  repeat rate within N weeks WITH maturity cutoff (right-censoring), cohort retention
  triangle, depth of repeat, per-item promotion/brand verdict. Wired through
  `panel_data`. 19 new tests + 49 vendored-panel tests = **68 green**.

**Repeat-window probe (grounds the 52w default decision):** measured repeat vs window
on the two launch items —
| window | leaky | sticky |
|--------|-------|--------|
| 8w  | 1.6%  | 4.7%  |
| 12w | 3.5%  | 10.3% |
| 26w | 9.4%  | 35.3% |
| 52w | 14.3% | 51.4% |
| ever| 16.2% | 55.1% |
The brief's 8/12w default would show near-zero repeat; the "15%/45%" story needs ~52w.
Defaulted to 52w, window still a parameter. See DECISIONS.md. **Flag for Shawn:** if
she wants the brief's 8/12 default, it's a one-constant change.

**State:** app boots as far as imports (layout.py not built yet — that's Slice 3).
Tests green. Not deployed.

**Next:** Slice 2 — charts.py + the four views (cohort triangle, trial/repeat curves,
leaky-bucket flow, promotion-or-brand verdict + two-launch side-by-side).

---

## Build brainstorm (seed for /clarify)

**Business question:** "Of the people who tried us, how many came back —
and is our penetration growth real adoption or just expensive sampling?"
Penetration can rise every quarter while the business dies: if new buyers
pour in and almost none repeat, growth is a treadmill that collapses when
acquisition spend stops. Repeat rate is the difference between a brand and
a promotion.

**Architecture (locked):** import the same deterministic, seed-locked
`cinderhaven_household_panel` package #3 built; build/cache in memory at
startup. NO database, no cinderhaven-db, no DATABASE_URL. Health check =
liveness only. Keeps Leaky Bucket off the cinderhaven-db fragility surface.

**Panel dependency (should already be in from #3):** a burn-in period
before the analysis window (to identify first-ever purchases / trial), and
two seeded launch stories — one big-trial / ~15% repeat (doomed launch),
one modest-trial / 45%+ repeat (quiet winner). If missing, that's a #3
change, not a #4 hack.

**Core metrics:** trial rate (cumulative first-ever-buyer curve); repeat
rate (% of triers who buy again within N weeks); repeat purchase
frequency; buyer cohort retention curves (cohorted by first-purchase
period); depth of repeat (1x / 2x / 3x+); bucket flow (new in, lapsed out,
net per period).

**Outputs:** cohort retention heatmap/triangle (reuse UCI Report 1 cohort
machinery from `online-retail-analysis`); trial & repeat curves per item
(launch vs established handled differently); leaky-bucket flow chart
(buyers in vs out per period, net line); "Promotion or brand?" verdict per
item (trial-heavy/repeat-light flagged).

**The statistical trap — right-censoring:** recent cohorts haven't had
time to repeat. Cohort triangle handles it visually; any summary repeat
number needs a maturity cutoff (only fully-matured cohorts). Repeat window
is a parameter (8/12 weeks). State the cutoff in-app. Credibility
make-or-break.

**Cinderhaven angle:** the two contrasting launches side by side — doomed
high-trial/low-repeat next to the quiet modest-trial/high-repeat winner —
is the whole story.

**Stack:** Spin Rate's look, Door Math's data pattern. Dash 3.x / Plotly
6.0 / Python 3.11; dash-ag-grid + clientside JS callbacks; Gunicorn +
Docker + Fly.io (shared-cpu-1x, iad).

**Lessons to apply from day one:** read own memory first (infra, Spin
Rate / Void Finder / Decompose HANDOFF+FAILURES, chart-config + design
notes) and report what's carried in. Charts: no clipping, correct/
non-duplicate currency ticks, bottom legends, bold data labels, verify
each. Tabs: distinct content + regression test on tab-content callback.
Tables: never truncate key ID column, tooltips on computed columns. Design:
apply LAILARA_DESIGN_SYSTEM.md, reuse Spin Rate tokens/chrome. Exec:
headline number, timeframe labels, tooltips, why-this-matters panel,
glossary, synthetic-data disclosure.

**Process:** /ce:compound + multi-agent code review before done; drive
findings to resolution; HANDOFF + FAILURES + memory; tests green
(including maturity-cutoff / right-censoring + trial/repeat math).

**Deliverables:** Leaky Bucket app on Spin Rate stack, in-process panel,
deployed to `leakybucket.lailarallc.com`; Work-page card in Door Math /
Spin Rate / Void Finder format; blog post draft pairing with the Decompose
reveal ("penetration up ≠ growth"). Confirm name/subdomain with Shawn.

**Build-order note:** build only AFTER Decompose's shared panel is built,
seed-locked, tests green (with burn-in + two launch seeds). #4 is then pure
reuse — largely the UCI cohort approach pointed at the existing panel — the
cheapest build in the series and the last one.

---

## 2026-12-12 17:35

**What changed:** Cohort heatmap fits its container at every width (PR #5, merged 7183329): per-cohort list below a 760px container, all 144 cells.

**Why:** Owner rulings 2026-12-11 and 2026-12-12: a chart never scrolls sideways at any width; the design-system rule now says so (lailara-design-system#2, merged d595d8c).

**State:** Live on Fly v26; live check passed at 375, 700 and 1440 on all tabs. PR #7 (ruling 4: cut-off labels and titles below a 520px container) is open, CI green, not merged.

**Next:** Shawn reviews PR #7 and rules whether touching cumulative-trial point labels at 375 count under ruling 4.

---

## 2026-12-20 10:44

**What changed:** Fly deploys wait for the full test suite, and setup-flyctl is pinned to 1.6

**Why:** A failing test could still reach the live app, and the deploy tool was an unpinned master (NEEDS-YOU #144).

**State:** Workflow files only; no app code or figure changed. The suite runs on this PR and again before every deploy.

**Next:** Nothing open from this change.

---

## 2026-12-21 12:30

**What changed:** `permissions: contents: read` in every workflow that lacked it.

**Why:** OPEN-ITEMS #75. The code scan asks each workflow to say how little access its token needs.

**State:** Workflow files only; no app code or figure changed.

**Next:** Nothing open from this change.

---

## 2026-12-23 23:07

**What changed:** Dark card background is the dark forest #12231d.

**Why:** The design system moved the dark card to the dark forest on 2026-12-23.

**State:** `packages/lailara-palette/lailara_palette/__init__.py` changed; 118 tests pass. The vendored `assets/lailara-frame.css` still has #1a1a1a. Not deployed or released ([skip ci]).

**Next:** Re-vendor the frame CSS so its card background matches.

---

## 2026-12-24 10:42

**What changed:** Voice v3 replaces the Economist style bullet.

**Why:** Shawn approved voice v3 on 2026-12-23; it replaces the Economist voice.

**State:** `CLAUDE.md` only; no code or figure changed. The repo's own rule stays in the bullet.

**Next:** Nothing open from this change.

---
