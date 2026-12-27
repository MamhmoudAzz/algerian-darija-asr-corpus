# Algerian Darija ASR Corpus & Whisper Benchmark

This repository contains the scripts, notebooks, and lexical resources used to build our Algerian Darija speech corpus from public YouTube videos and fine-tune Whisper checkpoints (`tiny`, `base`, `small`, `medium`).

## Pipeline Overview

### 1. Corpus Metadata Manifest & Audio Segmentation
- `corpus_manifest.csv` — Segment-level metadata manifest covering all 33,362 exported WAV chunks across 156 videos (`export`, `video_folder`, `segment_id`, `wav_filename`, `wav_status`, `wav_duration_s`, `wav_bytes`, `start_s`, `end_s`, `word_count`; 32,137 non-empty WAVs totalling 153.27 h), allowing independent verification of corpus accounting without redistributing copyrighted broadcast audio.
- `transcript_maker_playlist_mentioned.ipynb` — End-to-end acquisition and preparation notebook:
  - Downloads Arabic `json3` subtitles (`writesubtitles=True`, `writeautomaticsub=True`) and 16 kHz mono WAV audio via `yt-dlp` and `ffmpeg`.
  - Groups caption words into time windows (`WINDOW_SIZE`), snaps each segment end to the next segment start, and cuts WAV chunks with a 0.15 s lead-in (`audio_{video}_{id}.wav` + `bundled_transcript.json`).
  - Renumbers and packages `video_X` folders, extracts and cleans per-video transcript JSON files (removing bracketed annotations, invisible Unicode direction marks, and stray apostrophes), scans for non-Arabic tokens to build `correction_rules.json`, applies rule rewrites and segment drops (`pop`), and zips folders for upload.

### 2. Code-Switching G2P Transliteration & Text Cleaning
- `g2p_and_clean.ipynb` — Converts Latin-script French and English tokens into Arabic script via `espeak-ng` and `phonemizer` (`advanced_ipa_to_arabic`), and removes Arabic diacritics (*tashkeel*) and punctuation.
- `correction_rules.json` — Manual correction table (1,419 entries across 88 transcript files) handling noisy tokens, digit-clitic boundaries, and segment removals (`pop`).
- `french_darija_dict.txt` — Phonetic transliteration dictionary (2,848 entries) mapping Latin-script tokens to Arabic script.
- `process_transcripts.py` — Applies `correction_rules.json` (replacements and `pop` removals) and punctuation cleanup across transcript JSON files.
- `detect_lang.py` — Audits transcript files for French vs. English vs. mixed/undetermined token presence.
- `extract_dict.py`, `fill_dict.py`, `check.py` — Helper scripts for extracting, populating, and verifying dictionary entries.

### 3. Whisper Fine-Tuning & Evaluation
- `whisper_train_eval.ipynb` — Loads paired audio and cleaned transcripts into a Hugging Face `Dataset` (16 kHz), creates the 95/5 train/evaluation split (`seed=42`), fine-tunes Whisper checkpoints with `Seq2SeqTrainer`, and evaluates Word Error Rate (WER) with `jiwer` via `evaluate`.

## Requirements
- Python 3.10+
- System tools: `ffmpeg`, `espeak-ng`
- Python packages: `yt-dlp`, `pydub`, `phonemizer`, `torch`, `transformers`, `datasets`, `soundfile`, `librosa`, `evaluate`, `jiwer`

## Licence & Contact
Code is released under the `Apache-2.0` licence, and lexical resources under `CC BY-NC 4.0`. Raw broadcast audio is not redistributed. For questions or takedown requests, contact `azizimahmoud.3201@gmail.com`.
