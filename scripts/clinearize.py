"""Linearization with GF's C runtime (the Python bindings, pgf), and Informath's
unlexer (Lexing.unlextex) ported to Python, for the languages whose
linearization in RunInformath (GF's Haskell runtime) is slow: German takes
seconds to minutes on a long statement there, and milliseconds here.

    import clinearize
    lin = clinearize.Linearizer(pgf_file, 'InformathGer')
    lin(tree_string)    # -> the reading, unlexed as RunInformath's 'lin'
"""
import json, os, re, select, subprocess, sys
import pgf

PUNCT, MAJOR, MINOR = '.?!,:;', '.?!', ',:;'
PAREN, OPENING, CLOSING, SPECIAL = '()[]{}', '([{', ')]}', '%&/#"'
END_ITEMIZE = '\\end{itemize}'


def capit(s):
    return s[:1].upper() + s[1:]


def uncapit(s):
    return s[:1].lower() + s[1:]


def keep_first_case(toks, s):
    """A text segment keeps the case of its first letter, which unlex_text
    capitalizes (Lexing.hs keepFirstCase: German nouns after a formula)."""
    if toks and toks[0][:1].isalpha() and s:
        return toks[0][0] + s[1:]
    return s


# German compounds (Informath's UtilitiesGer.compoundCN), whose parts are joined by &@:
# the second part uncapitalized, and a linking s after -ung, -ion, -tät, -heit, -keit
# and -schaft (Stabilisator&@Äquivalenz, Funktion&@Raum: Stabilisatoräquivalenz,
# Funktionsraum); as Informath's Lexing.compoundTok
def compound(s):
    return re.sub(r'(ung|ion|tät|heit|keit|schaft)?&@(.)',
                  lambda m: (m.group(1) + 's' if m.group(1) else '') + m.group(2).lower(), s)


def bind_tok(ws):
    out = []
    i = 0
    while i < len(ws):
        w = ws[i]
        if w == '&+':
            if out and i + 1 < len(ws):
                out[-1] = out[-1] + ws[i + 1]; i += 2; continue
            i += 1; continue
        if w == '&|':
            if i + 1 < len(ws) and ws[i + 1]:
                ws[i + 1] = capit(ws[i + 1])
            i += 1; continue
        out.append(w); i += 1
    return out


def unlex_text(ws):
    def go(s):
        if not s:
            return ''
        if len(s) == 1:
            return s[0]
        w, c = s[0], s[1]
        if len(c) == 1 and c in PUNCT and len(s) == 2:
            return w + c
        if len(c) == 1 and c in MAJOR:
            return w + c + ' ' + capit(go(s[2:]))
        if len(c) == 1 and c in MINOR:
            return w + c + ' ' + go(s[2:])
        if len(c) == 1 and c in OPENING:
            return w + ' ' + c + go(s[2:])
        if len(c) == 1 and c in CLOSING:
            return w + c + ' ' + go(s[2:])
        return w + ' ' + go(s[1:])
    return capit(go(ws))


def unlex_code(ws):
    out = ''
    for k, w in enumerate(ws):
        if k == len(ws) - 1:
            return out + w
        nxt = ws[k + 1]
        if len(w) == 1 and w in PAREN:
            out += w
        elif len(nxt) == 1 and nxt in CLOSING:
            out += w
        else:
            out += w + ' '
    return out


def split_suffix(w):
    if len(w) > 2 and w[0] == '$' and w[1] == ':' and w[2].isalpha():
        return ['$', w[1:]]
    return [w]


def fixes_after_dollars(s):
    out, i = [], 0
    while i < len(s):
        if s.startswith('$$.', i):
            out.append('.$$'); i += 3
        elif s.startswith('$$,', i):
            out.append(',$$'); i += 3
        elif s.startswith('$. ', i) and i + 3 < len(s):
            out.append('$. ' + s[i + 3].upper()); i += 4
        else:
            out.append(s[i]); i += 1
    return ''.join(out)


DOLLARS = {'$', '$$', '\\[', '\\]', '\\(', '\\)'}


def unlex_mixed(ws):
    ws = [x for w in bind_tok(ws) for x in split_suffix(compound(w))]
    parts, env, s = [], False, ws
    while s:
        k = next((i for i, w in enumerate(s) if w in DOLLARS), None)
        if k is None:
            parts.append(unlex_code(s) if env else keep_first_case(s, unlex_text(s)))
            break
        t, c, m = s[:k], s[k], s[k + 1:]
        parts.append(unlex_code(t) if env else keep_first_case(t, unlex_text(t)))
        if env:
            if m and len(m[0]) == 1 and m[0] in PUNCT:
                parts.append(c)
            elif m and len(m[0]) > 1 and m[0][0] == ':' and m[0][1].isalpha():
                parts.append(c)
            else:
                parts.append(c + ' ')
        else:
            parts.append(' ' + c)
        env, s = not env, m
    return fixes_after_dollars(capit(''.join(parts)))


def no_stop_after_items(s):
    return s.replace(END_ITEMIZE + '.', END_ITEMIZE)


def unlextex(s):
    return no_stop_after_items(unlex_mixed(s.split()).lstrip())


class Linearizer:
    def __init__(self, pgf_file, lang):
        self.concr = pgf.readPGF(pgf_file).languages[lang]

    def tokens(self, tree):
        """The tokens of the linearization, with BIND as &+ (as the Haskell
        runtime gives them), so that the unlexer sees the same input."""
        out = []
        def walk(b):
            for x in b:
                if isinstance(x, str):
                    out.extend(x.split())
                elif isinstance(x, pgf.Bracket):
                    walk(x.children)
                else:   # pgf.BIND
                    out.append('&+')
        walk(self.concr.bracketedLinearize(pgf.readExpr(tree)))
        # the bind before punctuation (SOFT_BIND in the grammar) is a plain
        # space in the Haskell runtime's output, which the unlexer expects
        return [w for k, w in enumerate(out)
                if not (w == '&+' and k + 1 < len(out) and len(out[k + 1]) == 1 and out[k + 1] in PUNCT)]

    def __call__(self, tree):
        try:
            toks = self.tokens(tree)
            if toks:
                return unlextex(' '.join(toks))
            # nothing: a word without a linearization, which linearize shows
            return self.concr.linearize(pgf.readExpr(tree))
        except pgf.PGFError:
            # a function without a linearization: bracketedLinearize refuses
            # the tree, linearize shows it as [f], which build-index.py takes
            # as no reading (PLACEHOLDER)
            return self.concr.linearize(pgf.readExpr(tree))


class Worker:
    """A Linearizer in a child process, with a time limit per tree: a few
    German trees make the C runtime (like the Haskell one) take minutes and
    gigabytes. A tree that runs over the limit gives None, and the child is
    started again. Usage: w = Worker(pgf_file, lang); w(tree, seconds)."""

    def __init__(self, pgf_file, lang):
        self.args, self.proc = [sys.executable, '-u', os.path.abspath(__file__), pgf_file, lang], None

    def start(self):
        self.proc = subprocess.Popen(self.args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.proc.stdout.readline()          # 'ready': the grammar is loaded

    def stop(self):
        if self.proc:
            self.proc.kill()
            self.proc.wait()
        self.proc = None

    def __call__(self, tree, seconds=10):
        if not self.proc:
            self.start()
        self.proc.stdin.write(json.dumps(tree) + '\n')
        self.proc.stdin.flush()
        if not select.select([self.proc.stdout], [], [], seconds)[0]:
            self.stop()
            return None
        line = self.proc.stdout.readline()
        if not line:
            self.stop()
            return None
        return json.loads(line)


if __name__ == '__main__':
    # the child of Worker: a tree (JSON string) per line in, its linearization out
    lin = Linearizer(sys.argv[1], sys.argv[2])
    print('ready', flush=True)
    for line in sys.stdin:
        try:
            out = lin(json.loads(line))
        except Exception:
            out = ''
        print(json.dumps(out), flush=True)
