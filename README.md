# Voice AI Newsletter Open Data

Open, machine-readable datasets behind the 8 live [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai) trackers, published at [data.voice-ai-newsletter.krisp.ai](https://data.voice-ai-newsletter.krisp.ai/).
Each dataset has a searchable HTML table, the raw CSV and JSON, and a link to the full analysis and charts on the newsletter.
All datasets are refreshed every Monday.

## The Voice AI Frontier Index

[The Voice AI Frontier Index](frontier-index/) is the open, reproducible cross-benchmark rating behind Voice AI Newsletter's Frontier Index: Equal-Weighted Bradley-Terry ELO across 27 independent boards (9 STT, 9 TTS, 9 S2S), with 95% bootstrap confidence intervals and price and latency Pareto frontiers.

- Code and docs: [frontier-index/](frontier-index/) ([README](frontier-index/README.md))
- Reproduce: `pip install -r frontier-index/requirements.txt && python frontier-index/run_frontier_bt.py`
- Latest results: [frontier_index_latest.json](frontier-index/results/frontier_index_latest.json)
- Data hub page: [https://data.voice-ai-newsletter.krisp.ai/frontier-index/](https://data.voice-ai-newsletter.krisp.ai/frontier-index/)
- License: MIT for code, CC BY 4.0 for data and results

## Datasets

| Dataset | Rows | Table | CSV | JSON | Analysis |
|---|---|---|---|---|---|
| Real-time Speech-to-Text (STT) Tracker | 79 | [data.voice-ai-newsletter.krisp.ai/stt/](https://data.voice-ai-newsletter.krisp.ai/stt/) | [stt.csv](https://data.voice-ai-newsletter.krisp.ai/data/stt.csv) | [stt.json](https://data.voice-ai-newsletter.krisp.ai/data/stt.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-text-tracker) |
| Real-time Text-to-Speech (TTS) Tracker | 98 | [data.voice-ai-newsletter.krisp.ai/tts/](https://data.voice-ai-newsletter.krisp.ai/tts/) | [tts.csv](https://data.voice-ai-newsletter.krisp.ai/data/tts.csv) | [tts.json](https://data.voice-ai-newsletter.krisp.ai/data/tts.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/real-time-text-to-speech-tracker) |
| Real-time Speech-to-Speech (S2S) Tracker | 67 | [data.voice-ai-newsletter.krisp.ai/s2s/](https://data.voice-ai-newsletter.krisp.ai/s2s/) | [s2s.csv](https://data.voice-ai-newsletter.krisp.ai/data/s2s.csv) | [s2s.json](https://data.voice-ai-newsletter.krisp.ai/data/s2s.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-speech-tracker) |
| Voice AI Funding Tracker (2026) | 122 | [data.voice-ai-newsletter.krisp.ai/funding/](https://data.voice-ai-newsletter.krisp.ai/funding/) | [funding.csv](https://data.voice-ai-newsletter.krisp.ai/data/funding.csv) | [funding.json](https://data.voice-ai-newsletter.krisp.ai/data/funding.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/voice-ai-funding-2026) |
| Real-time Voice Agent Platforms Tracker | 34 | [data.voice-ai-newsletter.krisp.ai/voice-agents/](https://data.voice-ai-newsletter.krisp.ai/voice-agents/) | [voice-agents.csv](https://data.voice-ai-newsletter.krisp.ai/data/voice-agents.csv) | [voice-agents.json](https://data.voice-ai-newsletter.krisp.ai/data/voice-agents.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/real-time-voice-agent-platforms-tracker) |
| Open-Weight Voice Models Tracker | 86 | [data.voice-ai-newsletter.krisp.ai/open-weight/](https://data.voice-ai-newsletter.krisp.ai/open-weight/) | [open-weight.csv](https://data.voice-ai-newsletter.krisp.ai/data/open-weight.csv) | [open-weight.json](https://data.voice-ai-newsletter.krisp.ai/data/open-weight.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/open-weight-voice-models-tracker) |
| Real-time Voice Deepfake Detection Tracker | 35 | [data.voice-ai-newsletter.krisp.ai/voice-deepfake/](https://data.voice-ai-newsletter.krisp.ai/voice-deepfake/) | [voice-deepfake.csv](https://data.voice-ai-newsletter.krisp.ai/data/voice-deepfake.csv) | [voice-deepfake.json](https://data.voice-ai-newsletter.krisp.ai/data/voice-deepfake.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/real-time-voice-deepfake-detection-tracker) |
| Live Voice AI Events Calendar (2027) | 45 | [data.voice-ai-newsletter.krisp.ai/events/](https://data.voice-ai-newsletter.krisp.ai/events/) | [events.csv](https://data.voice-ai-newsletter.krisp.ai/data/events.csv) | [events.json](https://data.voice-ai-newsletter.krisp.ai/data/events.json) | [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/p/live-voice-ai-events-calendar) |

[Subscribe to Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai/subscribe) to get Monday tracker updates and weekly voice AI benchmarks.

## Real-time Speech-to-Text (STT) Tracker

List price per audio hour, latency and accuracy for real-time speech-to-text models, compared across public benchmarks.

- Rows: 79. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/stt/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/stt.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/stt.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-text-tracker

Summary of key columns, all 79 rows (all 56 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/stt/) and the CSV):

| Provider | Model | List price, USD per audio hour | AA streaming WER (%) | AA time to final (ms) | Coval WER | Bluejay WER | Status |
|---|---|---|---|---|---|---|---|
| AssemblyAI | AssemblyAI-STT-3.7-Realtime-Agent | 0.45 | 3.03 | 101 | 1.4 | 3.97 | GA |
| AssemblyAI | AssemblyAI-STT-3.7-Realtime | 0.3 |  |  |  |  | GA |
| Cartesia | Ink-2 | 0.4 | 2.93 | 136 | 3.4 | 4.02 | GA |
| Cartesia | Ink Preview | 0.4 | 2.91 | 105 |  | 4.03 | Preview |
| Deepgram | Flux STT English | 0.462 | 5.34 | 42 | 6.6 | 6.58 | GA |
| Deepgram | Flux STT Multilingual | 0.468 |  |  | 9 | 7.25 | GA |
| Deepgram | Nova-3 Monolingual (streaming) | 0.462 | 4.19 | 69 | 5.3 | 5.43 | GA |
| ElevenLabs | Scribe v3 Live | 0.22 | 2.66 | 81 | 2.8 | 4.33 | GA |
| Fish Audio | Transcribe Stream 2 | 0.26 |  |  |  | 4.39 | GA |
| Gladia | Solaria-3 (real-time) | 0.41 |  |  | 3.8 |  | GA |
| Google | Gemini 3.5 Transcribe Live | 0.536 | 2.68 | 351 | 3.1 |  | Previous generation |
| Google | Gemini Transcribe Live 1 | 0.384 | 2.43 | 330 |  | 3.97 | GA |
| AirCaps AI | Live-1 | 0.2 |  |  | 1.5 | 3.37 | GA |
| Google | Chirp 3 (StreamingRecognize) | 0.96 | 4.86 | 1308 | 3.3 | 5.1 | GA |
| Microsoft AI | MAI-Transcribe-2-Streaming |  | 2.33 | 128 |  | 3.43 | Public preview |
| Microsoft Azure | Azure Speech real-time STT (standard) | 1.0 | 5.25 | 625 |  | 5.22 | GA |
| Amazon | Transcribe streaming | 0.6 | 4.96 | 488 |  | 3.81 | GA |
| Amazon | Transcribe Turbo (streaming) |  |  |  |  | 4.03 | Public preview |
| Meta | Muse Voice Transcribe | 0.18 | 2.9 | 163 |  | 5.29 | GA |
| Mistral | Voxtral Mini Transcribe Realtime 3 | 0.48 | 3.32 | 755 |  |  | Public preview |
| Mistral | Voxtral Mini 4B Realtime 2602 |  |  |  |  | 7.56 | GA |
| NVIDIA | Nemotron Speech Streaming EN 0.6B |  | 5.22 | 418 |  |  | GA |
| NVIDIA | Nemotron 3.5 ASR Streaming 0.6B |  |  |  |  |  | GA |
| OpenAI | gpt-live-transcribe | 1.02 | 3.85 | 812 |  | 4.96 | GA |
| OpenAI | gpt-realtime-whisper | 1.02 | 4.68 | 584 | 4.6 | 5.82 | GA |
| Reson8 | Rumble-2 (Realtime) | 0.259 | 2.71 | 131 | 1.7 | 3.55 | GA |
| Rev AI | Reverb streaming | 0.2 | 10.12 | 753 |  | 9.67 | GA |
| Sarvam | Saaras v4 | 0.316 | 3.31 | 422 |  | 3.94 | GA |
| Smallest.ai | Pulse (realtime) | 0.24 | 4.8 | 132 | 4.5 | 6.05 | GA |
| Soniox | stt-rt-v6 | 0.12 | 4.35 | 80 | 3.3 |  | GA |
| Speechmatics | Agent STT (Linden 1) | 0.2 | 4.23 | 157 | 3.5 | 4.6 | GA |
| xAI (SpaceXAI) | Grok Voice Transcribe 2.0 | 0.2 | 2.54 | 490 | 4.3 | 4.84 | GA |
| Zoom | Scribe V2.1 Pro Live | 0.4 | 2.2 | 660 | 1.2 |  | GA |
| Alibaba Cloud | Qwen3-ASR-Flash-Realtime | 0.324 | 3.51 | 403 |  | 4.05 | GA |
| Inworld | Realtime STT-1 | 0.1 | 3.9 | 71 |  | 5.5 | GA |
| Modulate | English Fast STT (streaming) | 0.05 | 4.51 | 621 |  | 4.96 | GA |
| Gradium | Gradium STT (realtime) | 0.32 | 7.34 | 300 | 5.7 | 8.84 | GA |
| Murf | Finch-Indic (finch_indic_1.0) | 0.12 |  |  |  | 6.46 | GA |
| Kyutai | STT 1B en/fr |  |  |  |  |  | GA |
| Sprag | Rhythm Realtime | 0.09375 | 13.97 | 77 |  |  | GA |
| Alebex | Alebex STT (streaming) | 0.12 | 3.79 | 742 |  | 4.71 | GA |
| Yoob | Yoob-ASR-Turbo v1 (live stream) | 0.4 | 4.4 | 361 |  |  | GA |
| Lokutor | Conv 2.0 (streaming STT) | 0.084 | 8.05 | 564 |  |  | GA |
| StepFun | StepAudio 2.5 ASR Stream | 0.63 | 6.08 | 285 |  | 4.81 | GA |
| Together AI | NVIDIA Nemotron 3 ASR Streaming 0.6B (hosted) | 0.09 | 7.05 | 70 |  | 6.73 | GA |
| ElevenLabs | Scribe v2 Realtime | 0.22 | 3.29 | 31 | 3.5 |  | Previous generation |
| AssemblyAI | Universal-3.6 Pro Realtime | 0.45 | 3.38 | 192 | 1.5 |  | Previous generation (still runs) |
| AssemblyAI | Universal-Streaming English | 0.15 |  |  |  | 8.74 | Deprecated, retires 2027-02-01 |
| Zoom | Scribe Live (Standard) | 0.25 | 3.55 | 205 | 1.5 | 4.27 | GA |
| Speechmatics | Melia 1 (real-time) | 0.27 |  |  |  |  | GA |
| Speechmatics | Enhanced (real-time) | 0.54 | 8.05 | 317 |  | 4.61 | GA |
| Speechmatics | Standard (real-time) | 0.3 |  |  |  |  | GA |
| Speechmatics | Oak 1 (real-time, medical) | 0.31 |  |  |  |  | GA |
| IBM | Watson Speech to Text (streaming, Plus plan) | 1.2 |  |  |  |  | GA |
| Oracle | OCI Speech Live Transcribe | 0.35 |  |  |  |  | GA |
| Alibaba Cloud | Fun-ASR Realtime | 0.169 |  |  |  | 5.86 | GA |
| Alibaba Cloud | Paraformer-realtime-v2 | 0.13 |  |  |  |  | GA |
| Tencent Cloud | Real-time speech recognition (standard) | 1.4 |  |  |  |  | GA |
| Tencent Cloud | Real-time speech recognition, large model version | 2.0 |  |  |  |  | GA |
| ByteDance (Volcengine) | Doubao streaming speech recognition 2.0 | 0.15 |  |  |  |  | GA |
| Baidu | Real-time speech recognition large model | 0.135 |  |  |  |  | GA |
| iFlytek | Real-time transcription, large model edition |  |  |  |  |  | GA |
| Naver | CLOVA Speech real-time streaming recognition |  |  |  |  |  | GA |
| Yandex | SpeechKit streaming recognition (API v3) |  |  |  |  |  | GA |
| Gnani | Prisma v3.0 (realtime) | 0.215 |  |  |  |  | GA |
| Reverie | Speech-to-Text streaming API |  |  |  |  |  | GA |
| Voicegain | Kappa (real-time) |  |  |  |  |  | GA |
| Picovoice | Cheetah Streaming Speech-to-Text |  |  |  |  |  | GA |
| Moonshine AI | Moonshine Voice streaming (Tiny / Small / Medium) |  |  |  |  |  | GA |
| Vosk (Alpha Cephei) | Vosk streaming models (Kaldi) |  |  |  |  |  | GA |
| Apple | SpeechTranscriber / SpeechAnalyzer (on-device) |  |  |  |  |  | GA |
| Nari Labs | Qwen3-ASR Fast (realtime) | 0.12 |  |  | 2 |  | GA |
| Saidwire | Wire-1 (English streaming) | 0.25 |  |  | 1.6 |  | GA |
| Bandwidth | Call Intelligence STT (beta) |  |  |  |  |  | Beta |
| Murf | Finch-Global (finch_global_1.0) | 0.12 |  |  |  | 5.8 | GA |
| NVIDIA | Parakeet-Realtime-EOU-120M v1 |  |  |  |  |  | GA |
| Fermion Research | Phonon-2 (local live transcription) |  |  |  |  |  | GA |
| Kyutai | STT 2.6B en |  |  |  |  |  | GA |
| Inworld | Realtime STT-1.5 | 0.1 |  |  | 2.5 |  | GA |

## Real-time Text-to-Speech (TTS) Tracker

List price, time to first audio and quality scores for real-time text-to-speech models across public benchmarks.

- Rows: 98. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/tts/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/tts.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/tts.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/real-time-text-to-speech-tracker

Summary of key columns, all 98 rows (all 46 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/tts/) and the CSV):

| Provider | Model | USD per audio hour | AA time to first audio (ms) | AA ELO | Hume overall | Weights |
|---|---|---|---|---|---|---|
| ElevenLabs | Eleven v4 Turbo | 2.0 |  | 1346.1 | 0.91 | closed |
| ElevenLabs | Eleven v4 | 4.0 |  | 1341.4 | 0.9 | closed |
| ElevenLabs | Eleven v3 Conversational | 2.0 |  | 1217.1 | 0.77 | closed |
| ElevenLabs | Eleven Flash v2.5 | 2.0 |  | 1074.5 | 0.57 | closed |
| ElevenLabs | Eleven Multilingual v2 | 4.0 |  | 1090.6 | 0.64 | closed |
| ElevenLabs | Eleven Turbo v2.5 | 2.0 |  | 1093.3 |  | closed |
| Cartesia | Sonic 3.6 | 2.5 | 265.5 | 1296.3 | 0.84 | closed |
| Cartesia | Sonic 3.5 | 2.5 | 264.6 | 1198.1 | 0.76 | closed |
| Cartesia | Sonic 3 | 2.5 | 395.7 | 1062.0 |  | closed |
| Deepgram | Flux TTS | 2.25 | 271.6 | 1045.6 | 0.61 | closed |
| Deepgram | Aura-2 | 1.5 |  |  | 0.59 | closed |
| Rime | Coda v2 | 3.0 | 162.0 | 1123.3 |  | closed |
| Rime | Mist v3 | 1.8 |  |  |  | closed |
| Rime | Mist v2 |  | 254.2 | 904.1 |  | closed |
| Inworld | Realtime TTS-2 | 1.0 | 184.6 | 1276.2 | 0.58 | closed |
| Inworld | Realtime TTS-2 Flash | 0.75 | 77.8 | 1215.7 | 0.68 | closed |
| Fish Audio | S3 Pro | 0.75 |  | 1339.9 |  | closed (S1 mini open) |
| Fish Audio | Drama 3 | 2.5 | 250.2 | 1279.3 |  | closed |
| Fish Audio | S2.1 Pro | 0.75 | 255.8 | 1177.5 |  | closed |
| Fish Audio | S2 Pro | 0.75 | 199.8 | 1100.8 | 0.72 | closed |
| MiniMax | Speech 2.8 HD | 5.0 | 454.5 | 1171.5 |  | closed |
| MiniMax | Speech 2.8 Turbo | 3.0 | 427.4 | 1150.6 |  | closed |
| MiniMax | Speech 2.6 HD | 5.0 | 439.3 | 1124.5 |  | closed |
| MiniMax | Speech 2.6 Turbo | 3.0 | 432.9 | 1127.5 |  | closed |
| Speechify | Simba 3.5 | 0.75 | 94.8 | 1300.3 |  | closed |
| Speechify | Simba 3.2 | 0.5 | 94.3 | 1257.3 | 0.75 | closed |
| Speechify | Simba 3.0 | 0.5 | 102.5 | 1108.5 |  | closed |
| Murf AI | Falcon 2.1 | 0.5 | 139.0 | 1149.6 |  | closed |
| AssemblyAI | AssemblyAI-TTS-1.1 | 0.75 |  |  |  | closed |
| AssemblyAI | AssemblyAI-TTS-1 |  | 217.8 | 1202.4 |  | closed |
| Soniox | Soniox TTS Real-Time v2 | 0.7 | 300.2 | 1182.4 |  | closed |
| Gradium | Gradium TTS | 2.5 | 80.3 | 1178.1 |  | closed |
| Async | Async Flash v1.5 | 0.5 | 488.6 | 1138.6 |  | closed |
| Async | Async Pro v1.0 | 1.0 | 738.7 | 1135.0 |  | closed |
| Async | Async Flash v1.0 | 0.5 | 409.9 | 1040.9 |  | closed |
| Smallest.ai | Lightning v3.1 Pro | 0.975 | 188.5 | 1281.9 |  | closed |
| Smallest.ai | Lightning v3.1 | 0.875 | 390.4 | 1034.2 | 0.58 | closed |
| Speechmatics | Speechmatics TTS (preview) | 0.55 |  |  |  | closed |
| Neuphonic | NeuTTS-Max |  |  |  |  | closed |
| NLPearl | Pearl TTS v2 Flash |  | 213.4 | 1129.6 |  | closed |
| KugelAudio | Kugel 3 | 4.54 | 141.2 | 931.4 |  | closed |
| KugelAudio | Kugel 3.5 | 3.4 |  |  |  | closed |
| BreezeBlue | Breeze TTS 2 | 1.5 | 555.3 | 1232.3 |  | closed |
| OpenAI | gpt-4o-mini-tts |  |  |  | 0.74 | closed |
| OpenAI | tts-1 | 0.75 | 1440.6 | 1089.0 | 0.69 | closed |
| OpenAI | tts-1-hd | 1.5 | 2586.2 | 1109.0 | 0.69 | closed |
| Google | Gemini 3.8 Flash TTS (preview) | 1.633 | 592.7 | 1287.1 | 0.92 | closed |
| Google | Gemini 3.8 Flash-Lite TTS (preview) | 1.093 | 289.7 | 1269.9 | 0.91 | closed |
| Google | Gemini 3.1 Flash TTS (preview) | 1.812 | 1022.6 | 1220.6 | 0.78 | closed |
| Google | Chirp 3: HD voices | 1.5 | 1514.8 | 1061.8 | 0.69 | closed |
| Google | Gemini 2.5 Flash TTS | 0.906 | 7815.1 | 1076.6 | 0.86 | closed |
| Google | Gemini 2.5 Pro TTS | 1.812 | 11096.9 | 1037.8 | 0.88 | closed |
| Microsoft | MAI-Voice 2.1 | 1.1 |  |  |  | closed |
| Microsoft | MAI-Voice 2.1 Flash | 0.75 |  |  |  | closed |
| Microsoft | MAI-Voice-1 | 1.1 | 831.4 | 1027.8 |  | closed |
| Microsoft | Azure Neural voices | 0.75 | 192.0 | 1032.8 |  | closed |
| Microsoft | Azure HD voices | 1.1 | 184.6 | 1158.2 |  | closed |
| Microsoft | Azure Dragon HD Omni | 1.1 | 437.9 |  |  | closed |
| Amazon | Polly Generative | 1.5 | 224.5 | 1063.1 |  | closed |
| Amazon | Polly Neural | 0.8 | 183.6 | 897.9 |  | closed |
| Amazon | Polly Standard | 0.2 | 79.2 | 826.5 |  | closed |
| SpaceXAI (xAI) | SpaceXAI TTS | 0.75 | 247.3 | 1165.5 | 0.79 | closed |
| Mistral | Voxtral Mini TTS 3 | 0.65 | 524.3 | 1211.6 |  | closed |
| Mistral | Voxtral TTS |  | 578.1 | 1095.7 |  | closed |
| Alibaba | Qwen-Audio-3.1-TTS-Plus | 1.5 |  | 1358.9 |  | closed |
| Alibaba | Qwen-Audio-3.1-TTS-Flash |  |  |  |  | closed |
| Alibaba | Qwen-Audio-3.0-TTS-Plus | 1.0 |  | 1265.9 |  | closed |
| Alibaba | CosyVoice v3 Plus | 1.3 |  |  |  | closed |
| Alibaba | CosyVoice v3 Flash | 0.65 |  |  |  | closed |
| StepFun | StepAudio 3 TTS | 0.712 | 1668.7 | 1309.3 |  | closed |
| ByteDance (Volcengine) | Doubao Seed-TTS 3.0 | 1.125 |  |  |  | closed |
| ByteDance (Volcengine) | Doubao Seed-TTS 2.0 | 2.248 |  |  |  | closed |
| Tencent Cloud | TTS (premium voices) | 0.925 |  |  |  | closed |
| Hithink | Speech 2.6 |  | 2740.8 | 1085.9 |  | closed |
| Xiaomi | MiMo-V2.5-TTS |  | 2256.7 | 1050.3 |  | open weights |
| Ant Group | Ming-3.0-tts |  | 3653.1 | 1174.4 |  | open weights |
| Sarvam | Bulbul v4 Flash | 1.075 |  |  |  | closed |
| Sarvam | Bulbul v3 | 1.614 |  |  |  | closed |
| Typecast | SSFM 3.1 | 3.75 |  |  |  | closed |
| Typecast | SSFM 3.0 | 3.75 |  |  |  | closed |
| Gnani | Timbre v3.0 | 0.968 |  |  |  | closed |
| Gnani | Timbre v2.5 | 0.968 |  |  |  | closed |
| IBM | Watson Text to Speech (neural voices) | 1.06 |  |  |  | closed |
| Baidu | Streaming TTS (large-model voices) | 2.623 |  |  |  | closed |
| iFlytek | Super-humanoid TTS |  |  |  |  | closed |
| Yandex | SpeechKit v3 TTS |  |  |  |  | closed |
| Hexgrad | Kokoro 82M v1.0 |  | 945.2 | 1059.6 | 0.54 | open weights |
| Canopy Labs | Orpheus 3B |  |  |  |  | open weights |
| Resemble AI | Chatterbox Turbo |  |  |  |  | open weights |
| Resemble AI | Chatterbox |  |  | 1021.2 | 0.51 | open weights |
| Kyutai | Kyutai TTS 1.6B (en/fr) |  |  |  |  | open weights |
| Microsoft | VibeVoice-Realtime-0.5B |  |  |  |  | open weights |
| Alibaba | Qwen3-TTS 1.7B |  |  |  | 0.49 | open weights |
| Neuphonic | NeuTTS Air |  |  |  |  | open weights |
| NVIDIA | Magpie TTS Multilingual 357M |  |  | 1060.3 |  | open weights |
| Maya Research | Maya1 |  |  | 1047.4 |  | open weights |
| Gradium | Phonon |  |  | 1104.0 |  | open weights |
| MOSS AI | MOSS-TTS-2.0-Pro-Preview | 0.15 |  | 1310.0 |  | closed |

## Real-time Speech-to-Speech (S2S) Tracker

List price per conversation hour, time to first audio and quality scores for real-time speech-to-speech models across public benchmarks.

- Rows: 67. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/s2s/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/s2s.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/s2s.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/real-time-speech-to-speech-tracker

Summary of key columns, all 67 rows (all 55 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/s2s/) and the CSV):

| Provider | Model | USD per conversation hour | AA time to first audio (ms) | AA Big Bench Audio | Arena ELO | Type |
|---|---|---|---|---|---|---|
| Google | Gemini 4 Live (High) | 0.69 | 406 | 97.9 | 1014 | hosted |
| Google | Gemini Live 1 (High) | 0.69 | 549 | 96.9 | 1022 | hosted |
| Google | Gemini Live Duplex 1 (Medium) | 5.4 | 583 | 98.3 | 1106 | hosted |
| Google | Gemini 3.8 Live | 0.69 | 1177 | 91.7 | 1052 | hosted |
| Google | Gemini 3.8 Live Extended Thinking (High) | 0.69 | 1349 | 97.7 | 901 | hosted |
| Google | Gemini 3.1 Flash Live (Minimal) | 0.69 | 963 | 71.3 | 1064 | hosted |
| Google | Gemini 3.1 Flash Live (High) | 0.69 | 2986 | 96.6 | 1048 | hosted |
| Google | Gemini 2.5 Flash Native Audio | 0.69 | 635 | 68.6 |  | hosted |
| OpenAI | gpt-realtime-2.1 (High) | 2.88 | 1215 | 95.8 | 954 | hosted |
| OpenAI | gpt-realtime-2.1 (Minimal) | 2.88 | 972 | 86.8 | 958 | hosted |
| OpenAI | gpt-realtime-2.1-mini (Minimal) | 0.9 | 852 | 62.7 | 865 | hosted |
| OpenAI | gpt-realtime-2.1-mini (High) | 0.9 | 4283 | 74.7 |  | hosted |
| OpenAI | gpt-realtime-1.5 | 2.88 | 809 | 81.4 | 1000 | hosted |
| OpenAI | gpt-live-1.1 | 3.0 |  |  |  | hosted |
| OpenAI | gpt-live-1 (Sol, low) | 3.0 | 1236 | 89.0 | 962 | hosted |
| OpenAI | gpt-live-1 (Astra, medium) | 3.0 | 1343 | 90.1 | 950 | hosted |
| OpenAI | gpt-realtime-2 (High) | 2.88 | 1140 | 96.6 | 951 | hosted |
| OpenAI | gpt-realtime-2 (Minimal) | 2.88 | 1120 | 71.8 | 939 | hosted |
| OpenAI | gpt-realtime (Aug 2025) | 2.88 | 980 | 83.3 | 965 | hosted |
| OpenAI | gpt-realtime-mini (Oct 2025) |  | 805 | 63.6 | 946 | hosted |
| OpenAI | gpt-4o-mini-realtime (Dec 2024) |  | 1274 | 68.9 |  | hosted |
| Amazon | Nova 2.5 Sonic | 0.675 |  |  | 1044 | hosted |
| Amazon | Nova 2 Sonic | 0.675 | 1140 | 88.1 | 970 | hosted |
| xAI | Grok Voice 3.0 | 4.8 | 814 | 98.5 | 1059 | hosted |
| xAI | Grok Voice 2.0 | 4.8 |  |  |  | hosted |
| ElevenLabs | Eleven Realtime v1 Max | 4.8 | 567 | 98.8 | 983 | hosted |
| ElevenLabs | Eleven Realtime v1 Mini | 4.8 | 623 | 75.9 | 972 | hosted |
| Phonic | Phonic-1.1 (High) | 4.2 | 796 | 99.5 | 1038 | hosted |
| Phonic | Phonic-1 (High) | 4.2 | 612 | 98.9 | 1021 | hosted |
| Fish Audio | Realtime1-Mini | 1.2 | 1448 | 99.7 | 999 | hosted |
| Deepslate | Opal | 6.481 | 439 | 85.0 |  | hosted |
| Boson AI | Higgs Realtime | 0.489 | 1469 | 68.6 |  | hosted |
| Alibaba (Qwen) | Qwen Audio 3.1 Realtime Plus | 0.684 |  |  |  | hosted |
| Alibaba (Qwen) | Qwen Audio 3.1 Realtime Flash | 0.063 |  |  |  | hosted |
| Alibaba (Qwen) | Qwen Audio 3.0 Realtime Plus | 0.684 | 1540 | 99.2 | 804 | hosted |
| Alibaba (Qwen) | Qwen Audio 3.0 Realtime Flash | 0.063 | 1550 | 96.1 | 823 | hosted |
| Alibaba (Qwen) | Qwen3.8 Omni Flash Realtime | 0.054 |  |  |  | hosted |
| Alibaba (Qwen) | Qwen3.5 Omni Plus Realtime | 1.603 | 2643 | 98.7 | 844 | hosted |
| Alibaba (Qwen) | Qwen3.5 Omni Flash Realtime | 0.455 | 793 | 59.0 | 806 | hosted |
| Alibaba (Qwen) | Qwen3 Omni Flash Realtime | 0.511 | 883 | 56.8 |  | hosted |
| StepFun | StepAudio 3 Realtime | 5.847 | 8835 | 99.7 |  | hosted |
| StepFun | StepAudio 2.5 Realtime |  |  |  |  | hosted |
| StepFun | Step-Audio R1.1 Realtime |  | 1529 | 97.6 |  | hosted |
| ByteDance (Volcengine) | Doubao Realtime Voice | 2.159 |  |  |  | hosted |
| ByteDance (Volcengine) | Doubao Seed Realtime 1.0 | 1.799 |  |  |  | hosted |
| Zhipu (Z.ai) | GLM-Realtime-Flash | 1.619 |  |  |  | hosted |
| Zhipu (Z.ai) | GLM-Realtime-Air | 2.698 |  |  |  | hosted |
| LingX | LingX-Live-1 |  |  |  |  | hosted |
| Ant Group (inclusionAI) | Ming-3.0-audio-flash |  | 1121 | 99.8 |  | open |
| KRAFTON | Raon SpeechChat |  | 44 | 57.5 |  | open |
| Salesforce | SOV-Omni-1-Mini |  |  | 97.0 |  | open |
| NVIDIA | PersonaPlex 7B v1 |  |  | 19.1 |  | open |
| NVIDIA | Nemotron VoiceChat 11B |  |  | 27.0 |  | open |
| Kyutai | Moshi |  |  | 4.4 |  | open |
| Cofe AI | FLM-Audio |  |  | 16.0 |  | open |
| VITA-MLLM | Freeze-Omni |  |  | 33.4 |  | open |
| Alibaba (Qwen) | Qwen3-Omni-30B-A3B |  | 4816 | 58.7 |  | open |
| higurashi | Haru-4B |  |  |  |  | open |
| higurashi | Haru-122B-A10B-Preview |  |  |  |  | open |
| Adventists AI | Sophon-Realtime v2 29B |  |  |  |  | open |
| OpenBMB | MiniCPM-o 4.5 |  |  |  |  | open |
| StepFun | Step-Audio 2 mini |  |  |  |  | open |
| OpenAI | gpt-live-1.2 (Astra, high) | 3.0 | 1395 | 97.4 | 995 | hosted |
| Meta | Muse Realtime Voice | 1.2 | 877 | 98.4 | 1052 | hosted |
| Rime | Prism | 4.8 |  |  |  | hosted |
| Resia | Fullplex-1 | 1.5 |  |  |  | hosted |
| Smallest AI | Hydra v1.1 |  |  |  |  | hosted |

## Voice AI Funding Tracker (2026)

Every disclosed 2026 voice AI funding round, with amounts, lead investors, valuations, layer and source.

- Rows: 122. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/funding/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/funding.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/funding.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/voice-ai-funding-2026

Full table (122 rows):

| Company | Date announced | Round | Amount (USD M) | Lead investors | Layer | Category | Subcategory | HQ country | What they do | Source URL | Post-money valuation (USD B) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrowhead | 2026-01-07 | Seed | 3 | Stellaris Venture Partners | Apps | CX and contact center apps | Vertical: financial services | India | Voice AI sales agents for banks, NBFCs and fintechs | [m.economictimes.com](https://m.economictimes.com/tech/funding/voice-ai-firm-arrowhead-raises-3-million-in-a-round-led-by-stellaris-venture-partners/amp_articleshow/126378538.cms) |  |
| Tivara | 2026-01-08 | Seed | 3.6 | Not stated (Mischief; Day One Ventures; Y Combinator) | Apps | CX and contact center apps | Vertical: healthcare | US | Voice agents that answer patient calls for specialty medical groups | [businessinsider.com](https://www.businessinsider.com/tivara-y-combinator-healthcare-startup-raises-3-million-pitch-deck-2026-1) |  |
| Tucuvi | 2026-01-08 | Series A | 20 | Cathay Innovation; Kfund (Leadwind) | Apps | CX and contact center apps | Vertical: healthcare | Spain | Voice agent LOLA calls patients for follow-ups and care workflows | [tucuvi.com](https://www.tucuvi.com/news/tucuvi-raises-20m-series-a-to-accelerate-adoption-of-its-ai-care-management-platform-across-healthcare-organizations) |  |
| Applied Brain Research | 2026-01-12 | Seed | undisclosed | Two Small Fish Ventures | Hardware | Hardware | Chips | Canada | Edge chip (TSP1) for on-device speech recognition and TTS | [prnewswire.com](https://www.prnewswire.com/news-releases/applied-brain-research-closes-seed-funding-round-to-accelerate-edge-ai-voice-processing-302658022.html) |  |
| Deepgram | 2026-01-13 | Series C | 130 | AVP | Models | Speech models | STT and TTS | US | Speech-to-text and TTS APIs for voice agents | [techcrunch.com](https://techcrunch.com/2026/01/13/deepgram-raises-130m-at-1-3b-valuation-and-buys-a-yc-ai-startup/) | 1.3 |
| Parloa | 2026-01-15 | Series D | 350 | General Catalyst | Apps | CX and contact center apps | Horizontal CX agents | Germany | AI agent platform for enterprise customer service, voice first | [techcrunch.com](https://techcrunch.com/2026/01/15/parloa-triples-its-valuation-in-8-months-to-3b-with-350m-raise/) | 3 |
| Bolna | 2026-01-20 | Seed | 6.3 | General Catalyst | Platforms | Agent platforms | Voice agent builders | India | Voice agent orchestration platform for Indian languages | [techcrunch.com](https://techcrunch.com/2026/01/20/bolna-nabs-6-3-million-from-general-catalyst-for-its-india-focused-voice-orchestration-platform/) |  |
| Ringg AI | 2026-01-21 | Series A | 5.5 | Arkam Ventures | Platforms | Agent platforms | Voice agent builders | India | No-code multilingual voice agent platform | [entrackr.com](https://entrackr.com/snippets/voice-ai-startup-ringg-ai-raises-55-mn-in-series-a-funding-led-by-arkam-ventures-11017504) |  |
| CareBestie | 2026-01-22 | Seed | 4.4 | TLV Partners | Apps | CX and contact center apps | Vertical: healthcare | US | Voice calls that check on home health and hospice patients between visits | [calcalistech.com](https://www.calcalistech.com/ctechnews/article/bk77ickuzx) |  |
| LiveKit | 2026-01-22 | Series C | 100 | Index Ventures | Platforms | Infra and APIs | Real-time infra | US | Real-time voice and video infrastructure for AI agents | [techcrunch.com](https://techcrunch.com/2026/01/22/voice-ai-engine-and-openai-partner-livekit-hits-1b-valuation/) | 1 |
| Sipfront | 2026-01-26 | Seed | 2.1 | Airbridge Equity Partners; tecnet equity | Platforms | Testing and simulation | Testing and evals | Austria | Automated testing and monitoring for voice bots and telecom (EUR 1.8M) | [sipfront.com](https://sipfront.com/blog/2026/01/sipfront-secures-1.8m-seed-round/) |  |
| Zocks | 2026-01-26 | Series B | 45 | Lightspeed Venture Partners; QED Investors | Apps | Voice-first apps | Meeting assistants for financial advisors | US | AI assistant that turns financial advisor client conversations into data and tasks | [zocks.io](https://www.zocks.io/press/zocks-raises-45m-series-b-to-accelerate-ai-powered-automation-for-financial-advisors) |  |
| Decagon | 2026-01-28 | Series D | 250 | Coatue; Index Ventures | Apps | CX and contact center apps | Horizontal CX agents | US | Customer service AI agents across chat, email and voice | [siliconangle.com](https://siliconangle.com/2026/01/28/decagon-ai-raises-250m-4-5b-valuation-scale-ai-concierge-platform/) | 4.5 |
| ElevenLabs | 2026-02-04 | Series D | 500 | Sequoia Capital | Models | Speech models | TTS and voice platform | UK / US | Voice generation, dubbing and conversational agent platform | [techcrunch.com](https://techcrunch.com/2026/02/04/elevenlabs-raises-500m-from-sequioia-at-a-11-billion-valuation/) | 11 |
| Simple AI | 2026-02-10 | Seed | 14 | First Harmonic | Apps | CX and contact center apps | Vertical: D2C sales | US | Voice sales agents for direct-to-consumer brands | [usesimple.ai](https://www.usesimple.ai/blog/seed/) |  |
| Contented | 2026-02-11 | Seed | 2.5 | Altered Capital | Apps | Voice-first apps | Transcription and meeting notes | New Zealand | AI meeting transcription tool that converts recorded video and in-person meetings into structured compliance and business documents (NZD 4.1M) | [reseller.co.nz](https://www.reseller.co.nz/article/4130365/christchurch-startup-contented-raises-4-1m-in-funding.html) |  |
| Jump | 2026-02-20 | Series B | 80 | Insight Partners | Apps | Voice-first apps | Meeting assistants for financial advisors | US | AI meeting assistant and operating system for financial advisors | [jump.ai](https://jump.ai/press/series-b-announcement) |  |
| Quill Meetings | 2026-02-25 | Seed | 6.5 | Basis Set Ventures | Apps | Voice-first apps | Transcription and meeting notes | US | On-device meeting notes that grow into a personal AI chief of staff | [prnewswire.com](https://www.prnewswire.com/news-releases/quill-launches-sovereign-chief-of-ai-staff-agent-and-raises-6-5m-302696537.html) |  |
| Sandbar | 2026-03-10 | Series A | 23 | Adjacent; Kindred Ventures | Hardware | Hardware | Wearables | US | Stream, a voice note-taking and AI assistant ring | [techcrunch.com](https://techcrunch.com/2026/03/10/sandbar-secures-23m-series-a-for-its-ai-note-taking-ring/) |  |
| Taya | 2026-03-12 | Seed | 5 | MaC Venture Capital; Female Founders Fund | Hardware | Hardware | Wearables and recorders | US | AI necklace for short voice captures of the wearer only | [prnewswire.com](https://www.prnewswire.com/news-releases/taya-raises-5m-for-ai-jewelry-designed-to-capture-your-thoughts-not-the-room-302711918.html) |  |
| Wonderful | 2026-03-12 | Series B | 150 | Insight Partners | Apps | CX and contact center apps | Horizontal CX agents | Netherlands / Israel | Enterprise AI agents for customer service, deployed locally | [eu-startups.com](https://www.eu-startups.com/2026/03/amsterdam-based-enterprise-ai-agent-platform-wonderful-raises-e129-8-million-series-b-at-e1-7-billion-valuation/) | 2 |
| Reson8 | 2026-03-19 | Pre-seed | 5.8 | Balderton Capital | Models | Speech models | STT | Netherlands | Customisable speech recognition for European languages (EUR 5M) | [tech.eu](https://tech.eu/2026/03/19/reson8-collects-eur5m-to-develop-europe-focused-speech-ai/) |  |
| Granola | 2026-03-25 | Series C | 125 | Index Ventures | Apps | Voice-first apps | Transcription and meeting notes | UK | AI notepad that transcribes meetings without a bot, now a company-wide context layer | [granola.ai](https://www.granola.ai/blog/series-c) | 1.5 |
| Gnani.ai | 2026-03-31 | Series B | 10 | Aavishkaar Capital | Apps | CX and contact center apps | Horizontal CX agents | India | Multilingual voice AI for customer interactions, in-house speech stack | [entrepreneur.economictimes.indiatimes.com](https://entrepreneur.economictimes.indiatimes.com/news/funding/gnaniai-secures-10-million-in-series-b-funding-led-by-aavishkaar-capital/129925043) |  |
| Phonely | 2026-04-15 | Series A | 16 | Base10 Partners | Apps | CX and contact center apps | AI receptionists | US | AI phone agents and receptionists for businesses | [phonely.ai](https://www.phonely.ai/blogs/phonely-series-a-16m-funding) |  |
| Avoca | 2026-04-27 | Series B | undisclosed | Meritech Capital; General Catalyst | Apps | CX and contact center apps | Vertical: home services | US | AI voice and workflow agents that answer calls, book jobs and follow up on estimates for home service businesses ($125M+ total across Seed, Series A and Series B) | [prnewswire.com](https://www.prnewswire.com/news-releases/avoca-raises-125m-at-1b-valuation-to-power-americas-services-economy-with-ai-302753962.html) | 1 |
| Sierra | 2026-05-04 | Not stated | 950 | Tiger Global; GV | Apps | CX and contact center apps | Horizontal CX agents | US | Enterprise customer experience agents across voice and chat | [techcrunch.com](https://techcrunch.com/2026/05/04/sierra-raises-950m-as-the-race-to-own-enterprise-ai-gets-serious/) | 15+ |
| Mozart | 2026-05-08 | Pre-seed | 0.6 | Orbit Ventures | Apps | CX and contact center apps | Vertical: financial services | Uruguay | Voice agents for debt collection call centers in Latin America | [elobservador.com.uy](https://www.elobservador.com.uy/cafe-y-negocios/startup-uruguaya-que-usa-ia-cobrar-deudas-cerro-una-ronda-us-600000-y-apunta-expandirse-asia-y-africa-n6043367) |  |
| Vapi | 2026-05-12 | Series B | 50 | Peak XV Partners | Platforms | Agent platforms | Voice agent builders | US | Developer platform to build and run voice agents | [techcrunch.com](https://techcrunch.com/2026/05/12/vapi-hits-500m-valuation-as-amazon-ring-chose-its-ai-platform-over-40-rivals/) | ~0.5 |
| viaim (Future Intelligence) | 2026-05-12 | Series A+ | 14.5 | Transsion (strategic) | Hardware | Hardware | Wearables and recorders | China | AI earbuds that record, transcribe, translate and summarize meetings (about RMB 100M) | [news.qq.com](https://news.qq.com/rain/a/20260512A03L1Q00) |  |
| Kin Health | 2026-05-18 | Seed | 9 | Maveron | Apps | Voice-first apps | Clinical scribes | US | Patient-side notetaker that records doctor visits and lists next steps | [techcrunch.com](https://techcrunch.com/2026/05/18/kin-health-raises-9m-to-build-an-ai-notetaker-for-patients/) |  |
| OurMind | 2026-06-11 | Not stated | 2.4 | 4impact capital | Apps | Voice-first apps | Clinical scribes | Netherlands | AI scribe that turns consultations into clinical notes (EUR 2.1M) | [tech.eu](https://tech.eu/2026/06/11/ourmind-lands-eur21m-to-help-reduce-healthcare-workloads/) |  |
| Sarvam AI | 2026-06-15 | Series B | 300 | HCLTech | Models | Speech models | Full-stack lab with speech models | India | Full-stack Indian AI lab whose speech models (STT, TTS) transcribe 500K+ hours a month; $234M first close in June, rest confirmed in August filings | [sarvam.ai](https://www.sarvam.ai/announcing-series-b) | 1.5 |
| Bland | 2026-06-16 | Series C | 50 | Dell Technologies Capital | Platforms | Agent platforms | Voice agent builders | US | Voice agent platform with in-house models for long, complex calls | [prnewswire.com](https://www.prnewswire.com/news-releases/bland-surpasses-100m-funding-with-new-series-c-to-advance-voice-ai-for-complex-high-stakes-conversations-302801583.html) |  |
| Telepatia | 2026-06-17 | Series A | 33 | Andreessen Horowitz | Apps | Voice-first apps | Clinical scribes | Colombia | Ambient AI clinical scribe and clinical decision support platform for hospitals across Latin America | [a16z.com](https://a16z.com/announcement/investing-in-telepatia/) |  |
| Prosper AI | 2026-06-22 | Series A | 30 | Andreessen Horowitz | Apps | CX and contact center apps | Vertical: healthcare | US | Voice agents for healthcare admin: scheduling, billing, intake | [mobihealthnews.com](https://www.mobihealthnews.com/news/prosper-ai-secures-30m-scale-healthcare-voice-ai-agents) |  |
| Attention | 2026-06-23 | Series B | 30 | RTP Global | Apps | Voice-first apps | Sales call intelligence | US | AI for sales teams that acts on recorded calls: follow-ups, CRM updates, next steps | [globenewswire.com](https://www.globenewswire.com/news-release/2026/6/23/3315763/0/en/attention-raises-30m-series-b-to-build-the-ai-system-that-runs-revenue-teams-not-just-records-them.html) |  |
| Assort Health | 2026-06-24 | Series C | 120 | Menlo Ventures | Apps | CX and contact center apps | Vertical: healthcare | US | Voice AI agents for patient scheduling and intake | [prnewswire.com](https://www.prnewswire.com/news-releases/assort-health-raises-120-million-series-c-to-scale-largest-deployment-of-ai-agents-for-the-patient-journey-302808634.html) | 1.2 |
| Coval | 2026-06-24 | Series A | 28 | Norwest | Platforms | Testing and simulation | Testing and evals | US | Simulation, testing and monitoring for voice agents | [prnewswire.com](https://www.prnewswire.com/news-releases/coval-raises-28-million-series-a-to-define-safety-and-reliability-for-autonomous-voice-agents-302808740.html) |  |
| Kotoba | 2026-06-24 | Seed (extension) | 10 | Kindred Ventures | Models | Speech models | Speech-to-speech / full duplex | US / Japan | Proprietary Koto speech-to-speech, STT and TTS models for East Asian languages across cloud and on-device ($23M total raised) | [site.kotoba.tech](https://site.kotoba.tech/news/kotoba-raises-10m-to-build-the-voice-ai-platform-for-east-asia) |  |
| Pocket | 2026-06-29 | Seed | 11 | Accel | Hardware | Hardware | Wearables and recorders | US | Phone-mounted recorder that transcribes real-world conversations into notes and to-dos | [heypocket.com](https://heypocket.com/blog/pocket-raises-dollar11m-seed-round-to-build-the-ai-note-taker-for-the-real-world) |  |
| Gradium | 2026-07-09 | Seed (extension) | 30 | Not stated (Nvidia joined) | Models | Speech models | Low-latency voice models | France | Low-latency voice models, spun out of Kyutai (seed now $100M total) | [techcrunch.com](https://techcrunch.com/2026/07/09/paris-based-ai-voice-startup-gradium-raises-100m-seed-backed-by-nvidia/) |  |
| Nirva | 2026-07-09 | Seed | 8 | Lightspeed Venture Partners | Hardware | Hardware | Wearables and recorders | US | Always-on pendant that listens only to the wearer and turns speech into personal insights | [techcrunch.com](https://techcrunch.com/2026/10/22/nirva-raises-33m-for-a-pendant-that-only-listens-to-you/) |  |
| Rime | 2026-07-15 | Series A | 24 | M13 | Models | Speech models | TTS | US | TTS models trained on recorded conversational data | [techcrunch.com](https://techcrunch.com/2026/07/15/rime-picks-up-24m-series-a-to-help-enterprises-field-customer-calls/) |  |
| Fish Audio | 2026-07-28 | Seed | 52 | Coreline Ventures; Capital Today | Models | Speech models | TTS | US | Open and hosted voice generation models | [techcrunch.com](https://techcrunch.com/2026/07/28/fish-audio-raises-50m-seed-to-build-ai-voice-models-for-creators-and-enterprises/) |  |
| Encore AI | 2026-07-29 | Series A | 30 | Team8 | Apps | CX and contact center apps | Horizontal CX agents | Israel | Agents trained on customer calls, working by voice or text | [techcrunch.com](https://techcrunch.com/2026/07/29/encore-ai-raises-30m-to-build-ai-agents-that-learn-from-customer-calls/) |  |
| Smallest.ai | 2026-07-31 | Series A | 13 | Seligman Ventures | Models | Speech models | Speech-to-speech / full duplex | US / India | Small real-time speech models for voice agents | [techcrunch.com](https://techcrunch.com/2026/07/31/smallest-ai-raises-13m-to-build-ultra-fast-voice-ai-that-sounds-genuinely-human/) |  |
| MiiHealth AI | 2026-08-06 | Seed | 2.8 | Russell Glass (angel) | Apps | CX and contact center apps | Vertical: healthcare | US | Agent that calls patients before visits for a voice intake interview | [dealroom.co](https://dealroom.co/news/143387-miihealth-raises-2-8m-seed-to-automate-patient-intake-with-ai/) |  |
| Palona AI | 2026-08-17 | Series A | undisclosed | Not stated | Apps | CX and contact center apps | Vertical: restaurants | US | Voice ordering and operations AI for restaurants (total raised $20M) | [restauranttechnologynews.com](https://restauranttechnologynews.com/2026/08/palona-ai-expands-beyond-voice-ordering-with-new-restaurant-operations-platform-and-20-million-in-funding/) |  |
| Wispr | 2026-08-17 | Series B | 280 | Menlo Ventures | Apps | Voice-first apps | Dictation | US | Wispr Flow voice dictation app | [techcrunch.com](https://techcrunch.com/2026/08/17/wispr-raises-280m-at-2b-valuation-as-it-looks-beyond-dictation/) | 2 |
| Rezolv | 2026-08-18 | Series A | 12.5 | Norwest | Apps | CX and contact center apps | Vertical: financial services | India | AI voice agents for lending and debt collection | [entrackr.com](https://entrackr.com/news/norwest-leads-125-mn-series-a-round-in-ai-lending-tech-platform-rezolv-12391129) |  |
| HeyBreez | 2026-08-19 | Seed | 2.5 | Lunara Partners | Platforms | Infra and APIs | Call operations | US / Jordan / UAE | Operational layer for enterprise voice agents | [wamda.com](https://www.wamda.com/2026/08/voice-ai-startup-heybreez-raises-2-5-million-seed-round) |  |
| Willow Voice | 2026-08-23 | Seed | 4.2 | BoxGroup | Apps | Voice-first apps | Dictation | US | AI dictation app | [dealroom.co](https://dealroom.co/news/146403-willow-voice-raises-4-2m-seed-to-turn-voice-into-a-computer-interface/) |  |
| Ringg AI | 2026-08-25 | Series A (extension) | 10 | Peak XV Partners | Platforms | Agent platforms | Voice agent builders | India | No-code multilingual voice agent platform | [techcrunch.com](https://techcrunch.com/2026/08/25/indias-ringg-gets-backing-from-peak-xv-as-it-pushes-voice-ai-past-the-phone-call/) |  |
| Wonderful | 2026-09-02 | Series C | 550 | Insight Partners | Apps | CX and contact center apps | Horizontal CX agents | Netherlands / Israel | Enterprise AI agents, now an AI operating system | [techcrunch.com](https://techcrunch.com/2026/09/02/wonderful-more-than-doubles-its-valuation-to-5b-in-under-6-months/) | 5 |
| Creoir | 2026-09-04 | Seed | undisclosed | Gungnir Capital | Platforms | Embedded voice SDK | Embedded voice SDK | Finland | Offline, on-device voice interfaces for defence systems | [eu-startups.com](https://www.eu-startups.com/2026/09/oulu-based-creoir-secures-seed-funding-to-scale-voice-ai-for-defence-and-mission-critical-systems/) |  |
| Navana.ai | 2026-09-07 | Series A | 4.2 | Ronnie Screwvala | Models | Speech models | STT and speech models for Indian languages | India | On-premise voice AI and Indian-language speech models for BFSI | [entrackr.com](https://entrackr.com/snippets/voice-ai-startup-navanaai-raises-rs-40-cr-led-by-ronnie-screwvala-12501888) |  |
| nocall | 2026-09-11 | Series A | 5.2 | JAFCO; Archetype Ventures | Apps | CX and contact center apps | Horizontal CX agents | Japan | AI phone automation for enterprise call work (JPY 800M) | [thesaasnews.com](https://www.thesaasnews.com/news/nocall-inc-raises-800m-series-a) |  |
| Tandem Health | 2026-09-14 | Series B | 100 | Scaleup Europe Fund (EQT) | Apps | Voice-first apps | Clinical scribes | Sweden | AI medical scribe for European clinicians, expanding into clinic software | [tandemhealth.ai](https://tandemhealth.ai/resources/news/tandem-health-raises-100m-to-bring-european-healthcare-into-the-ai-era-led-by-the-scaleup-europe-fund-managed-by-eqt) |  |
| Nuance Labs | 2026-09-15 | Series A | 50 | Lightspeed Venture Partners | Models | Speech models | Speech-to-speech / full duplex | US | Full-duplex audiovisual model for real-time conversation | [geekwire.com](https://www.geekwire.com/2026/seattles-nuance-labs-raises-50m-to-give-ai-models-human-expression-and-nuance/) |  |
| Aristotle | 2026-09-16 | Seed | 5 | True Ventures | Apps | Voice-first apps | Education | US | Voice-first AI tutor for students aged 13 to 18 | [prnewswire.com](https://www.prnewswire.com/news-releases/aristotle-secures-5m-to-replace-the-chatbot-with-high-dosage-ai-tutoring-for-students-302880500.html) |  |
| Loora | 2026-09-16 | Series B | 22 | Union Tech Ventures | Apps | Voice-first apps | Education | Israel | AI English tutor built on spoken practice | [loora.com](https://www.loora.com/news/company-news/loora-raises-22m-funding) |  |
| Treble | 2026-09-17 | Series A-2 | 18 | Paladin Capital Group | Platforms | Testing and simulation | Testing and evals | Iceland | Acoustic simulation and synthetic audio data for voice AI and devices | [treble.tech](https://www.treble.tech/insights/18m-fundraising) |  |
| InTouchNow | 2026-09-21 | Seed | 3.1 | Ada Ventures | Apps | CX and contact center apps | Vertical: healthcare | UK | Voice agent that answers patient calls for NHS GP practices (GBP 2.3M) | [intouchnow.ai](https://intouchnow.ai/intouchnow-ai-raises-2-3-million-in-seed-funding/) |  |
| Heidi | 2026-09-22 | Series C + growth financing | 340 | Blackbird; General Catalyst (growth investment) | Apps | Voice-first apps | Clinical scribes | Australia | AI scribe and care partner for clinicians ($100M equity plus $240M growth investment) | [heidihealth.com](https://www.heidihealth.com/en-us/blog/heidi-secures-us340m-to-scale-agents-across-health-systems-globally) | 0.9 |
| OpenDebt | 2026-09-22 | Pre-seed | 1.3 | Not stated (Blackbird Ventures; Antler) | Apps | CX and contact center apps | Vertical: financial services | Australia | Voice AI agents for debt recovery (AUD 2M) | [cfotech.com.au](https://cfotech.com.au/story/opendebt-raises-aud-2-million-to-expand-ai-debt-recovery) |  |
| Sela | 2026-09-22 | Series A | undisclosed | Costanoa | Apps | CX and contact center apps | Vertical: financial services | US | Voice agents for mortgage sales ($21M total across 2024 seed and Series A) | [prnewswire.com](https://www.prnewswire.com/news-releases/selas-ai-agents-help-originate-1b-in-loans-per-month-company-raises-21m-302885941.html) |  |
| Clarion | 2026-09-25 | Seed | 10 | Accel | Apps | CX and contact center apps | Vertical: healthcare | US | Voice and text agents for medical practice front desks | [inforcapital.com](https://inforcapital.com/news/clarion-health-raises-10-million-seed-round-to-automate-patient-communications-with-conversational-ai/) |  |
| Klang | 2026-09-28 | Not stated | 1.5 | Johan Lenander (with others) | Apps | Voice-first apps | Transcription and meeting notes | Sweden | Conversation transcription with its own Swedish speech models (EUR 1.32M) | [eu-startups.com](https://www.eu-startups.com/2026/09/helsingborgs-conversation-ai-startup-klang-raises-e1-32-million-and-releases-open-speech-to-text-model-for-swedish/) |  |
| Modulate | 2026-09-28 | Not stated | 25 | Future Ventures | Models | Speech models | Voice understanding models | US | Voice intelligence: emotion, deepfake and scam detection | [techcrunch.com](https://techcrunch.com/2026/09/28/modulate-raises-25m-for-its-voice-models-and-analysis-suite/) |  |
| Mallow | 2026-09-30 | Not stated | 12.8 | Not stated (Balderton Capital; Daphni; Motier Ventures) | Hardware | Hardware | Devices | France | Screen-free voice AI speaker for children (EUR 11M) | [maddyness.com](https://www.maddyness.com/uk/2026/09/30/after-raising-e11-million-cedric-o-finally-unveils-mallow) |  |
| Relay | 2026-09-30 | Not stated | 36 | International Paper | Hardware | Hardware | Devices | US | Smart radios with voice AI for frontline workers | [siliconangle.com](https://siliconangle.com/2026/09/30/smart-radio-startup-relay-raises-36m-in-funding-to-help-businesses-capture-intelligence-from-frontline-workers/) |  |
| Deepslate | 2026-10-01 | Seed | 8.9 | 42CAP | Models | Speech models | Speech-to-speech / full duplex | Germany | Speech-to-speech models for European languages (EUR 7.7M) | [tech.eu](https://tech.eu/2026/10/01/deepslate-secures-eur77m-for-its-european-voice-ai-platform/) |  |
| Medow Health AI | 2026-10-01 | Seed (extension) | 2.3 | Not stated (existing shareholders) | Apps | CX and contact center apps | Vertical: healthcare | Australia | AI front desk that answers specialist clinic calls (AUD 3.5M) | [itbrief.com.au](https://itbrief.com.au/story/medow-health-ai-raises-aud-3-5-million-for-ai-front-desk) |  |
| Parakeet Health | 2026-10-01 | Series A | 10 | Canvas Ventures | Apps | CX and contact center apps | Vertical: healthcare | US | Patient access agents across phone and other channels | [prnewswire.com](https://www.prnewswire.com/news-releases/parakeet-health-raises-10-million-series-a-following-10x-growth-and-rapid-enterprise-adoption-302895793.html) |  |
| Good Tape | 2026-10-02 | Not stated | 0.7 | Nordic Makers | Apps | Voice-first apps | Transcription and meeting notes | Denmark | AI transcription for journalists and researchers, EU-hosted (EUR 600K) | [eu-startups.com](https://www.eu-startups.com/2026/10/copenhagens-good-tape-raises-e600k-from-nordic-makers-to-complete-management-buy-out-zendesk-co-founder-joins-board/) |  |
| Flai | 2026-10-06 | Series A | 27 | Base10 Partners | Apps | CX and contact center apps | Vertical: auto dealers | US | AI for car dealerships, starting with phone calls | [techcrunch.com](https://techcrunch.com/2026/10/06/flais-ai-dealership-software-is-booking-50000-appointments-per-month/) |  |
| Vocca | 2026-10-06 | Series A | 20 | Norrsken VC | Apps | CX and contact center apps | Vertical: healthcare | US / France | AI phone assistant for medical practices | [vocca.com](https://vocca.com/en/resources/blog/vocca-raises-20m-series-a-led-by-norrsken-vc) |  |
| Apero | 2026-10-07 | Series A | 5 | Now Book It (Valsoft) | Apps | CX and contact center apps | Vertical: restaurants | Canada | Restaurant reservations with a bilingual AI phone receptionist | [aperoreserve.com](https://aperoreserve.com/en/blog/apero-secures-5m-series-a) |  |
| Desible.ai | 2026-10-07 | Seed plus | 3.4 | Prime Venture Partners | Apps | CX and contact center apps | Vertical: financial services | India | Agent workflows for BFSI, starting with voice (INR 32 crore) | [entrackr.com](https://entrackr.com/snippets/agentic-ai-startup-desibleai-raises-rs-32-cr-led-by-prime-venture-partners-12632530) |  |
| VoicePatrol | 2026-10-12 | Not stated | 3.4 | GapMinder | Apps | Voice security and moderation | Voice security and analysis | Romania | Real-time voice chat moderation for games | [romania-insider.com](https://www.romania-insider.com/business/romanian-founded-voicepatrol-raises-usd-34-million-international) |  |
| Suki | 2026-10-13 | Series E | 90 | Not stated (new: Healthier Capital, Crosslink, Hercules) | Apps | Voice-first apps | Clinical scribes | US | Ambient clinical documentation and voice assistant for clinicians | [suki.ai](https://www.suki.ai/press-releases/suki-secures-90-million-to-build-and-scale-ai-agents-for-health-systems-and-health-tech-companies/) |  |
| Hunar.AI | 2026-10-19 | Series A | 4.2 | Blume Ventures | Apps | Voice-first apps | Voice interviews | India | Voice agents that call and screen frontline job applicants in 20+ languages (INR 40 crore) | [inc42.com](https://inc42.com/buzz/hunar-raises-%E2%82%B940-cr-to-scale-agentic-ai-for-frontline-hiring/) |  |
| Tolan | 2026-10-19 | Not stated | 30 | Union Square Ventures | Apps | Voice-first apps | Companion | US | Voice-first AI companion app | [techcrunch.com](https://techcrunch.com/2026/10/19/tolan-snags-30m-for-its-ai-companion-that-helps-users-navigate-life/) |  |
| Otter.ai | 2026-10-20 | Growth financing (non-equity) | 320 | General Catalyst Customer Value Fund | Apps | Voice-first apps | Transcription and meeting notes | US | AI notetaker and meeting agents built on in-house ASR | [otter.ai](https://otter.ai/blog/general-catalyst-backs-otter-ais-voice-ai-ambitions-with-320m-growth-investment) |  |
| Karta AI | 2026-10-22 | Seed | 3 | PeerCapital; Cedar Hill Capital | Apps | CX and contact center apps | Vertical: financial services | India | Inbound voice agents for banks, lenders and insurers | [entrackr.com](https://entrackr.com/snippets/voice-ai-platform-karta-ai-raises-3-mn-in-seed-round-led-by-peercapital-and-cedar-hill-12705952) |  |
| Nirva | 2026-10-22 | Pre-Series A | 25 | Not stated | Hardware | Hardware | Wearables and recorders | US | Always-on pendant that listens only to the wearer and turns speech into personal insights | [techcrunch.com](https://techcrunch.com/2026/10/22/nirva-raises-33m-for-a-pendant-that-only-listens-to-you/) |  |
| Broccoli | 2026-10-28 | Series A and B | 52 | Khosla Ventures | Apps | CX and contact center apps | Vertical: home services | US | Voice agents that answer calls and book jobs for home services | [newswire.com](https://www.newswire.com/news/broccoli-raises-52m-led-by-khosla-ventures-to-help-home-services-businesses) |  |
| Phonic | 2026-10-29 | Series A | 27.5 | First Round Capital | Models | Speech models | Speech-to-speech / full duplex | US | Speech-to-speech model for voice agents | [phonic.ai](https://phonic.ai/blog/phonic-1) |  |
| Ares Intelligence | 2026-10-30 | Not stated | 3.4 | Not stated (Creandum; Lakestar) | Apps | Voice-first apps | Voice interviews | UK | Voice AI interviewer that maps where companies can use AI (EUR 2.9M) | [eu-startups.com](https://www.eu-startups.com/2026/10/exclusive-londons-ares-intelligence-raises-e2-6-million-to-turn-employee-insights-into-ai-adoption-plans/) |  |
| Guava | 2026-11-02 | Seed | 12.5 | Acrew Capital | Platforms | Agent platforms | Voice agent builders | US | Full-stack developer platform for voice agents | [businesswire.com](https://www.businesswire.com/news/home/20261102236960/en/Guava-Lands-%2412.5-Million-to-Tackle-Voice-AIs-Real-world-Growing-Pains) |  |
| Primordial Labs | 2026-11-10 | Series A | 18 | Ballistic Ventures | Apps | Voice-first apps | Industrial voice assistants | US | Spoken commands for military sensors, radios and drones | [prnewswire.com](https://www.prnewswire.com/news-releases/primordial-labs-raises-18m-series-a-to-scale-natural-language-command-and-control-302934229.html) |  |
| Helix | 2026-11-11 | Pre-seed | 6.2 | Chicago Ventures | Platforms | Voice verification SDK | Voice security and analysis | US | On-device voice check for human verification and age | [techcrunch.com](https://techcrunch.com/2026/11/11/siri-co-founder-backs-helix-for-its-voice-id-tech/) |  |
| Numa | 2026-11-16 | Series C | 45 | Blue Cloud Ventures | Apps | CX and contact center apps | Vertical: auto dealers | US | AI for dealerships that answers calls and texts | [prnewswire.com](https://www.prnewswire.com/news-releases/numa-triples-arr-raises-45m-series-c-to-run-the-entire-dealership-302940271.html) |  |
| Huling | 2026-11-17 | Seed | 1.4 | Not stated | Hardware | Hardware | Wearables and recorders | China | AI voice ring that records thoughts and turns them into transcripts and to-dos (RMB 10M+ level) | [news.pedaily.cn](https://news.pedaily.cn/202611/571958.shtml) |  |
| Memoket (Suisheng Technology) | 2026-11-17 | Pre-Series A | 4.4 | Not stated (NexTide Capital; Alpha Startups) | Hardware | Hardware | Wearables and recorders | China | Clip-on wearable that records real-world conversations for later search (about RMB 30M) | [eu.36kr.com](https://eu.36kr.com/en/p/4072342767047814) |  |
| Wilco | 2026-11-20 | Not stated | 2.9 | Samaipata | Apps | CX and contact center apps | Vertical: healthcare | Spain | Voice and messaging agents for clinic patient follow-up (EUR 2.5M) | [eu-startups.com](https://www.eu-startups.com/2026/11/madrid-based-wilco-secures-e2-5-million-to-scale-its-ai-patient-follow-up-platform-across-europe/) |  |
| Laronix | 2026-11-23 | Pre-Series A | 3.3 | Not stated (Seefeld Investors; 12 Ventures) | Hardware | Hardware | Medical voice device | Australia | Artificial larynx device and voice restoration from 10 seconds of audio (AUD 5M) | [startupdaily.net](https://www.startupdaily.net/topic/funding/brisbane-medtech-lands-5-million-pre-series-a-to-give-patients-back-their-lost-voices/) |  |
| Sierra | 2026-11-23 | Series F | 1750 | Greenoaks; Lightspeed Venture Partners | Apps | CX and contact center apps | Horizontal CX agents | US | Enterprise customer experience agents across voice and chat | [techcrunch.com](https://techcrunch.com/2026/11/23/sierra-doubles-valuation-to-30b-within-six-months-as-demand-for-ai-in-cx-takes-off/) | 30 |
| elbic | 2026-11-25 | Pre-seed | 3 | Repeat Ventures | Models | Speech models | Speech-to-speech / full duplex | Germany | Sovereign European speech models for telcos and contact centers (EUR 2.7M) | [eu-startups.com](https://www.eu-startups.com/2026/11/yc-backed-elbic-raises-e2-7-million-to-keep-european-customer-calls-off-us-servers-with-sovereign-voice-ai/) |  |
| Mawj | 2026-11-26 | Series A | undisclosed | SEEDRA Ventures | Apps | CX and contact center apps | Horizontal CX agents | Saudi Arabia | Voice agents for customer service in Saudi and Gulf Arabic dialects (lead invested SAR 7M) | [fwdstart.me](https://www.fwdstart.me/p/saudi-ai-startup-mawj-raises-series-a-as-customer-service-competition-grows) |  |
| Domu | 2026-11-30 | Series A | 15 | Standard Capital; Canaan Capital | Apps | CX and contact center apps | Vertical: financial services | US | Voice agents for collections and servicing calls at banks and BNPL lenders | [linkedin.com](https://www.linkedin.com/posts/y-combinator_domu-yc-s24-is-building-an-ai-workforce-activity-7533201262956298240-XDTC) |  |
| Arto AI | 2026-12-01 | Seed | undisclosed | Mashup Ventures | Apps | Voice-first apps | Industrial voice assistants | South Korea | On-device voice agents for aircraft and defense maintenance in high-noise sites | [en.sedaily.com](https://en.sedaily.com/business/2026/12/01/mashup-ventures-backs-industrial-voice-ai-startup-arto-ai) |  |
| VMonster | 2026-12-01 | Not stated | undisclosed | Krafton (strategic) | Apps | CX and contact center apps | Horizontal CX agents | South Korea | Phone voice agents for bookings, inquiries and outbound surveys | [en.sedaily.com](https://en.sedaily.com/business/2026/12/01/krafton-invests-in-voice-ai-startup-vmonster) |  |
| Khal | 2026-12-01 | Seed | 1.8 | Big Bets | Apps | CX and contact center apps | Horizontal CX agents | Brazil | Voice and omnichannel AI agents for enterprise contact centers in Brazil, priced per resolved outcome (BRL 10M) | [khal.ai](https://khal.ai/en/newsroom/2026-12-01-khal-rodada-seed-big-bets) |  |
| Tacit | 2026-12-01 | Not stated | 68.5 | Celesta Capital | Hardware | Hardware | Wearables | US | Silent-speech headphones that use low-power radio sensors to turn silently mouthed words into text, commands or synthesized voice ($93.5M total raised) | [insidebci.com](https://insidebci.com/market/2026-12-03-tacit-93-5-million-silent-speech-headphones-radio-sensing-benster-wilson-braingate/) |  |
| Roger Healthcare | 2026-12-03 | Series A | 30 | M13 | Apps | Voice-first apps | Clinical scribes | US | Ambient AI scribe and coding for home health visits | [rogerhealthcare.com](https://www.rogerhealthcare.com/blog/roger-healthcare-raises-30m-to-give-clinicians-their-evenings-back) |  |
| Blunetic | 2026-12-03 | Pre-seed | 0.8 | Haatch | Apps | CX and contact center apps | AI receptionists | UK | AI receptionist and customer support agents that answer calls and messages 24/7 for UK small businesses (GBP 585K) | [blunetic.co.uk](https://blunetic.co.uk/news/blunetic-raises-585k-from-haatch) |  |
| Channel Corporation | 2026-12-03 | Growth | 22.7 | Not stated | Apps | CX and contact center apps | Horizontal CX agents | South Korea | Customer service platform Channel Talk with chat agent Alf and phone voice AI agent Voice Alf (KRW 30B) | [en.sedaily.com](https://en.sedaily.com/business/2026/12/03/channel-corp-raises-30-billion-won-to-expand-global-business) |  |
| Tuner | 2026-12-07 | Pre-seed | 1.5 | Alchemist | Platforms | Testing and simulation | Testing and evals | UK | Testing and production monitoring for voice agents | [usetuner.ai](https://usetuner.ai/blog/tuner-raises-1.5m-to-help-companies-build-voice-agents-people-can-count-on) |  |
| Color | 2026-12-07 | Seed | 10 | NFX | Apps | Voice-first apps | Personal assistant | US | Proactive voice-first personal AI assistant that anticipates tasks across email, calendars and apps ($12.5M total raised) | [unite.ai](https://www.unite.ai/color-12-5-million-seed-proactive-ai-assistant/) |  |
| Donna | 2026-12-08 | Series A | 12 | Newion | Apps | Voice-first apps | Field sales assistant | Belgium | Voice-first assistant that briefs field sellers and updates the CRM after visits | [askdonna.com](https://www.askdonna.com/blog/donna-raises-12-million-in-series-a-funding-to-bring-ai-to-field-sales-teams-worldwide) |  |
| Lychee AI (Pimei Technology) | 2026-12-08 | Angel plus | undisclosed | MetaX; Futeng Capital | Models | Speech models | TTS | China | Small speech models built to run on low-cost chips (tens of millions of RMB) | [eu.36kr.com](https://eu.36kr.com/zh/p/4103077275158280) |  |
| Blynt | 2026-12-09 | Pre-seed | 6 | Daphni | Platforms | Infra and APIs | Model training and deployment | France | Platform to post-train open speech models and run them as APIs | [blynt.ai](https://blynt.ai/press) |  |
| Familiar Labs | 2026-12-09 | Pre-seed | undisclosed | Not stated | Models | Speech models | Speech-to-speech / full duplex | US | Full-duplex speech models for outbound voice agents, with a recipe to turn open-source text LLMs into duplex speech models | [bmwiventures.com](https://www.bmwiventures.com/news/voice-interactions-that-feel-familiar-why-we-invested-in-familiar-labs) |  |
| Digloss | 2026-12-10 | Series A | 1.9 | Nissay Capital | Apps | CX and contact center apps | Vertical: B2B sales calls | Japan | AI that makes outbound B2B sales calls and gets past reception (JPY 300M) | [dgloss.co.jp](https://dgloss.co.jp/19864/) |  |
| Zoomlogi | 2026-12-10 | Seed and Series A | 28 | Flare Capital Partners; General Catalyst | Apps | CX and contact center apps | Vertical: logistics | US | AI voice and support agents that call couriers, warehouses and patients to manage critical healthcare shipments | [zoomlogi.com](https://www.zoomlogi.com/writing/zoomlogi-emerges-from-stealth-with-28m-and-the-ai-operating-system-for-critical-shipments) |  |
| Vaani AI Research | 2026-12-14 | Strategic | 1 | Bajaj Finance (Finserv Intelligence) | Models | Speech models | Speech-to-speech / full duplex | India | Full-duplex multilingual speech models and enterprise voice agent orchestration across 22+ Indian languages | [enterpriseai.economictimes.indiatimes.com](https://enterpriseai.economictimes.indiatimes.com/news/industry/bajaj-finance-invests-1-mn-in-vaani-ai-research-for-multilingual-voice-ai/136778802) |  |
| Arul Health | 2026-12-15 | Pre-seed | 2.1 | Redesign Health | Apps | CX and contact center apps | Vertical: healthcare | US | AI care navigator that helps patients handle appointments, billing, financial aid and rides by phone and text | [arulhealth.com](https://arulhealth.com/blog/arul-health-raises) |  |
| One100 | 2026-12-16 | Pre-seed | 2.2 | Not stated | Apps | CX and contact center apps | Vertical: healthcare | Austria | AI phone assistant that answers patient calls, books appointments and handles prescriptions for clinics and hospitals (EUR 2M) | [diemacher.at](https://diemacher.at/von-0-auf-120-kunden-in-zehn-monaten-die-hokify-gruender-holen-2-mio-euro-fuer-ihre-gesundheits-ki-one100/) |  |
| SuperDial | 2026-12-16 | Series B | 38.5 | N47 | Apps | CX and contact center apps | Vertical: healthcare | US | Healthcare voice AI agents that call insurers for benefits verification, prior authorization and claims follow-up (equity and venture debt) | [techfundingnews.com](https://techfundingnews.com/n47-leads-38-5m-series-b-for-superdials-healthcare-ai-agents-to-cut-insurance-calls/) |  |
| Ellipsis Health | 2026-12-17 | Series B | 70 | CVS Health Ventures; Salesforce | Apps | CX and contact center apps | Vertical: healthcare | US | Voice AI care management agent Sage that calls patients for post-discharge follow-up, chronic care and care navigation | [fiercehealthcare.com](https://www.fiercehealthcare.com/finance/ellipsis-health-raises-70m-series-b-backed-cvs-health-ventures-and-salesforce-expand-ai) |  |

## Real-time Voice Agent Platforms Tracker

Platform fees, estimated all-in cost per minute, latency and quality scores for voice agent platforms across public benchmarks.

- Rows: 34. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/voice-agents/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/voice-agents.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/voice-agents.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/real-time-voice-agent-platforms-tracker

Summary of key columns, all 34 rows (all 39 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/voice-agents/) and the CSV):

| Provider | Platform | Category | Price display | Est. all-in per min (USD) | Benchmarks covered |
|---|---|---|---|---|---|
| ElevenLabs | ElevenLabs Agents | Hosted platform | $0.08/min + LLM | 0.1 | 8 |
| Retell AI | Retell AI | Hosted platform | $0.055/min + models | 0.134 | 7 |
| Vapi | Vapi | Hosted platform | $0.05/min + models | 0.13 | 6 |
| Cartesia | Cartesia Managed Agents | Hosted platform | $0.03/min + LLM | 0.06 | 4 |
| LiveKit | LiveKit Agents / Cloud | Orchestration framework | $0.01/min cloud + models | 0.06 | 4 |
| Daily | Pipecat / Pipecat Cloud | Orchestration framework | $0.01/min cloud + models | 0.06 | 3 |
| Telnyx | Telnyx AI Agents | Telephony-native | $0.05/min + LLM/carrier | 0.06 | 3 |
| Bland AI | Bland AI | Hosted platform | $0.14/min all-in | 0.14 | 3 |
| PolyAI | PolyAI Agent Studio | Enterprise CX | $0.20/min self-serve (Custom ent.) | 0.2 | 3 |
| Phonic | Phonic | Hosted platform | $0.07/min all-in | 0.07 | 2 |
| Deepgram | Deepgram Voice Agent API | Hosted platform | $0.075/min all-in | 0.075 | 2 |
| Fish Audio | Fish Agent Platform | Hosted platform | $0.07/min list + phone | 0.08 | 2 |
| Smallest AI | Smallest AI Atoms | Hosted platform | $0.01/min + models | 0.12 | 2 |
| Cisco | Cisco Webex AI Agent | Enterprise CX | Custom |  | 2 |
| Resia | Fullplex 1 | Hosted platform | $0.025/min + LLM | 0.04 | 1 |
| Ultravox (Inworld) | Ultravox Realtime | Hosted platform | $0.05/min all-in | 0.05 | 1 |
| Aetheron | Aetheron Forge | Enterprise CX | Custom ($1,500/mo pilot) |  | 1 |
| Avartha | Ava Zero | Hosted platform | Custom / beta |  | 1 |
| Crescendo | Crescendo | Enterprise CX | Custom |  | 1 |
| Cresta | Cresta AI Agent | Enterprise CX | Custom |  | 1 |
| Decagon | Decagon | Enterprise CX | Custom |  | 1 |
| Dialpad | Dialpad AI Agent | Enterprise CX | Custom |  | 1 |
| Giga | Giga | Enterprise CX | Custom |  | 1 |
| Intercom | Intercom Fin Voice | Enterprise CX | Custom |  | 1 |
| Parloa | Parloa | Enterprise CX | Custom |  | 1 |
| Pine AI | Pine Voice 1.0 | Hosted platform | Custom |  | 1 |
| Regal | Regal AI Agents | Enterprise CX | Custom |  | 1 |
| Sierra | Sierra | Enterprise CX | Custom |  | 1 |
| Synthflow | Synthflow | Enterprise CX | Custom |  | 1 |
| Talkdesk | Talkdesk Autopilot | Enterprise CX | Custom |  | 1 |
| Bolna | Bolna | Hosted platform | From $0.04/min | 0.04 | 0 |
| Millis AI | Millis AI | Hosted platform | $0.02/min + models | 0.06 | 0 |
| Twilio | Twilio ConversationRelay | Telephony-native | $0.07/min + Voice + LLM | 0.1 | 0 |
| Vocode | Vocode Core | Orchestration framework | Open source (hosted Custom) |  | 0 |

## Open-Weight Voice Models Tracker

License, commercial use, model size, streaming support and benchmark scores for open-weight STT, TTS, speech-to-speech, VAD and turn detection models.

- Rows: 86. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/open-weight/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/open-weight.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/open-weight.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/open-weight-voice-models-tracker

Summary of key columns, all 86 rows (all 49 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/open-weight/) and the CSV):

| Category | Provider | Model | Parameters | License | Commercial use | Streaming |
|---|---|---|---|---|---|---|
| STT / ASR | Mistral | Voxtral Mini 4B Realtime 2602 | 4B (4.43B) | Apache 2.0 | Yes | Native streaming (causal encoder), delay configurable 240 ms to 2,400 ms |
| STT / ASR | NVIDIA | Nemotron Speech Streaming EN 0.6B | 0.6B | NVIDIA Open Model License | Yes | Native streaming, chunk sizes 80 to 1,120 ms |
| STT / ASR | NVIDIA | Nemotron 3.5 ASR Streaming 0.6B | 0.6B | OpenMDW 1.1 | Yes | Native streaming, configurable chunk sizes |
| STT / ASR | Kyutai | STT 1B en/fr | 1B | CC-BY 4.0 | Yes | Native streaming, 500 ms delay, semantic VAD |
| STT / ASR | Kyutai | STT 2.6B en | 2.6B | CC-BY 4.0 | Yes | Native streaming, 2.5 s delay |
| STT / ASR | Moonshine AI | Moonshine Streaming Tiny | 44M | MIT | Yes | Native streaming, sliding-window encoder, on-device |
| STT / ASR | Moonshine AI | Moonshine Streaming Small | 140M | MIT | Yes | Native streaming, sliding-window encoder, on-device |
| STT / ASR | Moonshine AI | Moonshine Streaming Medium | 266M | MIT | Yes | Native streaming, sliding-window encoder, on-device |
| STT / ASR | NVIDIA | Parakeet Realtime EOU 120M v1 | 120M | NVIDIA Open Model License | Yes | Native streaming, emits end-of-utterance token |
| STT / ASR | Fermion Research | Phonon-2 (local live) | 0.6B quant. | CC-BY 4.0 | Yes | Live mode re-decodes segments (derived from Parakeet TDT 0.6B v3) |
| STT / ASR | Vosk (Alpha Cephei) | Vosk streaming models (Kaldi) | Small to large | Apache 2.0 | Yes | Native streaming |
| STT / ASR | OpenAI | Whisper large-v3-turbo | 809M | MIT | Yes | Offline 30 s windows (chunked streaming in community servers) |
| STT / ASR | OpenAI | Whisper large-v3 | 1.55B | Apache 2.0 | Yes | Offline 30 s windows (chunked streaming in community servers) |
| STT / ASR | NVIDIA | Parakeet TDT 0.6B v2 | 0.6B | CC-BY 4.0 | Yes | Offline (buffered streaming in NeMo) |
| STT / ASR | NVIDIA | Parakeet TDT 0.6B v3 | 0.6B | CC-BY 4.0 | Yes | Offline (buffered streaming in NeMo) |
| STT / ASR | NVIDIA | Canary 1B v2 | 1B | CC-BY 4.0 | Yes | Offline |
| STT / ASR | Alibaba (Qwen) | Qwen3-ASR 1.7B | 1.7B | Apache 2.0 | Yes | Offline and streaming (vLLM) |
| STT / ASR | Alibaba (Qwen) | Qwen3-ASR 0.6B | 0.6B | Apache 2.0 | Yes | Offline and streaming (vLLM) |
| STT / ASR | Alibaba (FunAudioLLM) | SenseVoiceSmall | 234M | FunASR Model License | Custom license | Offline, very fast (vendor: 70 ms to process 10 s of audio) |
| STT / ASR | FireRedTeam | FireRedASR2-AED | Not stated | Apache 2.0 | Yes | Offline |
| TTS | Hexgrad | Kokoro 82M v1.0 | 82M | Apache 2.0 | Yes | Chunked (segment-level) |
| TTS | Resemble AI | Chatterbox Turbo | 350M | MIT | Yes | Streaming |
| TTS | Resemble AI | Chatterbox | 0.5B | MIT | Yes | Streaming |
| TTS | Canopy Labs | Orpheus 3B | 3B | Apache 2.0 | Yes | Streaming (SNAC decode) |
| TTS | Alibaba (FunAudioLLM) | CosyVoice 2 0.5B | 0.5B | Apache 2.0 | Yes | Bi-streaming |
| TTS | Alibaba (FunAudioLLM) | Fun-CosyVoice 3 0.5B | 0.5B | Apache 2.0 | Yes | Bi-streaming |
| TTS | Fish Audio | OpenAudio S1 mini | 0.5B | CC-BY-NC-SA 4.0 | No | Streaming supported |
| TTS | Sesame | CSM 1B | 1B | Apache 2.0 | Yes | Frame-by-frame (Mimi) |
| TTS | Nari Labs | Dia 1.6B | 1.6B | Apache 2.0 | Yes | Not streaming (dialogue) |
| TTS | SparkAudio | Spark-TTS 0.5B | 0.5B | CC-BY-NC-SA 4.0 | No | Not streaming |
| TTS | SWivid | F5-TTS | 336M | CC-BY-NC 4.0 | No | Not streaming (flow matching) |
| TTS | Coqui | XTTS v2 | 467M | Coqui Public Model License | No | Streaming inference supported |
| TTS | Rhasspy (Piper) | Piper voices | 15M to 30M per voice | MIT (voices) | Yes | Fast on-device synthesis |
| TTS | Microsoft | VibeVoice-Realtime-0.5B | 0.5B | MIT | Yes | Streaming text input |
| TTS | Kyutai | Kyutai TTS 1.6B (en/fr) | 1.8B | CC-BY 4.0 | Yes | Streaming text in, audio out |
| TTS | Alibaba (Qwen) | Qwen3-TTS 1.7B | 1.7B | Apache 2.0 | Yes | Streaming (dual-track) |
| TTS | Alibaba (Qwen) | Qwen3-TTS 0.6B | 0.6B | Apache 2.0 | Yes | Streaming (dual-track) |
| TTS | Neuphonic | NeuTTS Air | 0.7B | Apache 2.0 | Yes | Streaming (llama.cpp example) |
| TTS | Maya Research | Maya1 | 3.3B | Apache 2.0 | Yes | Streaming (SNAC) |
| TTS | NVIDIA | Magpie TTS Multilingual 357M | 364M | NVIDIA Open Model License | Yes | Streaming (Riva / NIM) |
| TTS | Zyphra | Zonos v0.1 transformer | 1.6B | Apache 2.0 | Yes | Not streaming |
| TTS | Zyphra | ZONOS3-Mini | 0.9B (100M active) | Apache 2.0 | Yes | Streaming output |
| TTS | OpenBMB | VoxCPM2 | 2B | Apache 2.0 | Yes | Real-time streaming |
| TTS | Mistral | Voxtral 4B TTS 2603 | 4B | CC-BY-NC 4.0 | No | Streaming and batch |
| TTS | Gradium | Phonon (13.3M en) | 13.3M | CC-BY-NC 4.0 | No | On-device |
| TTS | Ant Group (inclusionAI) | Ming-3.0-tts 0.5B | 0.5B | MIT | Yes | Not stated |
| TTS | Boson AI | Higgs TTS 3 4B | 4B | Boson Higgs TTS 3 Research and Non-Commercial License | No | Streaming (SSE) |
| TTS | IndexTeam (bilibili) | IndexTTS-2 | Not stated | bilibili Model Use License | Custom license | Not streaming |
| TTS | KittenML | Kitten TTS 2 | Not stated | Stellon Labs Community License | Limited | On-device |
| TTS | Cloudy | Caramel-2 | 1.1B | Apache 2.0 | Yes | Offline (Apple Silicon MLX) |
| S2S / voice-to-voice | Kyutai | Moshi | 7.7B | CC-BY 4.0 | Yes | Full-duplex, real-time |
| S2S / voice-to-voice | Kyutai | Hibiki-Zero (3B) | 3B | CC-BY-NC-SA 4.0 | No | Simultaneous translation |
| S2S / voice-to-voice | Kyutai | Hibiki (2B) | 2B | CC-BY 4.0 | Yes | Simultaneous translation |
| S2S / voice-to-voice | Meta | SeamlessStreaming | Not stated | CC-BY-NC 4.0 | No | Simultaneous translation |
| S2S / voice-to-voice | Fixie (Ultravox) | Ultravox v0.6 Llama 3.1 8B | 8B | MIT | Yes | Speech in, text out (pair with TTS) |
| S2S / voice-to-voice | Alibaba (Qwen) | Qwen2.5-Omni-7B | 10.7B | Apache 2.0 | Yes | Streaming output, chunked input |
| S2S / voice-to-voice | Alibaba (Qwen) | Qwen3-Omni-30B-A3B | 30B (3B active) | Apache 2.0 | Yes | Streaming speech output |
| S2S / voice-to-voice | OpenBMB | MiniCPM-o 4.5 | 9B | Apache 2.0 | Yes | Full-duplex live streaming |
| S2S / voice-to-voice | Zhipu AI | GLM-4-Voice 9B | 9B | GLM-4-Voice License (commercial use after registration) | Limited | Streaming speech output |
| S2S / voice-to-voice | StepFun | Step-Audio 2 mini | 8B | Apache 2.0 | Yes | Speech in, speech out |
| S2S / voice-to-voice | Moonshot AI | Kimi-Audio 7B Instruct | 7B | MIT | Yes | Chunk-wise streaming output |
| S2S / voice-to-voice | ICT/CAS | LLaMA-Omni2 7B | 7B | Academic research only (non-commercial) | No | Streaming speech decoder |
| S2S / voice-to-voice | NVIDIA | PersonaPlex 7B v1 | 7B | NVIDIA Open Model License | Yes | Full-duplex |
| S2S / voice-to-voice | NVIDIA | Nemotron VoiceChat 11B | 11B | OpenMDW 1.1 | Yes | Full-duplex, tool calling |
| S2S / voice-to-voice | Ant Group (inclusionAI) | Ming-3.0-audio-flash | 126B (6.5B active) | MIT | Yes | Speech in, speech out |
| S2S / voice-to-voice | Salesforce | SOV-Omni-1-Mini | 31.4B | Apache 2.0 | Yes | Turn-based, not full-duplex |
| S2S / voice-to-voice | Cofe AI | FLM-Audio | 7B | Not stated on model card | Not stated | Full-duplex |
| S2S / voice-to-voice | VITA-MLLM | Freeze-Omni | 7B | Apache 2.0 | Yes | Full-duplex |
| S2S / voice-to-voice | higurashi | Haru-4B | 4B | Apache 2.0 | Yes | Full-duplex, 133 ms frames |
| S2S / voice-to-voice | Adventists AI | Sophon-Realtime v2 29B | 29B | Apache 2.0 | Yes | Full-duplex, thinking stream |
| S2S / voice-to-voice | KRAFTON | Raon-SpeechChat-9B | 9B | CC-BY-NC 4.0 | No | Full-duplex |
| S2S / voice-to-voice | Fish Audio | Realtime1-Mini | 36B (thinker) | Fish Audio Community License 1.1 | Limited | Speech in, speech out |
| VAD, turn detection and codecs | Silero | Silero VAD v5 | 309K | MIT | Yes | Streaming, 30+ ms chunks |
| VAD, turn detection and codecs | FireRedTeam | FireRedVAD | 588K | Apache 2.0 | Yes | Streaming and non-streaming |
| VAD, turn detection and codecs | TEN Framework | TEN VAD | 306 KB library | Apache 2.0 with additional conditions | Limited | Streaming |
| VAD, turn detection and codecs | Pyannote | Pyannote VAD (segmentation-3.0) | 1.5M | MIT (gated) | Yes | Sliding windows |
| VAD, turn detection and codecs | Pipecat (Daily) | Smart Turn v3.2 | 8 MB ONNX | BSD-2-Clause | Yes | Audio-native end-of-turn |
| VAD, turn detection and codecs | LiveKit | Turn Detector v0.4.1 Multilingual | 135M | LiveKit Model License (LiveKit Agents only) | Limited | Text-semantic end-of-turn |
| VAD, turn detection and codecs | p99lab | turn-1-mini v2 | 5.4M | Apache 2.0 | Yes | Audio-native streaming end-of-turn |
| VAD, turn detection and codecs | Inworld | SAVA | 25.5M | Apache 2.0 | Yes | Streaming VAD and end-of-turn |
| VAD, turn detection and codecs | Fixie (Ultravox) | ultraVAD | 8B backbone | Not stated on model card | Not stated | Audio+text end-of-turn |
| VAD, turn detection and codecs | Kyutai | Mimi codec | 96M | CC-BY 4.0 | Yes | Streaming codec, 12.5 Hz, 1.1 kbps |
| VAD, turn detection and codecs | Hubert Siuzdak | SNAC 24 kHz | 19.8M | MIT | Yes | Codec, 0.98 kbps (Orpheus, Maya1) |
| VAD, turn detection and codecs | HKUST | X-Codec 2 | 0.8B | CC-BY-NC 4.0 | No | Neural codec, 16 kHz, used by Llasa |
| VAD, turn detection and codecs | Meta | EnCodec 24 kHz | 23M | MIT (code); weights on HF | Yes | Streamable variant available |
| VAD, turn detection and codecs | Fudan (FNLP) | SpeechTokenizer | Not stated | Apache 2.0 (code) | Yes | Neural codec with semantic tokens |

## Real-time Voice Deepfake Detection Tracker

List pricing, latency, telephony robustness and accuracy for commercial and open-weight voice deepfake detectors across public benchmarks.

- Rows: 35. Last updated: Dec 20, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/voice-deepfake/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/voice-deepfake.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/voice-deepfake.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/real-time-voice-deepfake-detection-tracker

Summary of key columns, all 35 rows (all 34 public columns are in the [HTML table](https://data.voice-ai-newsletter.krisp.ai/voice-deepfake/) and the CSV):

| Provider | Product | Category | Price display | Podonos studio accuracy | Arena avg EER | License or tier |
|---|---|---|---|---|---|---|
| Modulate | Modulate Synthetic Voice Detection | Commercial API | $0.25/hr |  | 1.1 | Commercial PAYG |
| Vosco | Vosco Voice Deepfake API | Commercial API | $0.25/hr |  |  | Commercial PAYG |
| DetectifAI | DetectifAI Deepfake API | Commercial API | $7.20/hr | 94.47 |  | Commercial PAYG |
| Hive Moderation | Hive AI Audio Detection | Commercial API | $10.00/hr | 83.53 |  | Commercial PAYG |
| Shama AI | Shama AI VoiceDome | Commercial API | ~$14.90/hr | 99.51 |  | Commercial PAYG |
| Resemble AI | Resemble DETECT-World (3B Omni) | Commercial API | $126.00/hr | 99.47 | 2.57 | Commercial PAYG |
| Neural Defend | Neural Defend Arcas 290M | Commercial API | Custom | 99.93 |  | Commercial |
| Neural Defend | Neural Defend Arcas 90M | Commercial API | Custom | 99.93 |  | Commercial |
| Fennura | Fennura Real-Time Detector | Commercial API | Custom | 99.82 |  | Commercial |
| Whispeak | Whispeak AI Voice Detector | Commercial API | Custom | 99.73 | 3.05 | Commercial |
| deetech.ai | deetech.ai Audio Detector | Commercial API | Custom | 99.56 |  | Commercial |
| Hiya | Hiya Authenticity Verification | Commercial API | Custom | 99.14 | 2.11 | Commercial |
| Aurigin AI | Aurigin AI Deepfake API | Commercial API | Custom | 98.21 |  | Commercial |
| Pindrop | Pindrop Pulse | Commercial API | Custom | 95.05 |  | Commercial |
| Reality Defender | Reality Defender RealAPI | Commercial API | Custom | 71.27 |  | Commercial |
| Mitek (ID R&D) | Mitek IDVoice Anti-Spoofing | Commercial API | Custom |  |  | Enterprise |
| Phonexia | Phonexia Deepfake Detection | Commercial API | Custom |  |  | Enterprise |
| Pella Research | Pella Research pellav3 | Open weights | Open weights | 99.47 |  | Pella Community |
| Speech Arena | DF-Arena-500M | Open weights | Open weights |  | 5.78 | Open weights |
| NII Yamagishi Lab | NII AntiDeepfake (XLS-R-2B) | Open weights | Open weights | 70.47 |  | CC BY-NC-SA-4.0 |
| SLS Authors | XLSR+SLS (340M) | Open weights | Open weights |  | 13.84 | Open weights |
| Mamba-ASV Authors | XLSR-Mamba (319M) | Open weights | Open weights |  | 14.21 | Open weights |
| TCM Authors | W2V2-Conformer-TCM (319M) | Open weights | Open weights |  | 15.77 | Open weights |
| Nes2Net Authors | XLSR-Nes2Net-X (318M) | Open weights | Open weights |  | 16.11 | Open weights |
| EURECOM / Tak et al. | Wav2Vec2-AASIST (318M) | Open weights | Open weights |  | 18.02 | Open weights |
| NAVER Clova AI | AASIST (0.3M) | Open weights | Open weights | 48.17 | 34.49 | MIT |
| Jung et al. | RawNet2 (17.6M) | Open weights | Open weights | 50.66 | 35.75 | MIT |
| Teffic Labs | Teffic-Audio (590M) | Commercial API | Custom |  |  | Commercial (API by application) |
| University of Melbourne | VeriSpoof-Base (2.9B) | Open weights | Open weights |  |  | Open weights |
| Johns Hopkins University | GRL (315M) | Open weights | Open weights |  |  | Research |
| Jinan University | XLSR-MamBo (319M) | Open weights | Open weights |  |  | Research |
| Univ Rennes, IRISA, CNRS | XLSR + MultiConv (318M) | Open weights | Open weights |  |  | Research |
| KETI | NaCL (320M) | Open weights | Open weights |  |  | Research |
| Wuhan University | TFCL (318M) | Open weights | Open weights |  |  | Research |
| NII Yamagishi Lab | P3 (317M) | Open weights | Open weights |  |  | Research |

## Live Voice AI Events Calendar (2027)

Verified 2027 Voice AI conferences, developer summits, speech research venues and contact center events worldwide.

- Rows: 45. Last updated: Dec 21, 2026.
- Table: https://data.voice-ai-newsletter.krisp.ai/events/
- CSV: https://data.voice-ai-newsletter.krisp.ai/data/events.csv
- JSON: https://data.voice-ai-newsletter.krisp.ai/data/events.json
- Full analysis and charts: https://voice-ai-newsletter.krisp.ai/p/live-voice-ai-events-calendar

Full table (45 rows):

| Event name | Start date | End date | Date display | Quarter | City | Country | Region | Category | Format | Registration status | CFP deadline | Audience focus | Official URL | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CES 2027 | 2027-01-06 | 2027-01-09 | Jan 6-9 | Q1 | Las Vegas | US | North America | Voice AI & Speech Tech | In-person | Registration open |  | Consumer voice hardware, AI wearables, earbuds, and in-car voice | [ces.tech](https://www.ces.tech/) | Major consumer voice hardware launch window |
| SPiN 2027 (Speech in Noise) | 2027-01-07 | 2027-01-08 | Jan 7-8 | Q1 | Brussels | Belgium | Europe | Speech & Audio Research | In-person | Registration closed | Closed | 18th annual workshop on speech-in-noise perception and audio enhancement | [2027.speech-in-noise.eu](https://2027.speech-in-noise.eu/?p=home) | Held at Universite libre de Bruxelles |
| LiveKit DevDay 2027 | 2027-01-14 | 2027-01-14 | Jan 14 | Q1 | San Francisco & London | US / UK | Global / Online | Developer & Vendor Summits | Hybrid | Free registration open |  | Voice agent developers, WebRTC builders, and LiveKit Agents 2.0 launch | [livekit.com](https://livekit.com/events/devday-2027) | Simultaneous SF and London editions plus livestream |
| Twilio Voice AI Hackathon | 2027-01-25 | 2027-01-25 | Through Jan 25 | Q1 | Online | Global | Global / Online | Developer & Vendor Summits | Online | Registration open |  | Global online voice AI hackathon ($30,000 in cash prizes, 6,000+ participants) | [twilio.devpost.com](https://twilio.devpost.com/) | Submissions open Dec 1, 2026 through Jan 25, 2027; winners Feb 19 |
| CCW Orlando 2027 | 2027-01-25 | 2027-01-27 | Jan 25-27 | Q1 | Orlando | US | North America | Contact Center & CX | In-person | Registration open |  | 900+ contact center leaders covering voice AI agents and CX operations | [customermanagementpractice.com](https://www.customermanagementpractice.com/cmp-events/ccw/orlando/) | Hyatt Regency Orlando |
| CCW Berlin 2027 | 2027-02-22 | 2027-02-25 | Feb 22-25 | Q1 | Berlin | Germany | Europe | Contact Center & CX | In-person | Registration open |  | Europe's flagship customer service and call center congress and expo | [ccw.eu](https://www.ccw.eu/en/) | ECC Berlin; trade show runs Feb 23-25 |
| VOICE Summit 2027 | 2027-02-24 | 2027-02-24 | Feb 24 | Q1 | Online | Global | Global / Online | Voice AI & Speech Tech | Online | Registration open |  | Enterprise voice agents built on foundation models (Modev virtual summit) | [voicesummit.ai](https://www.voicesummit.ai/) | 1-4 p.m. ET virtual program |
| 5th Dutch Speech Tech Day (DuST) | 2027-03-01 | 2027-03-01 | Mar 1 | Q1 | Delft | Netherlands | Europe | Voice AI & Speech Tech | In-person | Registration open |  | Speech technology researchers and European voice AI builders at TU Delft | [voiceaispace.com](https://www.voiceaispace.com/events/5th-dutch-speech-tech-day-dust) | Mondai House of AI, TU Delft |
| MWC Barcelona 2027 | 2027-03-01 | 2027-03-04 | Mar 1-4 | Q1 | Barcelona | Spain | Europe | Voice AI & Speech Tech | In-person | Registration open |  | Telecom carriers, mobile voice AI, and network-level speech services | [mwcbarcelona.com](https://www.mwcbarcelona.com/) | Fira Gran Via, Barcelona |
| EACL 2027 | 2027-03-09 | 2027-03-14 | Mar 9-14 | Q1 | Athens | Greece | Europe | Speech & Audio Research | In-person | Registration TBA | Closed | European NLP, spoken dialogue, and multimodal language research | [2027.eacl.org](https://2027.eacl.org/) | 20th Conference of the EACL |
| NVIDIA GTC 2027 | 2027-03-15 | 2027-03-18 | Mar 15-18 | Q1 | San Jose | US | North America | Developer & Vendor Summits | Hybrid | Registration open |  | AI infrastructure, GPU speech inference, Riva, and real-time voice models | [nvidia.com](https://www.nvidia.com/gtc/) | Workshops Mar 14; keynote Mar 15 |
| European Chatbot & Agentic AI Summit | 2027-03-16 | 2027-03-18 | Mar 16-18 | Q1 | Edinburgh | UK | Europe | Voice AI & Speech Tech | In-person | Registration open |  | Conversational AI, voice automation, and enterprise agentic AI teams | [theeuropeanchatbot.com](https://theeuropeanchatbot.com/) | John McIntyre Conference Centre |
| Spring '27 VON & vCon Hackathon | 2027-03-29 | 2027-04-01 | Mar 29-Apr 1 | Q1 | Plano & Frisco | US | North America | Voice AI & Speech Tech | In-person | Registration open |  | VoIP, vCon standard, and real-time voice AI builders (30th anniversary) | [von.tc](https://von.tc/) | vCon Voice AI Hackathon Mar 29; main conference Mar 30-Apr 1 |
| AstriCon 2027 | 2027-04-01 | 2027-04-02 | Apr 1-2 | Q2 | Pasadena | US | North America | Developer & Vendor Summits | In-person | Registration open | Open | Open-source telephony, Asterisk, SIP, and voice AI integration developers | [asterisk.org](https://www.asterisk.org/astricon/) | Co-located with SCaLE at Pasadena Convention Center |
| Twilio SIGNAL 2027 | 2027-04-13 | 2027-04-14 | Apr 13-14 | Q2 | San Francisco | US | North America | Developer & Vendor Summits | In-person | Apply to attend |  | Voice API developers, programmable telephony, and AI customer engagement | [signal.twilio.com](https://signal.twilio.com/signal27) | Marriott Marquis San Francisco; overlaps Google Cloud Next |
| Google Cloud Next '27 | 2027-04-13 | 2027-04-15 | Apr 13-15 | Q2 | Las Vegas | US | North America | Developer & Vendor Summits | Hybrid | Registration open |  | Cloud and AI builders using Gemini Live, Vertex AI speech, and CCAI | [cloud.withgoogle.com](https://cloud.withgoogle.com/next) | Mandalay Bay, Las Vegas |
| CACES Asia 2027 (Kuala Lumpur) | 2027-04-15 | 2027-04-15 | Apr 15 | Q2 | Kuala Lumpur | Malaysia | Asia-Pacific | Voice AI & Speech Tech | In-person | Registration open |  | 3rd annual Conversational AI & CX Summit Asia covering voice automation and LLM CX | [conversationaltechsummitasia.com](https://conversationaltechsummitasia.com/) | Crowne Plaza Kuala Lumpur City Centre |
| MEF Voice AI Summit Americas | 2027-04-20 | 2027-04-20 | Apr 20 | Q2 | Miami Beach | US | North America | Voice AI & Speech Tech | In-person | Registration open |  | Voice AI vendors, mobile carriers, and enterprise buyers (MEF Voice AI Lab HD voice tests) | [mobileecosystemforum.com](https://mobileecosystemforum.com/events/voice-ai-summit-amercias/) | Miami Beach Convention Centre |
| Kamailio World 2027 | 2027-04-20 | 2027-04-21 | Apr 20-21 | Q2 | Berlin | Germany | Europe | Developer & Vendor Summits | In-person | Details TBA | TBA | SIP routing, VoIP, WebRTC, and real-time voice infrastructure engineers | [kamailioworld.com](https://www.kamailioworld.com/k00-next/) | 15th edition at Novotel Berlin Mitte |
| ICLR 2027 | 2027-04-26 | 2027-04-30 | Apr 26-30 | Q2 | California | US | North America | Speech & Audio Research | In-person | Exhibitor portal open | Closed | Deep learning, speech representation, and audio foundation model research | [iclr.cc](https://iclr.cc/Conferences/2027) | 15th International Conference on Learning Representations |
| Conversational Capital Summit 2027 | 2027-04-29 | 2027-04-30 | Apr 29-30 | Q2 | Barcelona | Spain | Europe | Voice AI & Speech Tech | Hybrid | Register interest |  | Conversation Design Institute executive summit on conversational AI strategy and trust | [conversationalcapital.cx](https://conversationalcapital.cx/) | Norrsken House Barcelona; Day 1 invite-only, Day 2 public + livestream |
| ICASSP 2027 | 2027-05-16 | 2027-05-21 | May 16-21 | Q2 | Toronto | Canada | North America | Speech & Audio Research | In-person | Registration TBA | Closed | Flagship IEEE conference on acoustics, speech, audio, and signal processing | [2027.ieeeicassp.org](https://2027.ieeeicassp.org/) | Core global venue for speech processing papers |
| Bridge2AI Voice AI Symposium | 2027-05-17 | 2027-05-19 | May 17-19 | Q2 | St. Petersburg | US | North America | Voice AI & Speech Tech | In-person | Registration open |  | Clinical voice AI, voice biomarkers, and healthcare speech hackathon | [bridge2ai.org](https://bridge2ai.org/event/voice-ai-symposium-hackathon-2027/) | Symposium May 17-18; hackathon May 19 |
| NiCE World 2027 | 2027-05-24 | 2027-05-26 | May 24-26 | Q2 | Orlando | US | North America | Contact Center & CX | In-person | Registration open |  | Enterprise CX AI and contact center leadership (formerly NiCE Interactions) | [nice.com](https://www.nice.com/websites/nice-world) | Walt Disney World Swan and Dolphin Resort |
| NAACL-HLT 2027 | 2027-06-01 | 2027-06-05 | Jun 1-5 | Q2 | San Francisco | US | North America | Speech & Audio Research | In-person | Registration TBA | Closed | Americas ACL conference on NLP, spoken dialogue, and multimodal language research | [2027.naacl.org](https://2027.naacl.org/) | ARR commitment Dec 23, 2026; notifications Feb 10, 2027 |
| Microsoft Build 2027 | 2027-06-09 | 2027-06-10 | Jun 9-10 | Q2 | San Francisco | US | North America | Developer & Vendor Summits | Hybrid | Registration TBA |  | Azure AI Speech, Copilot voice, and enterprise AI developer platform | [build.microsoft.com](https://build.microsoft.com/en-US/home) | Returns to San Francisco for 2027 |
| CCW Las Vegas 2027 | 2027-06-14 | 2027-06-17 | Jun 14-17 | Q2 | Las Vegas | US | North America | Contact Center & CX | In-person | Registration open |  | Largest global contact center event (6,000+ attendees) with voice AI tracks | [customermanagementpractice.com](https://www.customermanagementpractice.com/cmp-events/ccw/las-vegas/) | Caesars Forum, Las Vegas |
| Conversational AI Innovation Summit | 2027-07-07 | 2027-07-07 | Jul 7 | Q3 | Singapore | Singapore | Asia-Pacific | Voice AI & Speech Tech | In-person | Registration open | Speaker apps open | APAC enterprise conversational AI, voice assistants, and CX deployments | [confx-conversationalai.com](https://confx-conversationalai.com/) | 2nd annual Singapore edition |
| CACES Asia 2027 (Jakarta) | 2027-07-15 | 2027-07-15 | Jul 15 | Q3 | Jakarta | Indonesia | Asia-Pacific | Voice AI & Speech Tech | In-person | Registration open |  | 4th annual Conversational AI & CX Summit Indonesia on enterprise virtual assistants | [conversationaltechsummitasia.com](https://conversationaltechsummitasia.com/) | Jakarta, Indonesia (venue TBA) |
| ICML 2027 | 2027-07-31 | 2027-08-06 | Jul 31-Aug 6 | Q3 | Rio de Janeiro | Brazil | Latin America | Speech & Audio Research | In-person | Registration TBA | Jan 22, 2027 | Core machine learning research including audio and speech foundation models | [icml.cc](https://icml.cc/Conferences/2027) | Riocentro; abstracts due Jan 14, full papers Jan 22 |
| ClueCon 2027 | 2027-08-09 | 2027-08-12 | Aug 9-12 | Q3 | Chicago | US | North America | Developer & Vendor Summits | In-person | Early bird open |  | Voice AI and RTC developers, FreeSWITCH/SignalWire, and Coder Games | [cluecon.com](https://www.cluecon.com/) | InterContinental Chicago |
| ACL 2027 | 2027-08-17 | 2027-08-22 | Aug 17-22 | Q3 | Kyoto | Japan | Asia-Pacific | Speech & Audio Research | In-person | Registration TBA | Open (ARR) | 65th Annual Meeting on computational linguistics and spoken dialogue | [2027.aclweb.org](https://2027.aclweb.org/) | Kyoto, Japan |
| CACES Asia 2027 (Singapore) | 2027-08-20 | 2027-08-20 | Aug 20 | Q3 | Singapore | Singapore | Asia-Pacific | Voice AI & Speech Tech | In-person | Registration open |  | 3rd annual Conversational AI & CX Summit Singapore on live voice and agentic AI | [conversationaltechsummitasia.com](https://conversationaltechsummitasia.com/) | Singapore (venue TBA) |
| SIGDIAL 2027 | 2027-08-23 | 2027-08-26 | Aug 23-26 | Q3 | Nagoya | Japan | Asia-Pacific | Speech & Audio Research | In-person | Details TBA | TBA | Spoken dialogue systems, turn-taking, and conversational interaction research | [sigdial.org](https://www.sigdial.org/) | Follows ACL 2027 in Japan |
| Interspeech 2027 | 2027-08-29 | 2027-09-02 | Aug 29-Sep 2 | Q3 | Sao Paulo | Brazil | Latin America | Speech & Audio Research | In-person | Registration TBA | Feb 9, 2027 | Premier global speech science and technology conference (first in South America) | [interspeech2027.org](https://interspeech2027.org/) | Portal opens Jan 19; papers due Feb 9, 2027 |
| Genesys Xperience 2027 | 2027-08-30 | 2027-09-01 | Aug 30-Sep 1 | Q3 | Las Vegas | US | North America | Contact Center & CX | In-person | Registration TBA |  | Enterprise CX, Genesys Cloud AI, and voice agent orchestration | [genesys.com](https://www.genesys.com/xperience) | Wynn Las Vegas |
| SSW14 & Blizzard Challenge 2027 | 2027-09-06 | 2027-09-09 | Sep 6-9 | Q3 | Maceio | Brazil | Latin America | Speech & Audio Research | In-person | Registration TBA | Apr 1, 2027 | Speech synthesis (TTS) research workshop plus Blizzard Challenge evaluation | [nilc-nlp.github.io](https://nilc-nlp.github.io/ssw-2027/) | Interspeech satellite; SSW14 Sep 6-8, Blizzard Sep 9 |
| WASPAA 2027 | 2027-09-19 | 2027-09-22 | Sep 19-22 | Q3 | Levi | Finland | Europe | Speech & Audio Research | In-person | Details TBA | TBA | IEEE biennial workshop on audio, acoustics, and speech signal processing | [waspaa.com](https://waspaa.com/) | First European edition in WASPAA history |
| CCW Europe Summit 2027 | 2027-10-12 | 2027-10-14 | Oct 12-14 | Q4 | Amsterdam | Netherlands | Europe | Contact Center & CX | In-person | Registration open |  | European CX executives, contact center AI, and voice automation | [europe.customercontactweekdigital.com](https://europe.customercontactweekdigital.com/events-ccweurope) | Taets Art and Event Park, Amsterdam |
| CCW Nashville 2027 | 2027-10-20 | 2027-10-22 | Oct 20-22 | Q4 | Nashville | US | North America | Contact Center & CX | In-person | Registration open |  | North American contact center operations, QA, and voice AI deployments | [customermanagementpractice.com](https://www.customermanagementpractice.com/cmp-events/ccw/nashville/) | Music City Center, Nashville |
| ICMI Contact Center Expo (with Enterprise Connect) | 2027-11-02 | 2027-11-05 | Nov 2-5 | Q4 | Las Vegas | US | North America | Contact Center & CX | In-person | Reg opens Apr 2027 |  | Unified Enterprise Connect + ICMI flagship for enterprise voice, UC, and CX | [icmievents.com](https://icmievents.com/) | MGM Grand; replaces standalone March Enterprise Connect |
| CACES Europe (AI & CX Munich) | 2027-11-09 | 2027-11-10 | Nov 9-10 | Q4 | Munich | Germany | Europe | Voice AI & Speech Tech | In-person | Registration open |  | 6th annual Conversational AI & Customer Experience Summit in Munich | [conversationaltechsummit.com](https://conversationaltechsummit.com/) | Munich, Germany |
| Contact Centre & CX Expo 2027 | 2027-11-17 | 2027-11-18 | Nov 17-18 | Q4 | London | UK | Europe | Contact Center & CX | In-person | Free reg open |  | UK and European contact center buyers and voice AI vendors (ExCeL London) | [callandcontactcentreexpo.co.uk](https://www.callandcontactcentreexpo.co.uk/) | Formerly Call & Contact Centre Expo |
| AWS re:Invent 2027 | 2027-11-29 | 2027-12-03 | Nov 29-Dec 3 | Q4 | Las Vegas (TBC) | US | North America | Developer & Vendor Summits | In-person | Save the date |  | Cloud and voice AI builders covering Amazon Connect, Nova Sonic, and Bedrock | [aws.amazon.com](https://aws.amazon.com/events/reinvent/) | Dates confirmed on AWS re:Invent site; venue TBC |
| IEEE ASLI 2027 | 2027-11-29 | 2027-12-04 | Nov 29-Dec 4 | Q4 | Singapore | Singapore | Asia-Pacific | Speech & Audio Research | In-person | Registration TBA | Apr 21, 2027 | Merged IEEE ASRU + SLT flagship on audio, speech, and language intelligence | [2027.ieeeasli.org](https://2027.ieeeasli.org/) | Marina Bay Sands; regular papers due Apr 21, 2027 |

## Attribution

Free to use with attribution to [Voice AI Newsletter](https://voice-ai-newsletter.krisp.ai). Please link to the matching tracker article when citing the data.
