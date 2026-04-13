---
name: agents
description: >
  session instructions for cisc839-assignment-2 (regression + survival analysis).
  trigger when starting any task on this repo.
---

# repo context

this is a data analysis course assignment (jupyter notebooks, not a code project).
no build, test, or ci commands exist.

# style + formatting rules
 
- all output (code, markdown, notebooks, docs) must be written in **lowercase**
- never use the em dash character `—` anywhere, under any circumstances
- use plain hyphens `-` for ranges and alternatives
- keep prose tight: no filler, no hedging, no fluff

# safety before action
 
**never delete anything** without explicit user confirmation.
 
**always show first, then act:**
1. show what you found / what you plan to change
2. explain the impact

# setup

1. create conda env: `conda create -n dataqueens python=3.12 -y && conda activate dataqueens`
2. install deps: `pip install -r requirements.txt`
3. copy `.env.example` to `.env` and add `HF_TOKEN=your_huggingface_token`
4. launch: `jupyter notebook`

# how to work

- work in `notebooks/` - this is where analysis code lives
- data is in `data/` (parquet) or downloaded via huggingface_hub
- assignment tasks and rubrics: `docs/00-assignment2/00-quickstart.md`
- results go in `docs/02-deliverables/`

# code conventions

- always use `from src.config.settings import *` and `from src.utils.helper import *` for globals and functions
- never hardcode paths, variables, or thresholds - use settings.py and helper.py instead

# what not to do

- don't run lint, typecheck, or test commands (none exist)
- don't create src/ modules (already exists, mostly empty)
- don't set up ci/cd (not applicable)
- never use em dashes `—` in any file