# Algerian Darija ASR Corpus & Whisper Benchmark

This repository contains the scripts, notebooks, and lexical resources used to build our Algerian Darija speech corpus from public YouTube videos and fine-tune Whisper checkpoints (`tiny`, `base`, `small`, `medium`).

## Repository Contents

### 1. Data Collection & Audio Segmentation
- `transcript_maker_playlist_mentioned.ipynb` — Downloads 16 kHz mono WAV audio and Arabic `json3` subtitles using `yt-dlp`, groups words into ~7 s windows with a 0.15 s lead-in, and exports audio chunks alongside `bundled_transcript.json`.

### 2. Text Normalisation & Code-Switching Transliteration
- `correction_rules.json` — Manual correction table (1,419 entries across 88 transcript files) handling noisy tokens, digit-clitic boundaries, and segment removals (`pop`).
- `french_darija_dict.txt` — Phonetic transliteration dictionary (2,848 entries) mapping Latin-script French/English words to Arabic script.
- `process_transcripts.py` — Applies `correction_rules.json` and punctuation cleanup across transcript JSON files.
- `g2p_and_clean.ipynb` — Converts Latin-script code-switched tokens to Arabic script using `espeak-ng` and `phonemizer`, and removes Arabic diacritics (*tashkeel*) and punctuation.
- `detect_lang.py` — Identifies predominantly French vs. mixed/other transcript files.
- `extract_dict.py`, `fill_dict.py`, `fill_sorted.py`, `transform.py`, `check.py` — Helper scripts used to build, sort, and verify the correction and transliteration dictionaries.

### 3. Whisper Fine-Tuning & Evaluation
- `whisper_train_eval.ipynb` — Loads the segmented audio/transcript pairs into a Hugging Face `Dataset`, performs a 95/5 train/evaluation split (`seed=42`), fine-tunes Whisper with `Seq2SeqTrainer`, and evaluates Word Error Rate (WER) with `jiwer` via `evaluate`.

## Requirements
- Python 3.10+
- System tools: `ffmpeg`, `espeak-ng`
- Python packages: `yt-dlp`, `pydub`, `phonemizer`, `torch`, `transformers`, `datasets`, `soundfile`, `librosa`, `evaluate`, `jiwer`

## Licence & Contact
Code is released under the `Apache-2.0` licence, and lexical resources under `CC BY-NC 4.0`. Raw broadcast audio is not redistributed. For questions or takedown requests, contact `azizimahmoud.3201@gmail.com`.
