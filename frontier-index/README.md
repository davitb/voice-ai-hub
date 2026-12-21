# The Voice AI Frontier Index

**The Voice AI Frontier Index** is an open, reproducible cross-benchmark rating of voice AI models, published by [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/). It combines independent public leaderboards into one Equal-Weighted Bradley-Terry ELO per model, with 95% bootstrap confidence intervals, statistical tie tiers, and price and latency Pareto frontiers.

![The Voice AI Frontier Index](frontier-card.png)

*Full leaderboard charts, 95% confidence intervals, and price/latency Pareto frontiers are published weekly in the [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/s/industry-tracker).*

Every voice AI lab claims #1 on whichever benchmark flatters it most. The index answers with a single score built only from **independent** boards, computed by code anyone can run and check.

Three categories qualify today, each with 9 independent boards:

- **Speech-to-Text (STT):** 27 ranked models
- **Text-to-Speech (TTS):** 33 ranked models
- **Speech-to-Speech (S2S):** 28 ranked models

A category qualifies only when at least 3 independent boards each cover 8 or more current models, from at least 2 independent evaluators. Results are refreshed every Monday.

## Reproduce it in 2 commands

From the repository root:

```bash
pip install -r frontier-index/requirements.txt
python frontier-index/run_frontier_bt.py
```

The script reads `data/stt.csv`, `data/tts.csv` and `data/s2s.csv` from this repository and writes:

| File | Contents |
|---|---|
| [`results/stt_bt_summary.csv`](results/stt_bt_summary.csv) | Every current STT model: rank, ELO, 95% CI, tie with #1, boards covered, price, latency, frontier flags, card winner |
| [`results/tts_bt_summary.csv`](results/tts_bt_summary.csv) | Same for TTS |
| [`results/s2s_bt_summary.csv`](results/s2s_bt_summary.csv) | Same for S2S |
| [`results/frontier_index_latest.json`](results/frontier_index_latest.json) | Snapshot date, indexed board lists, excluded boards, 3x3 card winners and top 10 per category |

Optional flags: `--data-dir DIR` (folder with the three CSVs), `--out-dir DIR` (output folder), `--updated-at YYYY-MM-DD` (snapshot date written to the JSON).

The run is deterministic (fixed bootstrap seed), so every rerun on the same CSVs gives identical files.

## Latest results (Dec 21, 2026)

| Category | Best Quality | Best Value | Fastest |
|---|---|---|---|
| STT | Microsoft AI MAI-Transcribe-2-Streaming (ELO 2,086) | Soniox stt-rt-v6 ($0.12/hr, ELO 1,507) | Inworld Realtime STT-1 (71 ms, ELO 1,145) |
| TTS | Google Gemini 3.8 Flash TTS (preview) (ELO 1,550) | Mistral Voxtral Mini TTS 3 ($0.65/hr, ELO 1,332) | Inworld Realtime TTS-2 Flash (78 ms, ELO 1,229) |
| S2S | xAI Grok Voice 3.0 (ELO 1,390, 9/9 boards) | Google Gemini Live 1 (High) ($0.69/hr, ELO 1,278) | KRAFTON Raon SpeechChat (44 ms, ELO 1,029) |

## Methodology

**Scope.** Only current-generation models in each tracker are scored (STT: `current` is true; TTS and S2S: `generation` is `cur`).

**Equal-Weighted Bradley-Terry.**

- On each board, every pair of scored models is one head-to-head match: 1 point for the better score, 0.5 each on a tie.
- Each pair on a board with n scored models gets weight 1 / C(n, 2), so every board contributes total weight 1 regardless of how many models it covers.
- Log-strengths are fitted by maximum likelihood with a small L2 penalty (lambda = 1e-6).
- Scores are mapped to the Chatbot Arena ELO scale: ELO = 1,000 + 400 / ln(10) x beta. The field average is 1,000, and +100 ELO is roughly a 64% expected head-to-head win rate on a shared board.

**95% confidence intervals and statistical ties.**

- 1,000 paired bootstrap resamples redraw the matches within each board (seed 20261220).
- Following LMSYS Chatbot Arena, a model is statistically tied with #1 when the 95% CI of its paired ELO gap to #1 includes zero.

**Leaderboard tiers.**

- **Main leaderboard:** scored on at least 3 of the 9 indexed boards.
- **Watchlist:** scored on exactly 2 boards. Listed without a headline rank.
- **Not ranked:** scored on 0 or 1 boards.

**Pareto frontiers.** A model is on the price (or latency) frontier when no other ranked model is both cheaper (or faster) and rated at least as high, with one strict.

**Frontier card (3 dimensions).**

- **Best Quality:** the #1 ELO on the main leaderboard.
- **Best Value:** among models on the price Pareto frontier with ELO of 1,000 or more and a lower price than #1, the model with the highest (ELO - 1,000) / price.
- **Fastest:** the lowest measured latency among models on the latency Pareto frontier with ELO of 1,000 or more.

**Price and latency inputs.**

- STT price: list price per audio hour. STT latency: Artificial Analysis streaming time to final transcript.
- TTS price: USD per audio hour. TTS latency: Artificial Analysis time to first audio, or Coval p50 time to first audio when AA has none.
- S2S price: USD per conversation hour. S2S latency: Artificial Analysis time to first audio.

**Sensitivity columns.** `elo_sensitivity_small_boards` refits with smaller independent boards added (STT: HF Open ASR and Multilingual ASR; TTS: Roark Live Bench v1.4 TTS, which covers only 4 current models). These boards never affect the headline ELO or rank.

## Indexed independent boards (27)

**STT (9)**

- Artificial Analysis Streaming WER
- Coval STT
- Bluejay Labs MISTT
- Voice Arena US EN
- ISSEN Multilingual
- Cekura (TestMu AI) STT
- Roark Live Bench v1.4 STT
- Real-STT Bench Streaming
- Pipecat STT Benchmark

**TTS (9)**

- Artificial Analysis Speech Arena
- AA Controlled Voice Arena
- Voice Arena US EN
- Voice Arena Turing TTS
- Coval TTS
- HF TTS Arena V2
- Seed-TTS-Eval
- Cekura (TestMu AI) TTS
- Vals AI Multilingual Healthcare TTS

**S2S (9)**

- Artificial Analysis Big Bench Audio
- AA Full-Duplex Bench
- AA tau-Voice
- AA Speech Agent Arena
- Bluejay Labs MIVAS
- Cekura S2S Real Calls
- Roark Live Bench v1.4 S2S
- EQ Arena Voice Delivery
- EQ Arena Listener Bench

## Excluded boards

**Vendor-run boards** are left out of the index so no company grades its own homework. They may still appear, clearly labeled, on the individual trackers:

- Deepgram
- AssemblyAI
- Smallest.ai
- Hume AI
- Speko
- Modulate
- Omi

**Re-aggregators** are left out to avoid double-counting Artificial Analysis:

- Ridge Voice
- TrustTheBench

Pipecat's STT Benchmark is indexed: Pipecat is an open-source project and does not sell its own STT model.

## Nominate a benchmark

Know an independent leaderboard we are missing? [Open an issue](https://github.com/davitb/voice-ai-hub/issues/new) with:

- the benchmark name, operator and URL,
- the category (STT, TTS or S2S),
- the metric and whether higher or lower is better.

A nominated board is added when it:

- is run independently (not by a company that sells a model in that category),
- covers at least 8 current models in the category,
- publishes its scores publicly,
- does not simply re-publish another board's scores.

Bug reports and reproduction mismatches are welcome in issues too.

## Data sources

- [Real-time Speech-to-Text (STT) Tracker](https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-text-tracker): [`data/stt.csv`](../data/stt.csv)
- [Real-time Text-to-Speech (TTS) Tracker](https://voice-ai-newsletter.krisp.ai/p/real-time-text-to-speech-tracker): [`data/tts.csv`](../data/tts.csv)
- [Real-time Speech-to-Speech (S2S) Tracker](https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-speech-tracker): [`data/s2s.csv`](../data/s2s.csv)

## License

- **Code** (`run_frontier_bt.py`): [MIT](LICENSE-CODE)
- **Data and results** (tracker CSVs and `results/`): [CC BY 4.0](../LICENSE). Please credit Voice AI Newsletter and link to https://voice-ai-newsletter.krisp.ai/.
