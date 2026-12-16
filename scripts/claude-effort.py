"""The Claude effort spent on mathlib-informath, measured from the Claude Code
session transcripts in ~/.claude/projects (method and caveats in
doc/claude-effort-method.md, results in doc/claude-effort.md):

    python3 -I scripts/claude-effort.py [OUTDIR]   # a line per label; with OUTDIR also OUTDIR/raw.json
                                                   # (all figures, per-turn and per-agent diagnostics)

Adapted from the Godement project's tools/claude-effort.py. Everything that is
specific to this project is in the CONFIGURATION section below: the labels
(columns), the path patterns that tag a tool call with a label, the cwd rules,
the subagent rules and the session-specific exclusions. To measure another
project, change only that section.

Counting (unchanged from the Godement script):
  * assistant messages = unique message.id (one API response is logged as
    several events, one per content block);
  * tokens = message.usage of each unique response, the maximum of each field
    over its duplicate events;
  * active time = gaps < GAP between consecutive timestamped events of a
    transcript, credited to the label of the later event; reported for the
    main session, summed over subagents (agent-hours) and as the union over
    all transcripts (wall-clock).
Attribution:
  * subagents: one label each, from SUBAGENT_RULES (task description), else
    the parent agent's label, else the majority of the path tags of its own
    tool calls (if they are at least half of its tool-calling responses), else
    "other";
  * main sessions: per turn (human prompt or notification to the next); see
    label_turn().
"""
import json, glob, os, re, collections, sys, datetime, subprocess, bisect

# ====================== CONFIGURATION ======================
HOME = os.path.expanduser('~')
PROJECTS = os.path.join(HOME, '.claude/projects')
# transcripts: main sessions are PROJECTS/<dir>/<session>.jsonl, subagents
# PROJECTS/<dir>/<session>/subagents/agent-<id>.jsonl (+ .meta.json)
PROJECT_DIRS = ['-Users-aarne-claude', '-Users-aarne-claude-informath', '-Users-aarne-papers-mathlib']
GAP = 15 * 60          # seconds; longer gaps between events are not active time

# The labels. The first three are the columns of the table; "paper" (work on
# ~/papers/mathlib) is reported separately. Everything else is "other".
COLUMNS = ['mathlib', 'riemann', 'navier']
LABELS = COLUMNS + ['paper']

# Path patterns, searched in the JSON of a response's tool-call inputs. A
# response gets every label whose pattern matches. The mathlib pattern excludes
# the two examples, which have their own labels; ~/claude/mathlib4 is the Mathlib
# checkout that mathlib-informath is built against. examples/sqrt-two and
# mathlib-informath/paper/ belong to "mathlib".
PATH_TAGS = {
  'riemann': re.compile(r'mathlib-informath/examples/riemann|(?<![\w/-])examples/riemann\b|riemann-hypothesis-original|grh-lean'),
  'navier':  re.compile(r'mathlib-informath/examples/navier-stokes|(?<![\w/-])examples/navier-stokes\b|NavierStokesAndEuler|navier-stokes-informath'),
  'mathlib': re.compile(r'mathlib-informath(?!/examples/(?:riemann|navier-stokes))|claude/mathlib4\b'),
  'paper':   re.compile(r'papers/mathlib\b'),
}
# The working directory of a response tags it when its inputs name no labelled
# or other-project path (relative commands). First match wins.
CWD_TAGS = [
  (re.compile(r'^~/claude/mathlib-informath/examples/riemann\b'), 'riemann'),
  (re.compile(r'^~/claude/(grh-lean|riemann-hypothesis-original)\b'), 'riemann'),
  (re.compile(r'^~/claude/mathlib-informath/examples/navier-stokes\b'), 'navier'),
  (re.compile(r'^~/claude/(NavierStokesAndEuler|navier-stokes-informath)\b'), 'navier'),
  (re.compile(r'^~/claude/(mathlib-informath|mathlib4)\b'), 'mathlib'),
  (re.compile(r'^~/papers/mathlib\b'), 'paper'),
  (re.compile(r'^~/claude/papers/mathlib\b'), 'paper'),     # where the paper is since December
]
# Informath: a response in a labelled turn that touches Informath (or runs in
# it) and no labelled path is "Informath work made for" that label.
INFORMATH = re.compile(r'claude/informath\b')
INFORMATH_CWD = re.compile(r'^~/claude/informath\b')
# Paths of other projects (godement-index, gf-rgl, ~/papers/<other>, ...): a
# turn whose responses touch these more often than labelled paths is "other".
OTHER_PROJECT = re.compile(r'(?:~|' + re.escape(HOME) + r')/(?:claude/(?!informath\b|mathlib-informath\b|mathlib4\b|grh-lean\b|riemann-hypothesis-original\b|NavierStokesAndEuler\b|navier-stokes-informath\b|papers/mathlib\b)[\w.-]+|papers/(?!mathlib\b)[\w.-]+)|godement-index')
OTHER_CWD = re.compile(r'^~/(claude/(?!informath\b|mathlib-informath\b|mathlib4\b|grh-lean\b|riemann-hypothesis-original\b|NavierStokesAndEuler\b|navier-stokes-informath\b|papers/mathlib\b)[\w.-]+|papers/(?!mathlib\b))')
# A session's primary label wins a turn in which it has any tags (as in the
# Godement script). decf0e55 is the session that wrote the paper in
# ~/papers/mathlib: its turns that touch the paper read mathlib-informath and
# the Navier-Stokes example for the paper's figures and count as "paper".
SESSION_PRIMARY = {'decf0e55': 'paper'}
# Tie-break when a turn has equally many tags of several labels.
TIE_ORDER = ['riemann', 'navier', 'mathlib', 'paper']
# Turns without any path tags: the prompt decides if exactly one of these
# matches and the turn touches no other project.
PROMPT_FALLBACK = {
  'riemann': re.compile(r'\b(riemann|grh|alp[öo]ge)\b', re.I),
  'navier':  re.compile(r'navier|stokes', re.I),
  'mathlib': re.compile(r'\bmathlib(?!\.tex)', re.I),
  'paper':   re.compile(r'mathlib\.tex|\bthe paper\b', re.I),
}
# Subagents: first matching (description regex, label); None = go on to the
# parent / own path tags.
SUBAGENT_RULES = [
  (re.compile(r'Alp[öo]ge'), 'riemann'),
  (re.compile(r'Lemma 8\.6'), 'navier'),
  # Godement chapter agents and general Informath agents
  (re.compile(r'\b(Rocq|Lean|Agda|Godement|Chapter|chapter|Audit|audit|French wordings|kg-heritage|Informath|exporter|Trial run|Measure Claude)\b|§|H23'), 'other'),
]
# Agent transcripts not to count (this measurement itself).
EXCLUDE_AGENTS = {'a450386df5'}
# Main-session turns from this time on are excluded (the request for this
# measurement and what follows it in the session that asked for it).
EXCLUDE_MAIN_FROM = {'ae515893': '2026-12-07T17:28:00Z'}
# Relative prices used only to prorate a session's dollar cost (Claude Code's
# cost-state counter) over labels: input, output, cache creation, cache read.
PRICE_WEIGHTS = {'input': 1.0, 'output': 5.0, 'cache_creation': 1.25, 'cache_read': 0.1}
# The repository whose commits are checked against the transcripts' coverage.
REPO = os.path.join(HOME, 'claude/mathlib-informath')
# =========================================================

OUT = sys.argv[1] if len(sys.argv) > 1 else None

def ts(s): return datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
# EFFORT_SINCE=2026-12-07T17:36Z: only what happened after that time (to add to an earlier snapshot,
# when the transcripts it was measured from are gone); a session's cost is then the growth of its
# counter after that time
SINCE = ts(os.environ['EFFORT_SINCE']) if os.environ.get('EFFORT_SINCE') else None
def iso(t): return datetime.datetime.fromtimestamp(t, tz=datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC') if t else None
def tilde(p): return (p or '').replace(HOME, '~')
EXCL_FROM = {s: ts(t) for s, t in EXCLUDE_MAIN_FROM.items()}

def tags_of(inputs, cwd):
  """(set of labels, touches informath, touches another project) of a response"""
  t = json.dumps(inputs, ensure_ascii=False)
  tg = {L for L, r in PATH_TAGS.items() if r.search(t)}
  oth = bool(OTHER_PROJECT.search(t))
  c = tilde(cwd)
  if inputs and not tg and not oth:
    for r, L in CWD_TAGS:
      if r.search(c): tg.add(L); break
    else:
      if OTHER_CWD.search(c): oth = True
  inf = bool(INFORMATH.search(t)) or bool(inputs and not tg and not oth and INFORMATH_CWD.search(c))
  return tg, inf, oth

def human_text(e):
  if e.get('type') != 'user' or e.get('isMeta') or e.get('isCompactSummary'): return None
  c = e.get('message', {}).get('content')
  if isinstance(c, str): return c
  if isinstance(c, list):
    if any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c): return None
    x = ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
    return x if x.strip() else None
  return None

def load(f):
  """events (kind, time, payload) and the unique assistant messages of a transcript"""
  evs = []; msgs = {}; costs = []
  for line in open(f):
    try: e = json.loads(line)
    except ValueError: continue
    tsv = e.get('timestamp'); t = ts(tsv) if tsv else None
    typ = e.get('type')
    if typ == 'cost-state': costs.append((t, e.get('totalCostUSD') or 0)); continue
    if typ == 'assistant':
      m = e.get('message', {}); mid = m.get('id') or e.get('uuid')
      if mid not in msgs:
        msgs[mid] = {'t': t, 'usage': {}, 'model': m.get('model'), 'inputs': [], 'cwd': e.get('cwd')}
      if t is not None or len(evs) == 0 or evs[-1][2] != mid: evs.append(('a', t, mid))
      M = msgs[mid]
      for k, v in (m.get('usage') or {}).items():
        if isinstance(v, (int, float)): M['usage'][k] = max(M['usage'].get(k, 0), v)
      for b in m.get('content') or []:
        if isinstance(b, dict) and b.get('type') == 'tool_use': M['inputs'].append(b.get('input'))
    else:
      h = human_text(e)
      if h is not None: evs.append(('h', t, h))
      elif typ == 'system' and e.get('subtype') == 'compact_boundary': evs.append(('compact', t, None))
      elif t is not None: evs.append(('o', t, None))
  if SINCE is None:
    return evs, msgs, (max(c for _, c in costs) if costs else None)
  before = max([c for t, c in costs if t is not None and t < SINCE] or [0])
  after = [c for t, c in costs if t is None or t >= SINCE]
  return evs, msgs, (max(after) - before if after else (0 if costs else None))

TOKK = {'input': 'input_tokens', 'output': 'output_tokens', 'cache_creation': 'cache_creation_input_tokens', 'cache_read': 'cache_read_input_tokens'}
def tokens(u): return {k: u.get(v, 0) for k, v in TOKK.items()}
def weighted(tk): return sum(PRICE_WEIGHTS[k] * v for k, v in tk.items())

results = collections.defaultdict(lambda: {'msgs': 0, 'tok': collections.Counter(), 'models': collections.Counter(),
  'active_main': 0.0, 'active_sub': 0.0, 'intervals': [], 'first': None, 'last': None,
  'sessions': collections.Counter(), 'subagents': set()})
session_weight = collections.defaultdict(collections.Counter)   # session -> label -> price-weighted tokens
session_cost = {}

def credit(L, msg, sess, sub_id=None):
  if SINCE is not None and msg['t'] is not None and msg['t'] < SINCE: return
  R = results[L]; tk = tokens(msg['usage'])
  R['msgs'] += 1; R['tok'].update(tk); R['models'][msg['model'] or 'none'] += 1
  R['sessions'][sess] += 1
  if sub_id: R['subagents'].add(sub_id)
  session_weight[sess][L] += weighted(tk)

def time_credit(evlabels, is_sub):
  prev = None
  for t, L in evlabels:
    if t is None or (SINCE is not None and t < SINCE): continue
    R = results[L]
    R['first'] = t if R['first'] is None else min(R['first'], t)
    R['last'] = t if R['last'] is None else max(R['last'], t)
    if prev is not None and 0 <= t - prev < GAP:
      R['active_sub' if is_sub else 'active_main'] += t - prev
      R['intervals'].append((prev, t))
    prev = t if prev is None else max(prev, t)

diag = {'turns': [], 'mixed_turns': [], 'outvoted_turns': [], 'prompt_fallback_turns': [], 'compactions': {}, 'subagents': []}

def label_turn(sess, T, per):
  """the label of a turn and how it was decided"""
  if sess in EXCL_FROM and T['start'] and T['start'] >= EXCL_FROM[sess]: return 'excluded', 'excluded'
  cnt = collections.Counter(); n_lab = n_oth = 0
  for mid in T['msgs']:
    tg, inf, oth = per[mid]
    for L in tg: cnt[L] += 1 / len(tg)
    if tg: n_lab += 1
    elif oth: n_oth += 1
  if cnt and n_lab >= n_oth:
    p = SESSION_PRIMARY.get(sess)
    if p in cnt: L = p
    else:
      top = max(cnt.values()); L = next(x for x in TIE_ORDER if cnt.get(x, 0) == top)
    if len(cnt) > 1: diag['mixed_turns'].append({'session': sess, 'start': iso(T['start']), 'label': L, 'tags': {k: round(v, 1) for k, v in cnt.items()}})
    return L, 'tags'
  if cnt:
    diag['outvoted_turns'].append({'session': sess, 'start': iso(T['start']), 'tags': {k: round(v, 1) for k, v in cnt.items()}, 'other_project': n_oth})
    return 'other', 'outvoted'
  hits = [L for L, r in PROMPT_FALLBACK.items() if r.search(T['prompt'][:2000])]
  if len(hits) == 1 and n_oth == 0 and T['msgs']:
    diag['prompt_fallback_turns'].append({'session': sess, 'start': iso(T['start']), 'label': hits[0], 'messages': len(T['msgs'])})
    return hits[0], 'prompt'
  return 'other', 'none'

# ---------- main sessions ----------
mains = sorted(f for d in PROJECT_DIRS for f in glob.glob(os.path.join(PROJECTS, d, '*.jsonl')))
for f in mains:
  sess = os.path.basename(f)[:8]
  evs, msgs, cost = load(f)
  session_cost[sess] = cost
  evs.sort(key=lambda x: (x[1] is None, x[1] or 0))
  turns = []; cur = {'prompt': '', 'msgs': [], 'evs': [], 'start': None}; seen = set(); ncomp = 0
  for ev in evs:
    if ev[0] == 'h':
      turns.append(cur); cur = {'prompt': ev[2], 'msgs': [], 'evs': [ev], 'start': ev[1]}
    elif ev[0] == 'compact': ncomp += 1
    else:
      if cur['start'] is None: cur['start'] = ev[1]
      cur['evs'].append(ev)
      if ev[0] == 'a' and ev[2] not in seen: seen.add(ev[2]); cur['msgs'].append(ev[2])
  turns.append(cur)
  diag['compactions'][sess] = ncomp
  evlabels = []
  for T in turns:
    per = {mid: tags_of(msgs[mid]['inputs'], msgs[mid]['cwd']) for mid in T['msgs']}
    L, how = label_turn(sess, T, per)
    lab = {}
    for mid in T['msgs']:
      tg, inf, oth = per[mid]
      lab[mid] = ('inf:' + L) if (L in LABELS and inf and not tg) else L
      credit(lab[mid], msgs[mid], sess)
    for ev in T['evs']:
      evlabels.append((ev[1], lab.get(ev[2], L) if ev[0] == 'a' else L))
    if T['msgs']:
      tok = sum(sum(tokens(msgs[m]['usage']).values()) for m in T['msgs'])
      diag['turns'].append({'session': sess, 'start': iso(T['start']), 'label': L, 'how': how, 'messages': len(T['msgs']), 'tokens_M': round(tok / 1e6, 2)})
  evlabels.sort(key=lambda x: (x[0] is None, x[0] or 0))
  time_credit(evlabels, False)

# ---------- subagents ----------
subs = sorted(f for d in PROJECT_DIRS for f in glob.glob(os.path.join(PROJECTS, d, '*', 'subagents', '*.jsonl')))
metas = {}
for f in subs:
  m = f[:-6] + '.meta.json'
  metas[os.path.basename(f)[6:-6]] = json.load(open(m)) if os.path.exists(m) else {}
loaded = {}
def own_tags(aid):
  cnt = collections.Counter(); n = 0
  for M in loaded[aid][2].values():
    if not M['inputs']: continue
    n += 1; tg, inf, oth = tags_of(M['inputs'], M['cwd'])
    for L in tg: cnt[L] += 1 / len(tg)
  return cnt, n
def sub_label(aid):
  d = metas.get(aid, {}).get('description') or ''
  for r, L in SUBAGENT_RULES:
    if r.search(d): return L, 'description'
  par = metas.get(aid, {}).get('parentAgentId')
  if par and par in metas and par in loaded: return sub_label(par)[0], 'parent'
  cnt, n = own_tags(aid)
  if cnt:
    L, c = cnt.most_common(1)[0]
    if c >= n / 2: return L, 'own paths'
  return 'other', 'none'
for f in subs:
  aid = os.path.basename(f)[6:-6]
  if aid[:10] in EXCLUDE_AGENTS: continue
  loaded[aid] = (f.split('/')[-3][:8],) + load(f)[:2]
for aid, (sess, evs, msgs) in loaded.items():
  L, how = sub_label(aid)
  for M in msgs.values(): credit(L, M, sess, aid)
  time_credit(sorted((ev[1], L) for ev in evs if ev[1] is not None), True)
  if L != 'other' or how != 'description':
    diag['subagents'].append({'session': sess, 'agent': aid[:10], 'description': metas[aid].get('description'), 'label': L, 'how': how, 'messages': len(msgs)})

# ---------- coverage of the repository's commits ----------
event_times = sorted(t for R in results.values() for a, b in R['intervals'] for t in (a, b))
def covered(t, slack=3600):
  i = bisect.bisect_left(event_times, t - slack)
  return i < len(event_times) and event_times[i] <= t + slack
uncovered = collections.Counter()
try:
  log = subprocess.run(['git', '-C', REPO, 'log', '--format=%at'], capture_output=True, text=True).stdout.split()
  for x in log:
    if not covered(int(x)): uncovered[iso(int(x))[:10]] += 1
  ncommits = len(log)
except OSError: ncommits = 0

# ---------- output ----------
def union(iv):
  tot = 0; cs = ce = None
  for a, b in sorted(iv):
    if cs is None: cs, ce = a, b
    elif a <= ce: ce = max(ce, b)
    else: tot += ce - cs; cs, ce = a, b
  return tot + (ce - cs if cs is not None else 0)
def summary(keys):
  Rs = [results[k] for k in keys if k in results]
  tok = collections.Counter()
  for R in Rs: tok.update(R['tok'])
  tok = dict(tok); tok['total'] = sum(tok.values())
  iv = [x for R in Rs for x in R['intervals']]
  byd = collections.defaultdict(list)
  for a, b in iv: byd[iso(b)[:10]].append((a, b))
  firsts = [R['first'] for R in Rs if R['first']]; lasts = [R['last'] for R in Rs if R['last']]
  sess = collections.Counter()
  for R in Rs: sess.update(R['sessions'])
  models = collections.Counter()
  for R in Rs: models.update(R['models'])
  cost = 0.0; cost_ok = True
  for s, w in session_weight.items():
    share = sum(w[k] for k in keys) / sum(w.values()) if sum(w.values()) else 0
    if share:
      if session_cost.get(s) is None: cost_ok = False
      else: cost += share * session_cost[s]
  return {'assistant_messages': sum(R['msgs'] for R in Rs), 'tokens': tok,
    'subagents': len(set().union(*[R['subagents'] for R in Rs])) if Rs else 0,
    'messages_by_session': dict(sess), 'models': dict(models),
    'active_hours_main_session': round(sum(R['active_main'] for R in Rs) / 3600, 2),
    'agent_hours_subagents_summed': round(sum(R['active_sub'] for R in Rs) / 3600, 2),
    'active_hours_wallclock_union': round(union(iv) / 3600, 2),
    'first_event': iso(min(firsts)) if firsts else None, 'last_event': iso(max(lasts)) if lasts else None,
    'union_hours_by_date_utc': {d: round(union(v) / 3600, 2) for d, v in sorted(byd.items())},
    'cost_usd_prorated': round(cost, 1), 'cost_complete': cost_ok}
out = {}
for L in LABELS:
  out[L] = summary([L, 'inf:' + L])
  out[L]['informath_part'] = summary(['inf:' + L])
for L in ['other', 'excluded']: out[L] = summary([L])
whole = {s: {L: round(w[L] / sum(w.values()), 3) for L in w if w[L]} for s, w in session_weight.items() if sum(w.values())}
raw = {'by_label': out, 'session_cost_usd': session_cost, 'session_label_shares_price_weighted': whole,
  'commits': ncommits, 'commits_not_within_1h_of_any_transcript_event_by_date': dict(sorted(uncovered.items())),
  'transcripts_first_event': iso(min(event_times)) if event_times else None, 'diagnostics': diag}
if OUT:
  os.makedirs(OUT, exist_ok=True)
  json.dump(raw, open(os.path.join(OUT, 'raw.json'), 'w'), indent=1, ensure_ascii=False)
for L, o in out.items():
  print(f"{L:9} msgs {o['assistant_messages']:6} subagents {o['subagents']:3} out {o['tokens'].get('output',0)/1e6:6.2f}M total {o['tokens']['total']/1e6:7.0f}M "
        f"main {o['active_hours_main_session']:5.1f}h sub {o['agent_hours_subagents_summed']:5.1f}h union {o['active_hours_wallclock_union']:5.1f}h "
        f"{o['first_event']} - {o['last_event']} cost~${o['cost_usd_prorated']}" + ('' if o['cost_complete'] else ' (incomplete)'))
  if 'informath_part' in o:
    i = o['informath_part']; print(f"{'':9} of which Informath: msgs {i['assistant_messages']} total {i['tokens']['total']/1e6:.0f}M union {i['active_hours_wallclock_union']}h")
