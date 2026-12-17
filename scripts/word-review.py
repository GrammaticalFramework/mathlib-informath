"""The words of the Mathlib entries in all languages, for review by native
speakers: doc/word-review.md (the most used words, as a table on GitHub)
and doc/word-review.tsv (all of them; GitHub shows a TSV as a searchable
table).

Each word (a lexical function of Informath's grammar: homomorphism_Noun,
left_Adj, of_Prep, ...) is shown in a small sentence in every language,
"$x$ ist injektiv", so that inflection and prepositions can be checked.
The words are sorted by how often Mathlib's statements use the constants
whose entries contain them (out/counts.tsv, in-statements), and marked by
the languages where Claude wrote the linearization (a commit of Informath
with a Co-Authored-By: Claude trailer), which most need a review.

    INFORMATH_ROOT=~/claude/informath python3 scripts/word-review.py
"""
import collections, os, re, subprocess, sys, tempfile
import pgf

ROOT = os.environ['INFORMATH_ROOT']
GRAMMARS = os.path.join(ROOT, 'grammars')
LANGS = ['Eng', 'Fre', 'Ger', 'Cze', 'Swe']
NAMES = {'Eng': 'English', 'Fre': 'French', 'Ger': 'German', 'Cze': 'Czech', 'Swe': 'Swedish'}
TABLES = ['definitions.dkgf', 'mathlib.dkgf', 'structures.dkgf']
TOP = 600                      # rows in the Markdown page
RUN = os.path.join(ROOT, '.stack-work')


def runinformath():
    out = subprocess.run(['find', RUN, '-type', 'f', '-name', 'RunInformath', '-perm', '+111'],
                         capture_output=True, text=True).stdout.split()
    return max(out, key=os.path.getmtime)


def table_trees():
    """Constant -> tree of its English entry, as RunInformath parses the tables."""
    with tempfile.NamedTemporaryFile('w', suffix='.dkgf', delete=False) as f:
        for t in TABLES:
            f.write(open(t, encoding='utf-8').read() + '\n')
    r = subprocess.run([runinformath(), '-from-lang=Eng', f.name], capture_output=True, text=True)
    os.remove(f.name)
    trees = {}
    for l in r.stdout.split('\n'):
        m = re.match(r'(\S+) : (.*?)\s*(\[[\d, ]*\])?\s*$', l)
        if m and not l.startswith('#'):
            trees.setdefault(m.group(1), []).append(m.group(2))
    return trees


def uses():
    """Lean name -> uses in Mathlib's statements."""
    out = {}
    for l in open('out/counts.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        out[p[0]] = int(p[1])
    return out


def lean_name(dk):
    return dk.strip('{|}').replace('__', '.')


# ------------------------------------------------------------- sentences

class Probes:
    """A small sentence (Prop) for a word of each category: the word in a
    constructor whose other arguments are formulas or stock words, embedded
    upward until a Prop."""

    def __init__(self, g, concretes, used):
        self.g = g
        self.funs = {f: g.functionType(f) for f in g.functions}
        self.fillers = {'Exp': None}           # Exp: a new variable each time
        # the stock word of a category: the most used one that every language has
        everywhere = lambda f: all(c.hasLinearization(f) for c in concretes)
        for f in sorted(self.funs, key=lambda f: (-used.get(f, 0), f)):
            t = self.funs[f]
            if not t.hypos and t.cat not in self.fillers and '_' in f and everywhere(f):
                self.fillers[t.cat] = f
        for c, f in [('Noun', 'set_Noun'), ('Adj', 'positive_Adj'), ('Kind', 'NounKind set_Noun')]:
            self.fillers[c] = f
        self.cache = {}
        # prepositions in "the X of $x$": the frame their entries use
        self.cache['Prep'] = lambda t: self.frame('Fun')('NounPrepFun (%s) (%s)' % (self.fillers['Noun'], t))

    def args(self, cats, var):
        out = []
        for c in cats:
            if c == 'Exp':
                out.append('(TermExp (IdentTerm (StrIdent "%s")))' % next(var))
            else:
                out.append('(%s)' % self.fillers[c])
        return out

    def frame(self, cat, depth=0):
        """A function from a tree of cat to a Prop tree, or None."""
        if cat == 'Prop':
            return lambda t: t
        if depth > 3:
            return None
        if cat in self.cache:
            return self.cache[cat]
        self.cache[cat] = None                 # no cycles
        best = None
        for f, t in sorted(self.funs.items(), key=lambda ft: (ft[0].startswith('Not'), len(ft[1].hypos), ft[0])):
            hs = [h[2].cat for h in t.hypos]
            if hs.count(cat) != 1 or not all(c == cat or c in self.fillers for c in hs):
                continue
            up = self.frame(t.cat, depth + 1)
            if up is None:
                continue
            i = hs.index(cat)

            def make(tree, f=f, hs=hs, i=i, up=up):
                var = iter('xyzuvw')
                a = self.args(hs, var)
                a[i] = '(%s)' % tree
                return up('%s %s' % (f, ' '.join(a)))
            best = make
            if t.cat == 'Prop':
                break
        self.cache[cat] = best
        return best

    def sentence(self, word):
        fr = self.frame(self.funs[word].cat)
        return fr(word) if fr else None


def unlex(s):
    s = re.sub(r'\$ ([^$]*?) \$', lambda m: '$' + m.group(1).replace(' ', '') + '$', s)
    s = re.sub(r' ([,.])', r'\1', s)
    return s


# ------------------------------------------------------------- provenance

def claude_lines(lang):
    """Functions whose linearization in lang a Claude commit wrote last."""
    out = {}
    claude = {}
    paths = [p for d in ['.', 'next'] for p in sorted(os.listdir(os.path.join(GRAMMARS, d)))
             if p.endswith(lang + '.gf') for p in [os.path.join(d, p)]]
    for path in paths:
        r = subprocess.run(['git', '-C', GRAMMARS, 'blame', '--line-porcelain', path],
                           capture_output=True, text=True)
        commit = None
        for l in r.stdout.split('\n'):
            if re.match(r'^[0-9a-f]{40} ', l):
                commit = l.split()[0]
            elif l.startswith('\t'):
                m = re.match(r"\s*lin\s+'?([A-Za-z_][\w]*(?:'(?!\s*=)[\w']*)?)'?\s*=", l[1:])
                if m and commit:
                    if commit not in claude:
                        msg = subprocess.run(['git', '-C', GRAMMARS, 'log', '-1', '--format=%B', commit],
                                             capture_output=True, text=True).stdout
                        claude[commit] = 'Co-Authored-By: Claude' in msg
                    if claude[commit]:
                        out[m.group(1)] = commit[:7]
    return out


# ------------------------------------------------------------- main

def main():
    g = pgf.readPGF(os.path.join(ROOT, 'share', 'InformathFull.pgf'))
    concrete = {l: g.languages['Informath' + l] for l in LANGS}
    trees = table_trees()
    count = uses()
    words = collections.Counter()
    entries = collections.Counter()
    example = {}
    lexical = {f for f in g.functions if not g.functionType(f).hypos and '_' in f}
    for dk, ts in trees.items():
        n = count.get(lean_name(dk), 0)
        seen = set()
        for t in ts:
            seen |= set(w for w in re.findall(r"[A-Za-z_][\w']*", t) if w in lexical)
        for w in seen:
            words[w] += n
            entries[w] += 1
            if n >= count.get(lean_name(example.get(w, '')), -1):
                example[w] = dk
    probes = Probes(g, list(concrete.values()), words)
    by_claude = {l: claude_lines(l) for l in LANGS}
    rows = []
    for w, n in sorted(words.items(), key=lambda wn: (-wn[1], wn[0])):
        tree = probes.sentence(w)
        lins = {}
        for l in LANGS:
            c = concrete[l]
            if not c.hasLinearization(w):
                lins[l] = '(missing)'
            elif tree is None:
                lins[l] = ''
            else:
                try:
                    lins[l] = unlex(c.linearize(pgf.readExpr(tree)))
                except pgf.PGFError:
                    lins[l] = '(missing)'
        rows.append((w, g.functionType(w).cat, n, entries[w], lean_name(example[w]), lins,
                     [l for l in LANGS if w in by_claude[l]]))
    os.makedirs('doc', exist_ok=True)
    with open('doc/word-review.tsv', 'w', encoding='utf-8') as f:
        f.write('\t'.join(['rank', 'word', 'category', 'uses', 'entries', 'example']
                          + [NAMES[l] for l in LANGS] + ['written by Claude in']) + '\n')
        for i, (w, cat, n, e, ex, lins, cl) in enumerate(rows, 1):
            f.write('\t'.join([str(i), w, cat, str(n), str(e), ex] + [lins[l] for l in LANGS]
                              + [' '.join(cl)]) + '\n')
    cell = lambda s: s.replace('|', '\\|')
    with open('doc/word-review.md', 'w', encoding='utf-8') as f:
        f.write('# The words of the Mathlib entries, for review\n\n')
        f.write('Made by `scripts/word-review.py` (Informath %s). The words of Informath\'s grammar that the\n'
                'symbol table entries of mathlib-informath use (%d words), each in a small sentence in every\n'
                'language, sorted by how often Mathlib\'s statements use the constants whose entries contain\n'
                'them. The %d most used are below; all of them are in [word-review.tsv](word-review.tsv),\n'
                'which GitHub shows as a searchable table.\n\n'
                % (subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'], capture_output=True,
                                  text=True).stdout.strip(), len(rows), min(TOP, len(rows))))
        f.write('**Most in need of review** are the linearizations that Claude wrote, marked in the last\n'
                'column with their language (FR, DE, CS, SV, EN): agents wrote them in one pass, from the\n'
                'English word and the function name, without a native speaker. A word with no mark there\n'
                'is defined by hand, or in no language-specific line at all (prepositions and proper names\n'
                'come from shared functors and the RGL). Corrections go to the\n'
                'word modules of [Informath](https://github.com/GrammaticalFramework/informath/tree/main/grammars)\n'
                '(`WikidataWordsGer.gf`, `MathlibFre.gf`, ...; the function name finds the line).\n\n')
        n_cl = {l: sum(1 for r in rows if l in r[6]) for l in LANGS}
        f.write('| | %s |\n|---|%s\n' % (' | '.join(NAMES[l] for l in LANGS), '---:|' * len(LANGS)))
        f.write('| words written by Claude | %s |\n' % ' | '.join(str(n_cl[l]) for l in LANGS))
        f.write('| words missing | %s |\n\n' % ' | '.join(
            str(sum(1 for r in rows if r[5][l] == '(missing)')) for l in LANGS))
        short = {'Eng': 'EN', 'Fre': 'FR', 'Ger': 'DE', 'Cze': 'CS', 'Swe': 'SV'}
        f.write('| # | word | uses | example | %s | by Claude |\n' % ' | '.join(NAMES[l] for l in LANGS))
        f.write('|---:|---|---:|---|%s---|\n' % ('---|' * len(LANGS)))
        for i, (w, cat, n, e, ex, lins, cl) in enumerate(rows[:TOP], 1):
            f.write('| %d | `%s` | %d | `%s` | %s | %s |\n'
                    % (i, w, n, cell(ex), ' | '.join(cell(lins[l]) for l in LANGS),
                       ' '.join(short[l] for l in cl)))
    print('%d words -> doc/word-review.md (top %d), doc/word-review.tsv; by Claude: %s'
          % (len(rows), min(TOP, len(rows)), ', '.join('%s %d' % (l, n_cl[l]) for l in LANGS)))


if __name__ == '__main__':
    main()
