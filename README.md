<div align="center">

# Sprint Retro Toolkit

**Lightweight templates for sprint retrospectives and async standups.**

![Status](https://img.shields.io/badge/Status-Archived-lightgrey?style=flat-square)
![Templates](https://img.shields.io/badge/Templates-2-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

</div>

---

## Context

Started this to standardize retro notes across the team and aggregate common themes over time. We used the templates for a few sprints, then moved to a different format as the team scaled. Archiving it here — the templates are still useful as a starting point.

The aggregation script (`scripts/aggregate_retros.py`) is incomplete — it extracts "Stop" items from retro files but doesn't cluster themes yet. Leaving it in case someone wants to finish it.

---

## Table of Contents

- [What's Here](#whats-here)
- [Templates](#templates)
  - [Retrospective](#retrospective)
  - [Async Standup](#async-standup)
- [Usage](#usage)
- [Aggregation Script](#aggregation-script)
- [Project Structure](#project-structure)

---

## What's Here

| File | Description |
|---|---|
| `templates/retro.md` | Start / Stop / Continue retrospective with team health check |
| `templates/standup.md` | Async standup template (Yesterday / Today / Blockers) |
| `scripts/aggregate_retros.py` | *(WIP)* Extracts themes from a folder of retro files |

---

## Templates

### Retrospective

A Start / Stop / Continue format with an added team health check section. Designed to be filled in async before the meeting, then discussed live.

Covers:
- What went well → keep doing
- What isn't working → stop doing
- What to carry forward → continue
- Action items with owner and due date
- Team health ratings across communication, workload, clarity, and tooling

### Async Standup

A minimal 3-section template for teams running standups in Slack or Notion instead of live video calls:

- Yesterday
- Today
- Blockers

Keeps it short. If you're blocked, you tag the person directly rather than waiting for the next standup.

---

## Usage

```bash
git clone https://github.com/MVP-03/sprint-retro-toolkit.git
cd sprint-retro-toolkit

# Copy a retro template for your current sprint
cp templates/retro.md retros/sprint-12.md

# Fill in the template, then commit it to your repo as a record
```

For standups, most teams paste the template into their Slack message or Notion daily note rather than keeping files.

---

## Aggregation Script

```bash
# Point it at a folder of filled-in retro .md files
python scripts/aggregate_retros.py --dir retros/
```

Currently extracts all bullet points from "What should we stop doing?" sections across every file in the folder and prints them. The next step — semantic clustering to surface recurring themes — is not implemented.

If you finish it, a PR would be great.

---

## Project Structure

```
sprint-retro-toolkit/
├── templates/
│   ├── retro.md                    # Sprint retrospective template
│   └── standup.md                  # Async standup template
└── scripts/
    └── aggregate_retros.py         # Theme aggregator (WIP)
```

---

## License

MIT

