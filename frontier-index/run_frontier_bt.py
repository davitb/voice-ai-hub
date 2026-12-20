#!/usr/bin/env python3
"""The Voice AI Frontier Index: reproducible Equal-Weighted Bradley-Terry ratings.

Voice AI Newsletter (https://voice-ai-newsletter.krisp.ai)

Reads the open tracker CSVs in this repository (data/stt.csv, data/tts.csv,
data/s2s.csv) and computes, for Speech-to-Text (STT), Text-to-Speech (TTS) and
Speech-to-Speech (S2S):

  - one Equal-Weighted Bradley-Terry ELO per model across the independent boards,
  - 95% bootstrap confidence intervals and paired-bootstrap ties with #1,
  - price and latency Pareto frontiers,
  - the 3x3 Frontier card winners: Best Quality, Best Value, Fastest.

Writes frontier-index/results/{stt,tts,s2s}_bt_summary.csv and
frontier-index/results/frontier_index_latest.json.

Dependencies: numpy, pandas.
Usage (from the repository root):
    pip install -r frontier-index/requirements.txt
    python frontier-index/run_frontier_bt.py
Optional flags: --data-dir DIR  --out-dir DIR  --updated-at YYYY-MM-DD

Code: MIT (frontier-index/LICENSE-CODE). Data and results: CC BY 4.0 (LICENSE).
"""
import argparse
import itertools
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)

SCALE = 400.0 / np.log(10.0)   # Chatbot Arena ELO scale
LAM = 1e-6                     # L2 penalty on log-strengths
NBOOT = 1000                   # paired bootstrap resamples
SEED = 20261220                      # bootstrap random seed
MIN_COV = 3                    # main leaderboard: scored on at least 3 indexed boards
FIELD_AVG = 1000.0
DEFAULT_UPDATED_AT = "2026-12-20"

INDEX_URL = "https://voice-ai-newsletter.krisp.ai/"
REPO_URL = "https://github.com/davitb/voice-ai-hub/tree/main/frontier-index"

# ---------------------------------------------------------------------------
# Indexed independent boards: (display name, CSV column, +1 if higher is better)
# ---------------------------------------------------------------------------
CATEGORIES = {
    "stt": dict(
        name="Speech-to-Text (STT)",
        file="stt.csv",
        current=("current", "true"),
        price_col="list_price_usd_per_audio_hour",
        price_unit="USD per audio hour",
        lat_cols=["aa_ttf_ms_dec18"],
        latency_unit="ms, Artificial Analysis streaming time to final transcript",
        label="full",
        boards=[
            ("Artificial Analysis Streaming WER", "aa_wer_dec18", -1),
            ("Coval STT", "coval_wer", -1),
            ("Bluejay Labs MISTT", "bluejay_wer", -1),
            ("Voice Arena US EN", "voicearena_oiwer", -1),
            ("ISSEN Multilingual", "issen_meaning_score", +1),
            ("Cekura (TestMu AI) STT", "testmu_cekura_elo", +1),
            ("Roark Live Bench v1.4 STT", "roark_score", +1),
            ("Real-STT Bench Streaming", "real_stt_wer", -1),
            ("Pipecat STT Benchmark", "pipecat_semantic_wer", -1),
        ],
        sensitivity_boards=[
            ("HF Open ASR avg WER", "hf_avg_wer", -1),
            ("Multilingual ASR avg error", "hf_ml_avg_er", -1),
        ],
        tracker_url="https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-text-tracker",
    ),
    "tts": dict(
        name="Text-to-Speech (TTS)",
        file="tts.csv",
        current=("generation", "cur"),
        price_col="usd_per_audio_hr",
        price_unit="USD per audio hour",
        lat_cols=["ttfa_aa_ms", "coval_ttfa_ms"],
        latency_unit="ms, Artificial Analysis time to first audio (Coval p50 time to first audio if AA is missing)",
        label="first_word",
        boards=[
            ("Artificial Analysis Speech Arena", "elo_aa", +1),
            ("AA Controlled Voice Arena", "aa_controlled_elo", +1),
            ("Voice Arena US EN", "va_elo", +1),
            ("Voice Arena Turing TTS", "va_turing_pct", +1),
            ("Coval TTS", "coval_wer", -1),
            ("HF TTS Arena V2", "hf_elo", +1),
            ("Seed-TTS-Eval", "seed_en_wer", -1),
            ("Cekura (TestMu AI) TTS", "testmu_acc_pct", +1),
            ("Vals AI Multilingual Healthcare TTS", "vals_health_tts_pct", +1),
        ],
        sensitivity_boards=[
            ("Roark Live Bench v1.4 TTS", "roark_tts_score", +1),
        ],
        tracker_url="https://voice-ai-newsletter.krisp.ai/p/real-time-text-to-speech-tracker",
    ),
    "s2s": dict(
        name="Speech-to-Speech (S2S)",
        file="s2s.csv",
        current=("generation", "cur"),
        price_col="usd_per_conv_hr",
        price_unit="USD per conversation hour",
        lat_cols=["aa_ttfa_ms"],
        latency_unit="ms, Artificial Analysis time to first audio",
        label="first_word",
        boards=[
            ("Artificial Analysis Big Bench Audio", "aa_bba", +1),
            ("AA Full-Duplex Bench", "aa_fdb", +1),
            ("AA tau-Voice", "aa_tau", +1),
            ("AA Speech Agent Arena", "arena_elo", +1),
            ("Bluejay Labs MIVAS", "mivas_pass5", +1),
            ("Cekura S2S Real Calls", "cekura_elo", +1),
            ("Roark Live Bench v1.4 S2S", "roark_s2s_score", +1),
            ("EQ Arena Voice Delivery", "eq_voice_delivery_pct", +1),
            ("EQ Arena Listener Bench", "eq_listener_pct", +1),
        ],
        sensitivity_boards=[],
        tracker_url="https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-speech-tracker",
    ),
}

EXCLUDED_VENDOR_BOARDS = ["Deepgram", "AssemblyAI", "Smallest.ai", "Hume AI", "Speko", "Modulate", "Omi"]
EXCLUDED_REAGGREGATORS = ["Ridge Voice", "TrustTheBench"]


# ---------------------------------------------------------------------------
# Core math
# ---------------------------------------------------------------------------
def build_matches(df, boards):
    """Per board: all scored pairs as matches (y = 1 if i beats j, 0.5 tie),
    each pair weighted 1 / C(n, 2) so every board has total weight 1."""
    out = []
    for name, col, sign in boards:
        vals = pd.to_numeric(df[col], errors="coerce").values
        ids = np.where(~np.isnan(vals))[0]
        n = len(ids)
        v = sign * vals
        ii, jj, yy = [], [], []
        for a, b in itertools.combinations(ids, 2):
            ii.append(a)
            jj.append(b)
            yy.append(1.0 if v[a] > v[b] else (0.0 if v[a] < v[b] else 0.5))
        out.append(dict(name=name, col=col, n=n, i=np.array(ii, int), j=np.array(jj, int),
                        y=np.array(yy, float), w=1.0 / (n * (n - 1) / 2)))
    return out


def fit_bt(matches, M, lam=LAM, mult=None, beta0=None):
    """Damped Newton solve of the L2-penalized Bradley-Terry MLE.
    mult: optional per-board bootstrap multiplicity per match."""
    I, J, Y, W = [], [], [], []
    for k, m in enumerate(matches):
        w = np.full(len(m["i"]), m["w"])
        if mult is not None:
            w = w * mult[k]
        keep = w > 0
        I.append(m["i"][keep]); J.append(m["j"][keep]); Y.append(m["y"][keep]); W.append(w[keep])
    I = np.concatenate(I); J = np.concatenate(J); Y = np.concatenate(Y); W = np.concatenate(W)
    present = np.zeros(M, bool)
    present[I] = True
    present[J] = True
    idx = np.where(present)[0]
    remap = np.full(M, -1)
    remap[idx] = np.arange(len(idx))
    Ir, Jr = remap[I], remap[J]
    n = len(idx)
    b = np.zeros(n) if beta0 is None else beta0[idx].copy()

    def obj(bv):
        dv = bv[Ir] - bv[Jr]
        return float(np.sum(W * (np.logaddexp(0, dv) - Y * dv)) + 0.5 * lam * np.sum(bv * bv))

    fval = obj(b)
    for _ in range(200):
        d = b[Ir] - b[Jr]
        p = 1.0 / (1.0 + np.exp(-np.clip(d, -50, 50)))
        g = np.zeros(n)
        np.add.at(g, Ir, W * (Y - p))
        np.add.at(g, Jr, -W * (Y - p))
        g -= lam * b
        H = np.diag(np.full(n, lam))
        q = W * p * (1.0 - p)
        np.add.at(H, (Ir, Ir), q); np.add.at(H, (Jr, Jr), q)
        np.add.at(H, (Ir, Jr), -q); np.add.at(H, (Jr, Ir), -q)
        step = np.linalg.solve(H, g)
        if np.max(np.abs(step)) < 1e-10:
            break
        alpha = 1.0
        while alpha > 1e-6:
            bn = b + alpha * step
            fn = obj(bn)
            if fn <= fval + 1e-12:
                b, fval = bn, fn
                break
            alpha *= 0.5
        else:
            break
    beta = np.full(M, np.nan)
    beta[idx] = b - b.mean()
    return beta, present


def elo(beta):
    return FIELD_AVG + SCALE * beta


def pareto_layer1(x, y):
    """True where no other point has x <= x_i and y >= y_i with one strict."""
    n = len(x)
    out = np.ones(n, dtype=bool)
    for i in range(n):
        for j in range(n):
            if i != j and x[j] <= x[i] and y[j] >= y[i] and (x[j] < x[i] or y[j] > y[i]):
                out[i] = False
                break
    return out


def make_label(mode):
    def lab(r):
        p, m = str(r["provider"]).strip(), str(r["model"]).strip()
        prefix = p.lower() if mode == "full" else p.lower().split()[0]
        return m if m.lower().startswith(prefix) else f"{p} {m}"
    return lab


def is_current(series, flag):
    s = series.astype(str).str.strip().str.lower()
    return s.isin(["true", "1", "yes", "cur"]) if flag == "true" else s.eq(flag)


# ---------------------------------------------------------------------------
# One category
# ---------------------------------------------------------------------------
def run_category(cfg, data_dir):
    path = os.path.join(data_dir, cfg["file"])
    raw = pd.read_csv(path)
    col, flag = cfg["current"]
    missing = [b[1] for b in cfg["boards"] + cfg["sensitivity_boards"] if b[1] not in raw.columns]
    if missing:
        sys.exit(f"{path}: missing benchmark columns {missing}. Is this the latest tracker CSV?")
    c = raw[is_current(raw[col], flag)].copy().reset_index(drop=True)
    c["label"] = c.apply(make_label(cfg["label"]), axis=1)
    M = len(c)
    boards, small = cfg["boards"], cfg["sensitivity_boards"]
    nb = len(boards)

    ms = build_matches(c, boards)
    cov = c[[b[1] for b in boards]].apply(pd.to_numeric, errors="coerce").notna().sum(axis=1).values
    c["boards_covered"] = cov

    b0, _ = fit_bt(ms, M)
    c["elo"] = elo(b0)
    if small:
        b_all, _ = fit_bt(build_matches(c, boards + small), M)
        c["elo_sensitivity_small_boards"] = elo(b_all)

    rng = np.random.default_rng(SEED)
    boots = np.full((NBOOT, M), np.nan)
    for t in range(NBOOT):
        mult = [rng.multinomial(len(m["i"]), np.full(len(m["i"]), 1.0 / len(m["i"]))) for m in ms]
        bt, _ = fit_bt(ms, M, mult=mult, beta0=np.nan_to_num(b0))
        boots[t] = elo(bt)
    c["ci_low"] = np.nanpercentile(boots, 2.5, axis=0)
    c["ci_high"] = np.nanpercentile(boots, 97.5, axis=0)

    main_mask = cov >= MIN_COV
    watch_mask = cov == MIN_COV - 1
    main_idx = np.where(main_mask)[0]
    order_main = main_idx[np.argsort(-c.loc[main_idx, "elo"].values, kind="stable")]
    top_i = order_main[0]

    dlo = np.full(M, np.nan); dhi = np.full(M, np.nan); pabove = np.full(M, np.nan)
    for i in main_idx:
        if i == top_i:
            dlo[i] = dhi[i] = pabove[i] = 0.0
        else:
            diffs = boots[:, i] - boots[:, top_i]
            dlo[i] = np.nanpercentile(diffs, 2.5)
            dhi[i] = np.nanpercentile(diffs, 97.5)
            pabove[i] = float(np.nanmean(diffs > 0))
    c["paired_gap_to_top_ci_low"] = dlo
    c["paired_gap_to_top_ci_high"] = dhi
    c["paired_p_above_top"] = pabove
    c["tied_with_top"] = main_mask & (dhi >= 0)

    c["leaderboard"] = "not ranked (0-1 boards)"
    c.loc[watch_mask, "leaderboard"] = f"watchlist (2 of {nb})"
    c.loc[main_mask, "leaderboard"] = f"main (>= {MIN_COV} of {nb})"
    c["rank"] = np.nan
    for rk, i in enumerate(order_main, 1):
        c.at[i, "rank"] = rk

    c["price_usd_per_hour"] = pd.to_numeric(c[cfg["price_col"]], errors="coerce")
    lat = pd.to_numeric(c[cfg["lat_cols"][0]], errors="coerce")
    for extra in cfg["lat_cols"][1:]:
        lat = lat.fillna(pd.to_numeric(c[extra], errors="coerce"))
    c["latency_ms"] = lat

    for kind, colname in (("price", "price_usd_per_hour"), ("latency", "latency_ms")):
        c[f"{kind}_frontier"] = False
        c[f"{kind}_frontier_elo1000"] = False
        sub = c[main_mask & c[colname].notna()]
        if len(sub):
            on = pareto_layer1(sub[colname].values, sub["elo"].values)
            f_idx = sub.index[on]
            c.loc[f_idx, f"{kind}_frontier"] = True
            c.loc[f_idx[c.loc[f_idx, "elo"] >= FIELD_AVG], f"{kind}_frontier_elo1000"] = True

    m = c[main_mask].sort_values("rank")
    best_q = m.iloc[0]

    # Best Value: on the price Pareto frontier, ELO >= 1,000, cheaper than #1;
    # highest (ELO - 1,000) / price.
    pf = m[m["price_frontier_elo1000"] & m["price_usd_per_hour"].notna()].copy()
    p1 = best_q["price_usd_per_hour"]
    bv = pf[pf["price_usd_per_hour"] < p1] if pd.notna(p1) else pf[pf.index != best_q.name]
    if len(bv) == 0:
        bv = pf
    bv = bv.copy()
    bv["value_score"] = (bv["elo"] - FIELD_AVG) / bv["price_usd_per_hour"]
    best_v = bv.sort_values("value_score", ascending=False, kind="stable").iloc[0]

    # Fastest: lowest latency on the latency Pareto frontier with ELO >= 1,000.
    lf = m[m["latency_frontier_elo1000"] & m["latency_ms"].notna()].sort_values("latency_ms", kind="stable")
    fastest = lf.iloc[0]

    c["frontier_card"] = ""
    c.loc[best_q.name, "frontier_card"] = "Best Quality"
    for idx_, tag in ((best_v.name, "Best Value"), (fastest.name, "Fastest")):
        c.loc[idx_, "frontier_card"] = (c.loc[idx_, "frontier_card"] + "; " + tag).strip("; ")

    winners = dict(
        best_quality=dict(model=best_q["label"], elo=round(float(best_q["elo"])),
                          boards_covered=f"{int(best_q['boards_covered'])}/{nb}",
                          statistically_tied_with_top=[r["label"] for _, r in m.iloc[1:].iterrows() if r["tied_with_top"]]),
        best_value=dict(model=best_v["label"], elo=round(float(best_v["elo"])),
                        price_usd_per_hour=round(float(best_v["price_usd_per_hour"]), 4),
                        value_score_elo_above_1000_per_usd=round(float(best_v["value_score"]), 1)),
        fastest=dict(model=fastest["label"], elo=round(float(fastest["elo"])),
                     latency_ms=int(round(float(fastest["latency_ms"])))),
    )
    return c, winners, nb


SUMMARY_COLS = ["rank", "label", "provider", "model", "leaderboard", "boards_covered", "elo",
                "ci_low", "ci_high", "tied_with_top", "paired_gap_to_top_ci_low",
                "paired_gap_to_top_ci_high", "paired_p_above_top", "price_usd_per_hour", "latency_ms",
                "price_frontier", "price_frontier_elo1000", "latency_frontier",
                "latency_frontier_elo1000", "frontier_card"]


def write_summary(c, path):
    out = c.copy()
    grp = out["leaderboard"].map(lambda s: 0 if s.startswith("main") else (1 if s.startswith("watchlist") else 2))
    out = out.assign(_g=grp).sort_values(["_g", "rank", "elo"], ascending=[True, True, False], kind="stable")
    cols = [x for x in SUMMARY_COLS if x in out.columns]
    if "elo_sensitivity_small_boards" in out.columns:
        cols.insert(cols.index("ci_low"), "elo_sensitivity_small_boards")
    out = out[cols].rename(columns={"label": "display_name"})
    for col in ["elo", "ci_low", "ci_high", "paired_gap_to_top_ci_low", "paired_gap_to_top_ci_high",
                "elo_sensitivity_small_boards", "paired_p_above_top"]:
        if col in out.columns:
            out[col] = out[col].round(4 if col == "paired_p_above_top" else 2)
    out["rank"] = out["rank"].astype("Int64")
    out.to_csv(path, index=False)


def main():
    ap = argparse.ArgumentParser(description="Reproduce The Voice AI Frontier Index.")
    ap.add_argument("--data-dir", default=os.path.join(REPO_ROOT, "data"),
                    help="folder with stt.csv, tts.csv, s2s.csv (default: <repo>/data)")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results"),
                    help="output folder (default: frontier-index/results)")
    ap.add_argument("--updated-at", default=DEFAULT_UPDATED_AT,
                    help="snapshot date written to frontier_index_latest.json (default: %(default)s)")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    summary = dict(
        title="The Voice AI Frontier Index",
        publisher="Voice AI Newsletter",
        url=INDEX_URL,
        code=REPO_URL,
        updated_at=args.updated_at,
        method=dict(
            rating="Equal-Weighted Bradley-Terry",
            lambda_l2=LAM,
            elo_scale="1000 + 400 / ln(10) * beta",
            field_average=FIELD_AVG,
            bootstrap_resamples=NBOOT,
            bootstrap_seed=SEED,
            main_leaderboard_min_boards=MIN_COV,
            watchlist_boards=MIN_COV - 1,
            card_definitions=dict(
                best_quality="#1 Frontier ELO on the main leaderboard",
                best_value="highest (ELO - 1,000) / price among models on the price Pareto frontier with ELO >= 1,000 and a lower price than #1",
                fastest="lowest measured latency on the latency Pareto frontier with ELO >= 1,000",
            ),
        ),
        excluded_vendor_run_boards=EXCLUDED_VENDOR_BOARDS,
        excluded_reaggregators=EXCLUDED_REAGGREGATORS,
        license=dict(code="MIT", data="CC BY 4.0"),
        categories={},
    )

    for key, cfg in CATEGORIES.items():
        c, winners, nb = run_category(cfg, args.data_dir)
        write_summary(c, os.path.join(args.out_dir, f"{key}_bt_summary.csv"))
        m = c[c["leaderboard"].str.startswith("main")].sort_values("rank")
        w = c[c["leaderboard"].str.startswith("watchlist")].sort_values("elo", ascending=False)
        summary["categories"][key] = dict(
            name=cfg["name"],
            tracker=cfg["tracker_url"],
            n_boards=nb,
            boards=[b[0] for b in cfg["boards"]],
            sensitivity_only_boards=[b[0] for b in cfg["sensitivity_boards"]],
            n_main=int(len(m)),
            n_watchlist=int(len(w)),
            price_unit=cfg["price_unit"],
            latency_unit=cfg["latency_unit"],
            winners=winners,
            top_ranked=[dict(rank=int(r["rank"]), model=r["label"], elo=round(float(r["elo"])),
                             ci_low=round(float(r["ci_low"])), ci_high=round(float(r["ci_high"])),
                             boards_covered=f"{int(r['boards_covered'])}/{nb}",
                             tied_with_top=bool(r["tied_with_top"]),
                             price_usd_per_hour=None if pd.isna(r["price_usd_per_hour"]) else round(float(r["price_usd_per_hour"]), 4),
                             latency_ms=None if pd.isna(r["latency_ms"]) else int(round(float(r["latency_ms"]))))
                        for _, r in m.head(10).iterrows()],
        )
        wq, wv, wf = winners["best_quality"], winners["best_value"], winners["fastest"]
        print(f"\n{cfg['name']}: {nb} boards, {len(m)} main, {len(w)} watchlist")
        for _, r in m.head(10).iterrows():
            print(f"  #{int(r['rank']):>2}  {r['label']:<44} ELO {r['elo']:6.0f}  ({r['ci_low']:.0f}-{r['ci_high']:.0f})  {int(r['boards_covered'])}/{nb}")
        print(f"  Best Quality: {wq['model']} (ELO {wq['elo']:,})")
        print(f"  Best Value:   {wv['model']} (${wv['price_usd_per_hour']:.2f}/hr, ELO {wv['elo']:,})")
        print(f"  Fastest:      {wf['model']} ({wf['latency_ms']} ms, ELO {wf['elo']:,})")

    with open(os.path.join(args.out_dir, "frontier_index_latest.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"\nWrote results to {args.out_dir}")


if __name__ == "__main__":
    main()
