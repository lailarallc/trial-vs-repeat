"""Figure-builder gates — the view builders contain real logic (pivots, sign flips,
np.vectorize over NaN, .max() fallbacks) that registration tests don't exercise. These
run each builder on real AND empty data so a registered-but-broken chart can't ship."""

import plotly.graph_objects as go

from app import panel_data
from app.constants import BRAND_REPEAT_THRESHOLD as TH
from app.views import cohort, flow, verdict

NONE = "__no_such_retailer__"


# ── Builders produce valid figures on real data, with correct structure ─
def test_verdict_scatter_plots_two_items():
    vf = panel_data.item_verdict(52, TH)
    fig = verdict._build_scatter(vf)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 2  # one marker trace per launch item


def test_cohort_triangle_offset_zero_is_full_retention():
    ret = panel_data.cohort_retention(sku="CHP-SB-010")
    fig = cohort._build_triangle(ret)
    assert isinstance(fig, go.Figure) and len(fig.data) == 1
    # The heatmap's first column (offset 0) must be all 1.0 (ignoring NaN padding).
    z0 = [row[0] for row in fig.data[0].z]
    assert all(v == 1.0 for v in z0 if v is not None)


def test_flow_chart_has_bars_plus_net_line_and_lapsed_below_zero():
    fig = flow._build_flow(panel_data.get_flow())
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 4  # retained, new, lapsed bars + net line
    lapsed = next(t for t in fig.data if t.name == "Lapsed (out)")
    assert all(v <= 0 for v in lapsed.y)  # churn drawn below zero


def test_trial_curve_is_monotonic_in_the_figure():
    fig = flow._build_trial_curve(panel_data.trial_curve())
    ys = list(fig.data[0].y)
    assert ys == sorted(ys)  # cumulative, non-decreasing


def test_depth_chart_three_buckets():
    fig = cohort._build_depth(panel_data.depth_of_repeat(52, sku="CHP-PS-010"), 52)
    assert isinstance(fig, go.Figure)
    assert len(fig.data[0].x) == 3  # 1x / 2x / 3x+


# ── The verdict headline names each launch in plain product terms ─
def test_headline_names_the_promotion_and_the_brand():
    # The default (whole-brand) view must name which launch is which — in product-line
    # terms, not the internal SKU — so a CFO reads the verdict at a glance.
    vf = panel_data.item_verdict(52, TH)
    lead = verdict._headline_children(vf, 52)[0].children
    assert "Snack Bites" in lead and "promotion" in lead      # the leaky launch
    assert "Pantry Staples" in lead and "brand" in lead       # the sticky launch
    assert "CHP-" not in lead                                  # no raw SKU codes in the headline


# ── Every builder survives an empty slice (the cohort KeyError regression) ─
def test_all_builders_survive_empty_slice():
    vf = panel_data.item_verdict(52, TH, product_line="AS")  # excludes both items
    assert isinstance(verdict._build_scatter(vf), go.Figure)  # no points, no crash

    ret = panel_data.cohort_retention(retailer_id=NONE)       # empty frame
    assert isinstance(cohort._build_triangle(ret), go.Figure)  # was a KeyError before the fix

    assert isinstance(cohort._build_depth(panel_data.depth_of_repeat(52, retailer_id=NONE), 52), go.Figure)
    assert isinstance(flow._build_flow(panel_data.get_flow(retailer_id=NONE)), go.Figure)
    assert isinstance(flow._build_trial_curve(panel_data.trial_curve(retailer_id=NONE)), go.Figure)


def test_cohort_phone_list_carries_every_heatmap_cell():
    """At <=640px the heatmap is swapped for #cohort-list (chart rule): it must keep
    every retention cell and mark not-yet-elapsed quarters, never drop them."""
    from app import panel_data
    from app.constants import fmt_pct
    from app.views import cohort

    ret = panel_data.cohort_retention(None, None, None)
    blocks = cohort._build_cohort_list(ret)
    rows = [b for b in blocks if getattr(b, "className", "") == "cohort-list-row"]
    n_cohorts = ret["cohort_qi"].nunique()
    n_offsets = int(ret["offset"].max()) + 1
    assert len(rows) == n_cohorts
    values, empties = [], 0
    for r in rows:
        tiles = r.children[1].children
        assert len(tiles) == n_offsets
        for t in tiles:
            if "cohort-tile--empty" in t.className:
                empties += 1
            else:
                values.append(t.children[1].children)
    filled = ret.dropna(subset=["retention"])
    assert len(values) == len(filled)
    assert sorted(values) == sorted(fmt_pct(v, 0) for v in filled["retention"])
    assert empties == n_cohorts * n_offsets - len(filled)


def test_cohort_phone_tiles_use_the_heatmap_colorscale():
    from app.constants import CANVAS, HK_35, HK_85
    from app.views import cohort

    assert cohort._retention_color(0).lower() == CANVAS.lower()
    assert cohort._retention_color(0.15).lower() == HK_85.lower()
    assert cohort._retention_color(1).lower() == HK_35.lower()


# ── Narrow versions (owner ruling 2026-12-12: a cut-off title or label fails) ─
def test_verdict_narrow_version_keeps_every_point_with_two_line_labels():
    vf = panel_data.item_verdict(52, TH)
    wide, narrow = verdict._build_scatter(vf), verdict._build_scatter(vf, narrow=True)
    assert len(wide.data) == len(narrow.data)
    for w, n in zip(wide.data, narrow.data):
        assert list(w.x) == list(n.x) and list(w.y) == list(n.y)
        assert "<br>" not in w.text[0] and "<br>" in n.text[0]
        # Same words, only the line break differs.
        assert n.text[0].replace("</b><br>  <b>", " ") == w.text[0]


def test_trial_curve_narrow_version_wraps_title_and_keeps_data():
    curve = panel_data.trial_curve()
    wide, narrow = flow._build_trial_curve(curve), flow._build_trial_curve(curve, narrow=True)
    assert list(wide.data[0].y) == list(narrow.data[0].y)
    assert "<br>" not in wide.layout.title.text and "<br>" in narrow.layout.title.text
    assert narrow.layout.margin.t > wide.layout.margin.t


def test_depth_chart_narrow_version_wraps_title_and_keeps_data():
    depth = panel_data.depth_of_repeat(52)
    wide, narrow = cohort._build_depth(depth, 52), cohort._build_depth(depth, 52, narrow=True)
    assert list(wide.data[0].y) == list(narrow.data[0].y)
    assert "<br>" in narrow.layout.title.text and "<br>" not in wide.layout.title.text


def test_trial_curve_narrow_labels_alternate_above_and_below():
    curve = panel_data.trial_curve()
    narrow = flow._build_trial_curve(curve, narrow=True)
    pos = list(narrow.data[0].textposition)
    assert len(pos) == len(narrow.data[0].y)  # every point still labelled
    assert all(a != b for a, b in zip(pos, pos[1:]))  # neighbours on opposite sides
    assert all(p.endswith("center") for p in pos)  # still centred on its own point
    assert [t.strip() for t in narrow.data[0].text] == list(flow._build_trial_curve(curve).data[0].text)
    assert flow._build_trial_curve(curve).data[0].textposition == "top center"
