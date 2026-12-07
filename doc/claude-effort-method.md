# Claude effort on mathlib-informath: method and caveats

Snapshot: 2026-12-07, about 17:45 UTC. The results are in
[claude-effort.md](claude-effort.md). `scripts/claude-effort.py` recomputes
them; `python3 -I scripts/claude-effort.py OUTDIR` also writes
`OUTDIR/raw.json` with every figure, the label of each turn and subagent, and
the diagnostics quoted below. The script is an adaptation of the Godement
project's `tools/claude-effort.py`; its counting is unchanged, and everything
project-specific (labels, path patterns, exclusions) is in the
CONFIGURATION section at its top.

## Labels

- **mathlib**: `~/claude/mathlib-informath` outside `examples/riemann` and
  `examples/navier-stokes` (so including `examples/sqrt-two`, `paper/`, `doc/`),
  and `~/claude/mathlib4`, the Mathlib checkout it is built against.
- **riemann**: `examples/riemann` (with its `book/`, the book of the
  grh-lean formalization), `~/claude/riemann-hypothesis-original`,
  `~/claude/grh-lean`.
- **navier**: `examples/navier-stokes`, `~/claude/NavierStokesAndEuler`,
  `~/claude/navier-stokes-informath`.
- **paper**: `~/papers/mathlib`. Reported separately, not in the three columns.
- **other**: everything else (Godement, Informath on its own, the Finnish and
  Polish grammars, ...).
- **excluded**: the turns of the session that asked for this measurement from
  the request on (2026-12-07 17:28 UTC), and this measurement's own subagent.

## Data

- 9 main sessions in `~/.claude/projects/-Users-aarne-claude/` (Nov 10 – Dec 7),
  1 in `-Users-aarne-claude-informath/` (ad9bd4de, Oct 14 – Nov 11, where
  mathlib-informath began on Oct 21), 1 in `-Users-aarne-papers-mathlib/`
  (decf0e55, Nov 20, the paper). Subagents are
  `<session>/subagents/agent-*.jsonl` with their `.meta.json` (task
  description, parent).
- **The transcripts do reach back to the start**: ad9bd4de has events on
  2026-10-21, and the first mathlib-tagged response is at 11:56 UTC that day,
  before the first commit (15:34 UTC).
- **But some work is missing.** 30 of the repository's 116 commits are more
  than an hour away from every transcript event: Oct 25 (7), Nov 8 (10), Nov 9
  (5), Nov 12 (1), Nov 13 (3), Nov 23 (4). All of them carry a second git author
  identity, which otherwise appears only on the initial commit and one other
  (and on Nov 13 a different time zone), so they were presumably made from another machine or in sessions whose
  transcripts were deleted. Among them are the tiers A–F of the Mathlib
  pages (Nov 8), the French definitions (Oct 25) and the round-trip check
  (Nov 23). The mathlib column is therefore a lower bound, perhaps by a
  quarter or more; riemann and navier are not affected (their commits are
  covered).
- Almost no subagents worked on these projects: one web-fetch agent reading
  Alpöge's announcement (riemann) and one fork investigating the exporter's
  unfolding for Lemma 8.6 (navier, in the paper session). All the other 218
  subagents are Godement chapter agents or general Informath agents.

## Counting (as in the Godement measurement)

- **Assistant messages**: unique `message.id`s (one API response is logged as
  one event per content block).
- **Tokens**: `message.usage` of each unique response (maximum of each field
  over its events): input, output (including thinking), cache creation, cache
  read. Cache reads are about 99% of every total, so "total tokens" mostly
  measures context length times number of calls; output tokens measure the
  work produced better.
- **Active time**: a gap under 15 minutes between consecutive timestamped
  events of a transcript counts, credited to the label of the later event.
  Main-session hours, subagent hours summed (agent-hours), and the union over
  all transcripts (wall-clock).
- **Span and dates**: first to last event of a label, in UTC (local time is
  UTC+1).
- **Models**: all `claude-opus-5-5`, except 3 `claude-haiku-5-5` messages of
  the web-fetch agent and 4 `<synthetic>` (local error messages, no tokens).

## Attribution

**Main sessions**, per turn (from one human prompt or notification to the
next):

1. Each response is tagged by the paths in its tool-call inputs (the patterns
   above). If the inputs name no labelled path and no other project, the
   response's cwd decides (relative commands in `mathlib-informath`,
   `examples/riemann/book`, `~/papers/mathlib`, ...).
2. A turn whose tagged responses are at least as many as those touching other
   projects (godement-index, gf-rgl, other papers) gets the label with most
   tags; ties go to riemann, then navier, then mathlib. In decf0e55, the paper
   session, the paper label wins any turn that touches the paper (it read
   mathlib-informath and the Navier-Stokes example for its figures).
3. 68 turns had tags of more than one label (`diagnostics.mixed_turns`); most
   are example turns that also touched mathlib-informath's `Export.lean` or
   scripts, and went to the example. The reverse also happens: the Nov 25
   rebuild of the Riemann example with a new Informath and the paper's figure
   script went to mathlib and paper.
4. 11 turns with a few mathlib tags but more work on other projects went to
   other (`outvoted_turns`, mostly the Godement work in ad9bd4de).
5. Turns without any tags go to other, unless the prompt names exactly one of
   the projects and the turn touches no other project (9 turns, mostly
   one-message replies; `prompt_fallback_turns`).
6. **Informath work made for a column**: in a turn with a label, a response
   that touches `~/claude/informath` (or runs there) and no labelled path. It
   is **included** in the column's totals and shown as "of which". (The
   Godement measurement's method doc reports it in addition to the totals.)
   Informath turns that touched no labelled path are other, even when a
   mathlib need motivated them.

**Subagents** get one label each: by task description (rules in the
configuration), else the parent's label, else the majority of their own path
tags, else other.

## Cost

Claude Code's `cost-state` events (in the main transcripts; cumulative, so
the last one counts; they include the session's subagents) give dollars per
session. **No session was entirely one column**: the purest are 9f3721d3
(Nov 10–11, $78, 92% mathlib), decf0e55 ($13, 69% paper) and ae055fbc ($49:
riemann 49%, mathlib 36%, paper 12%). The table therefore gives estimates:
each session's dollars prorated by each label's share of the session's
price-weighted tokens (relative weights input 1, output 5, cache creation
1.25, cache read 0.1). Treat them as rough (the weights reproduce the counters' dollars only to
about 10%). The session that asked for this
measurement (ae515893) has no cost-state yet, but its mathlib share is nil.

## Caveats

1. **Missing transcripts** (above): the mathlib column undercounts the work
   of Oct 25, Nov 8–9, Nov 12–13 and Nov 23.
2. **The columns are not independent.** The examples reuse everything built
   for mathlib (Export.lean, the symbol tables, the page generator), and
   their changes to it were counted where the turn's majority lay. The
   mathlib column also contains the Informath development made for it
   (proof texts, from-formalism, the Lean exporter), which is a large part
   (295 M of 1,097 M tokens) because mathlib-informath was started inside the
   Informath session.
3. **Turn granularity.** Sessions interleave the projects with Godement (the
   Lean and Rocq Godement sessions also did the Riemann and Navier-Stokes
   work); they are separated per turn only.
4. **Informath in "other".** Informath turns motivated by mathlib but not
   touching it (grammar fixes, regression runs) count as other.
5. **Active time is a proxy**: it includes build time and the human's reading
   time between prompts under 15 minutes, and drops longer gaps.
6. **Token totals** are 1–15% below Claude Code's own counters (compaction
   summaries and side calls are not logged as assistant messages).
7. Human effort is not measured.
