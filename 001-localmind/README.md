# LocalMind

A lightweight offline document passage search tool with a dark Tkinter interface. Uses term-frequency and inverse-document-frequency-inspired ranking, not an LLM.

## Run
Python 3.10+ with Tkinter installed (on some Linux distributions install python3-tk).
```sh
python app.py
```
Select UTF-8 .txt or .md files, enter a query, and inspect ranked passages. Files stay local. Each file is limited to 5 MB. No PDF support or semantic embeddings in this version.

## Tests
```sh
python -m unittest test_app
```

Inspired by the general trend of local document search and AI tooling, not copied from another repository. AI-assisted implementation. MIT license (see repository root).
