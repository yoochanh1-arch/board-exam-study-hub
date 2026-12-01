# Board Exam Study Hub

An open-source, local-first study framework and static UI shell designed for high-volume board exam preparation. Created by a dentist preparing for Oral & Maxillofacial Surgery (OMFS) residency (**NBME CBSE / USMLE Step 1**), this repository provides a clean, lightweight structure for organizing practice questions, master notes, and slide decks in a browser without vendor lock-in.

> **Framework Only — Zero Study Content Included**
> This repository contains **only** the open-source web shell, local server, and agent workflow rules. It intentionally contains **no** copyrighted question banks, exam explanations, textbook excerpts, lecture slides, or personal study notes.

## Features

- **Clean Tabbed Study Shell (`index.html`)**: Switch between **Questions**, **Master Note**, and **Slides** views using pure placeholder slots ready for your own local data.
- **Exam-Style Choice Strike-Out**: Right-click any answer choice (`Choice A`–`Choice D`) to cross it out, and left-click to select an option.
- **Interactive Progress Tracking**: Live progress bar tracking completed placeholder items in your browser session.
- **Dark / Light Theme Toggle**: Persistent theme switching saved locally via `localStorage`.
- **Zero-Dependency Local Server (`serve.py`)**: Standard-library Python 3 server with UTF-8 responses and optional external media mounting via `STUDY_MEDIA_DIR`.
- **One-Click Windows Launcher (`open_local.bat`)**: Double-click to start the local server and open the hub in your default browser.
- **Multi-Agent Governance (`AGENTS.md`)**: Shared engineering rules for Claude Code, OpenAI Codex, and Google Antigravity.

## Repository Structure

```text
OSS_Upload_Ready/
├── README.md        # Project overview, setup, and copyright/privacy policy
├── LICENSE          # MIT License
├── AGENTS.md        # Shared rules for coding agents
├── serve.py         # Local UTF-8 static server (port 8797, STUDY_MEDIA_DIR support)
├── open_local.bat   # Windows double-click launcher
└── index.html       # Pure placeholder UI shell (0% exam/medical content)
```

## Quick Start

### Prerequisites

- **Python 3.8+** (standard library only; no `pip install` required)
- Any modern web browser

### Option 1: Command Line (Windows / macOS / Linux)

```bash
python serve.py
```

Then open your browser to:

```text
http://127.0.0.1:8797/index.html
```

To mount a private local media directory (served read-only at `/media/...`) without copying files into the repository, set the `STUDY_MEDIA_DIR` environment variable before starting the server:

```bash
# macOS / Linux
export STUDY_MEDIA_DIR="/path/to/your/private/media"
python3 serve.py

# Windows (PowerShell)
$env:STUDY_MEDIA_DIR="D:\path\to\your\private\media"
python serve.py
```

### Option 2: Windows Double-Click

Double-click `open_local.bat`. It starts `serve.py` on `127.0.0.1:8797` and automatically opens `http://127.0.0.1:8797/index.html` in your default browser.

## Privacy & Copyright Separation Policy

This project enforces a strict boundary between **public framework code** and **private study materials**:

1. **No Copyrighted Content**: Never commit third-party exam questions, answer explanations, screenshots, textbook passages, or proprietary lecture decks to this repository.
2. **No Personal Data or Local Paths**: Keep absolute filesystem paths, personal vaults, credentials, and API keys out of tracked files. Use environment variables such as `STUDY_MEDIA_DIR` for local-only assets.
3. **Local-Only Binding**: `serve.py` binds to `127.0.0.1` by default so your local study assets remain accessible only on your own machine.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Daniel Hong.
