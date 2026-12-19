# Claude effort

mathlib-informath and its two larger examples were written by Claude (Opus
5.5) in Claude Code sessions, almost entirely in main sessions: unlike the
Godement formalizations, they used only two small subagents. The numbers are
measured from the session transcripts by `scripts/claude-effort.py` (method
and caveats in [claude-effort-method.md](claude-effort-method.md)); snapshot
2026-12-07.

| | mathlib-informath | examples/riemann | examples/navier-stokes |
|---|---|---|---|
| dates (UTC) | Oct 21 – Dec 4 (22 days with activity) | Nov 24 – Dec 6 (6 days) | Nov 19 – 20, follow-up Nov 24 |
| subagents | 0 | 1 (web fetch) | 1 (exporter investigation) |
| active hours, wall-clock | 26.4 | 10.1 | 3.0 |
| active hours, main session | 26.4 | 10.0 | 2.9 |
| agent-hours, subagents summed | 0 | < 0.1 | < 0.1 |
| assistant messages | 2 345 | 925 | 255 |
| output tokens | 2.0 M | 0.6 M | 0.2 M |
| total tokens | 1 097 M | 271 M | 102 M |
| of which Informath changes made for it (main session) | 295 M | 37 M | 6 M |
| cost, prorated from Claude Code's session counters | ≈ $370 | ≈ $100 | ≈ $33 |

The riemann column includes the book of the grh-lean formalization
(`examples/riemann/book`) and the work in the external checkouts
(riemann-hypothesis-original, grh-lean); navier-stokes includes
NavierStokesAndEuler and navier-stokes-informath. Writing the paper in
`~/papers/mathlib` is not in the table: 1.4 active hours, 173 messages, 46 M
tokens, ≈ $15 (Nov 20 – 27, mostly in one session).

- **Lower bound for mathlib-informath.** The transcripts do cover the first
  day (Oct 21), but 30 of the 116 commits (Oct 25, Nov 8–9, Nov 12–13,
  Nov 23, among them the tiers A–F of the pages) were made outside all
  available transcripts, presumably on another machine or in deleted
  sessions. The examples are fully covered.
- **Cost** is an estimate: no session was entirely one column, so each
  session's dollar counter is prorated by the columns' price-weighted token
  shares. Sessions mixed this work with the Godement formalizations, and are
  separated per turn by the paths that the tool calls touched.
- *Active hours* count the gaps of less than 15 minutes between events;
  they include build time and the user's reading time. *Tokens*: about 99% of
  the total is re-reading of cached context; output tokens are the better
  measure of the work produced.
- The columns are not independent: the examples reuse the exporter, symbol
  tables and page generator built for mathlib-informath, and changes made to
  them during example work were counted where the turn's majority lay. The
  Informath row is part of the totals; it is large for mathlib-informath
  because the project was started inside the Informath session, and Informath
  turns that did not touch mathlib-informath count as other work.

## Update 2026-12-16

The transcripts before 2026-11-15 have since been deleted by Claude Code (they
are kept for 30 days), so the snapshot above cannot be measured again: the
script now finds only part of it. The work after the snapshot is measured with
`EFFORT_SINCE=2026-12-07T17:36Z python3 -I scripts/claude-effort.py`, which
counts only the events after that time (and a session's cost as the growth of
its counter after it), and added to the snapshot:

| mathlib-informath | snapshot | after it (Dec 14 – 16) | together |
|---|---|---|---|
| days with activity | 22 | 3 | 25 |
| subagents | 0 | 19 | 19 |
| active hours, wall-clock | 26.4 | 6.6 | 33.0 |
| agent-hours, subagents summed | 0 | 1.5 | 1.5 |
| assistant messages | 2 345 | 994 | 3 339 |
| output tokens | 2.0 M | 1.0 M | 3.0 M |
| total tokens | 1 097 M | 145 M | 1 242 M |
| of which Informath changes made for it | 295 M | 35 M | 330 M |
| cost | ≈ $370 | ≈ $49 (estimated) | ≈ $420 |

The work after the snapshot: the revised symbol table (layers/revised.dkgf),
the synoptic view, the ranking by tree probability and the index rebuilt with
it, and the paper's tables brought up to date (labelled mathlib-informath, as
those turns mostly ran its scripts). Its main session had no cost counter
yet, so its cost is estimated at the snapshot's cost per token
($370 / 1 097 M). Of the 27 commits after the snapshot, 10 (Dec 7, 11, 12) are
outside the available transcripts. navier-stokes: 3 messages more (Dec 13);
riemann: none.

The script also counts `~/claude/papers/mathlib`, where the paper is now, as
"paper".

## Update 2026-12-19

Measured again with the same command, which replaces the part of December
14 – 16 above, and added to the snapshot:

| | mathlib-informath: after the snapshot (Dec 14 – 19) | together | examples/riemann together | examples/navier-stokes together |
|---|---|---|---|---|
| days with activity | 6 | 28 | 8 | 5 |
| subagents | 19 | 19 | 1 | 1 |
| active hours, wall-clock | 20.4 | 46.8 | 11.0 | 3.1 |
| active hours, main session | 20.4 | 46.8 | 10.9 | 3.0 |
| agent-hours, subagents summed | 1.5 | 1.5 | < 0.1 | < 0.1 |
| assistant messages | 2 307 | 4 652 | 1 024 | 262 |
| output tokens | 2.0 M | 4.0 M | 0.6 M | 0.2 M |
| total tokens | 393 M | 1 490 M | 290 M | 103 M |
| of which Informath changes made for it | 123 M | 418 M | 40 M | 6 M |
| cost | ≈ $152 | ≈ $520 | ≈ $109 | ≈ $34 |

The cost after the snapshot is now from the sessions' counters, not estimated;
it lacks only the last session (155 messages), which has no counter yet. Of
the 175 commits, 40 are outside the available transcripts. Writing the paper:
1.5 active hours, 180 messages, 48 M tokens, ≈ $17 together; turns that mostly
ran this repository's scripts for the paper count as mathlib-informath.
