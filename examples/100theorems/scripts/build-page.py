"""index.html: the theorems of the list of 100 proved in Lean, informalized, in
mathlib-informath's format (build-html.py).

    python3 scripts/build-page.py      # work/index.json -> index.html
"""
import collections, html, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
MI = os.path.abspath(os.path.join(ROOT, '..', '..'))
os.environ.setdefault('MATHLIB', os.path.abspath(os.path.join(MI, '..', 'mathlib4')))
sys.path[:0] = [MI, HERE]
from listed import theorems, listed, DEFINITIONS          # noqa: E402
from remarks import REMARKS, UNREAD, HAND                  # noqa: E402
spec = importlib.util.spec_from_file_location('build_html', os.path.join(MI, 'build-html.py'))
bh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bh)
COMMIT = '15cf10d19dfd4cdee9602318e271fa3ce99c454d'        # the checkout of Mathlib
NEWER = 'f1d23bf8abfec4356d6244d4312d37a6d53bc89a'         # Mathlib with the Lindemann-Weierstrass theorem
TITLE = 'The 100 theorems informalized'
LIST = 'https://leanprover-community.github.io/100.html'
FREEK = 'https://www.cs.ru.nl/~freek/100/'

index = json.load(open(os.path.join(ROOT, 'work', 'index.json')))
decls = index['declarations']
by_name = {d['lean']: d for d in decls}
esc = lambda s: html.escape(str(s))
LEANPROVER = {int(n): e for n, e in json.load(open(os.path.join(ROOT, 'leanprover.json'))).items()}


def pieces(thm):
    """The declarations of exporter/external/<thm>.lean: {line of the start:
    (url with its line, text)}; each piece follows its line '-- from: url#Lk'."""
    lines = open(os.path.join(ROOT, 'exporter', 'external', thm + '.lean')).read().split('\n')
    out = []
    for i, l in enumerate(lines):
        if l.startswith('-- from: '):
            out.append((i + 2, l[len('-- from: '):].strip()))
    return out, lines


def external(thm):
    """The entries of a file of linked statements, with their sources there."""
    froms, lines = pieces(thm)
    out = []
    for d in decls:
        if d['module'] != thm:
            continue
        before = [(n, u) for n, u in froms if n <= d['nameLine']]
        if not before:
            continue
        start, url = before[-1]
        old, bh.MATHLIB = bh.MATHLIB, os.path.join(ROOT, 'exporter', 'external')
        d = dict(d, source=bh.source(thm, d), sourceModule=url.split('#')[0].split('/')[-1][:-5], url=url)
        bh.MATHLIB = old
        m = re.search(r'#L(\d+)', url)
        d['nameLine'] = int(m.group(1)) if m else 1
        out.append((start, d))
    return out


def own_source(d):
    """Mathlib's source, for the declarations of Mathlib newer than the checkout."""
    if d['module'].startswith('MathlibNewer'):
        path = os.path.join(ROOT, 'exporter', d['module'].replace('.', '/') + '.lean')
        ls = open(path).read().split('\n')
        sub = d['module'].split('.')[-1]
        d = dict(d, url='https://github.com/leanprover-community/mathlib4/blob/%s/Mathlib/NumberTheory/'
                        'Transcendental/Lindemann/%s.lean' % (NEWER, sub))
        old, bh.MATHLIB = bh.MATHLIB, os.path.join(ROOT, 'exporter')
        d['source'] = bh.source(d['module'], d)
        bh.MATHLIB = old
        d['sourceModule'] = sub
    return d


def used(text):
    """The macros that the page uses, with the macros that theirs use."""
    macros, seen = index['macros'], {}
    todo = set(re.findall(r'\\([A-Za-z]+)', text))
    while todo:
        n = todo.pop()
        if n in macros and n not in seen:
            seen[n] = macros[n]
            todo |= set(re.findall(r'\\([A-Za-z]+)', json.dumps(macros[n]).replace('\\\\', '\\')))
    return seen


def field_of(d):
    """A field of a structure: declared inside the structure's lines."""
    if d['kind'] == 'constructor':
        return False
    owner = by_name.get(d['lean'].rsplit('.', 1)[0])
    return bool(owner and owner['module'] == d['module'] and owner['kind'] in ('inductive', 'structure', 'class')
                and owner['line'] <= d['line'] and d['endLine'] <= owner['endLine'] and d is not owner)


langs = index['languages']
where = {d['lean']: 'index.html' for d in decls}
counts = collections.Counter()
toc, body = [], []
repo = lambda u: re.match(r'https://github.com/([^/]+/[^/]+)/', u + '/')
names = lambda t: ' and '.join(t) if isinstance(t, list) else str(t)


def fold_proof(h):
    """The Lean source of a theorem: its statement, and its proof closed until
    clicked."""
    def fold(m):
        text = html.unescape(m.group(1))
        proof = bh.after_assign(text)
        if proof is None or not proof.strip():
            return m.group(0)
        statement = text[:len(text) - len(proof)]
        if proof.startswith('\n'):
            proof = proof[1:]
        else:                       # := by, := term: on the statement's last line
            proof = proof.strip()
        n = len(proof.split('\n'))
        return ('<pre class=lean>%s</pre><details class=leanproof><summary>Lean proof, %d line%s</summary>'
                '<pre class=lean>%s</pre></details>' % (esc(statement.rstrip()), n, '' if n == 1 else 's', esc(proof)))
    return re.sub(r'<pre class=lean>(.*?)</pre>', fold, h, count=1, flags=re.S)


def entry(d, note=None):
    h = bh.entry_html(d, langs, COMMIT, where)
    if d['kind'] == 'theorem':
        h = fold_proof(h)
    if note:
        h = h[:-len('</div>')] + '<div class="row"><div class=lab>Note</div><div><div class=text>%s</div></div></div></div>' % note
    return h


for n, e in theorems().items():
    n = int(n)
    title = LEANPROVER[n]['title']
    main = [own_source(by_name[x]) for x in listed(e) if x in by_name]
    defs = [by_name[x] for x in DEFINITIONS.get(n, []) if x in by_name]
    ext = [x for t in sorted({d['module'] for d in decls if re.fullmatch(r'Thm%02d[ab]?' % n, d['module'])})
           for x in external(t)]
    formal = bool(main or ext or e.get('links') or e.get('decl') or e.get('decls') or e.get('statement'))
    # the authors and the links of the list: docs and source of each declaration, and the repositories
    meta = [esc(LEANPROVER[n]['author']) + '.'] if LEANPROVER[n]['author'] else []
    groups = collections.OrderedDict()
    for t, u, decl in LEANPROVER[n]['links']:
        if not t.startswith('http'):            # an address inside the note, which follows
            groups.setdefault(decl, []).append('<a href="%s">%s</a>' % (esc(u), esc(t)))
    if groups:
        meta.append('Sources: ' + '; '.join(
            ('<code>%s</code> ' % esc(d) if d else '') + ', '.join(us) for d, us in groups.items()) + '.')
    if e.get('note'):
        note = e['note'].strip()
        note = esc(note[0].upper() + note[1:] + ('' if note.endswith('.') else '.'))
        note = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', note)
        note = re.sub(r'(?<!")(https?://[^\s<>"]*[^\s<>".,])', r'<a href="\1">\1</a>', note)
        meta.append(re.sub(r'`([^`]+)`', r'<code>\1</code>', note))
    if n in HAND:
        meta.append(HAND[n])
    if n in UNREAD:
        status = 'noread'
    elif n == 74:
        status = 'core'
    elif ext:
        status = 'linked'
    elif main:
        status = 'archive' if all(d['module'].startswith('Archive') for d in main) else 'mathlib'
    else:
        status = 'open'
    counts[status] += 1
    LABEL = {'mathlib': 'Mathlib', 'archive': 'Mathlib’s Archive', 'linked': 'linked repository', 'core': 'Lean',
             'noread': 'not read', 'open': 'not formalized in Lean'}
    toc.append('<li value="%d"><a href="#thm%d">%s</a> <span class="st %s">%s</span></li>'
               % (n, n, esc(title), status, LABEL[status]))
    out = ['<h2 id="thm%d">%d. %s <span class=lists><a href="%s#%d">Lean list</a> · <a href="%s#%d">Wiedijk’s list</a></span></h2>'
           % (n, n, esc(title), LIST, n, FREEK, n)]
    if meta:
        out.append('<p class=meta>%s</p>' % ' '.join(meta))
    if status == 'open':
        out.append('<p class=meta>The list has no Lean proof of this theorem.</p>')
    if n in UNREAD:
        why, items = UNREAD[n]
        out.append('<p class=meta>%s</p>' % why)
        for name, kind, url, src in items:
            out.append('<div class=entry><span class=name>%s</span><span class="k theorem">%s</span>'
                       '<a class=src href="%s">%s</a><div class=row><div class=lab>Lean</div><div>'
                       '<pre class=lean>%s</pre></div></div></div>'
                       % (esc(name), kind, esc(url), esc(url.split('/')[-1].split('#')[0]), esc(src)))
    # the statement first, and then the definitions that it uses
    statements = [d for d in main]
    ext_thms = [d for _, d in ext if d['kind'] == 'theorem' and not field_of(by_name[d['lean']])]
    ext_thms += [d for _, d in ext if d['lean'].endswith('isAlgClosure') and d not in ext_thms]
    ext_defs = [d for _, d in ext if d not in ext_thms and not field_of(by_name[d['lean']])]
    out += [entry(d, REMARKS.get(d['lean'])) for d in statements + ext_thms]
    ds = defs + ext_defs
    if ds:
        out.append('<details class=defs><summary>The definitions that the statement%s: %d</summary>%s</details>'
                   % (' uses' if len(statements + ext_thms) == 1 else 's use', len(ds),
                      ''.join(entry(d, REMARKS.get(d['lean'])) for d in ds)))
    body.append('\n'.join(out))
    counts['theorems'] += len(statements + ext_thms)
    counts['definitions'] += len(ds)

head = open(os.path.join(HERE, 'head.html')).read()
for k, v in {'COMMIT': COMMIT, 'SHORT': COMMIT[:7], 'LIST': LIST, **{k.upper(): v for k, v in counts.items()}}.items():
    head = head.replace('{%s}' % k, str(v))
EXTRA_CSS = """<style>
 ol.toc{columns:22rem;column-gap:3rem;padding-left:2.2rem;font-size:.93em} ol.toc li{break-inside:avoid;margin:.12rem 0}
 .st{font-size:.8em;color:#666} .st.linked{color:#7a4b00} .st.noread,.st.open{color:#a11}
 h2 .lists,h2 .lists a{font-size:.8rem;font-weight:normal} h2 .lists a{margin:0;float:none}
 p.meta{font-size:.93em;color:#333;margin:.3rem 0} details.leanproof>summary{cursor:pointer;color:#0645ad;font-size:.9em}
 details.defs{margin:.4rem 0 1rem}
 details.defs>summary{cursor:pointer;color:#0645ad;margin:.4rem 0}
</style>"""
contents = '<ol class=toc>%s</ol>' % ''.join(toc)
full = '\n'.join(body)
text = bh.page(TITLE, head + contents + bh.lang_switch(langs), full, used(head + full), EXTRA_CSS)
# the formula of Hilbert's axioms is longer than MathJax's buffer
text = re.sub(r'\*(<em>[^<]*</em>)\*', r'\1', text)          # **bold** of the docstrings
text = text.replace('  tex: {', '  tex: { maxBuffer: 50 * 1024,', 1)
open(os.path.join(ROOT, 'index.html'), 'w').write(text)
print(dict(counts), '-> index.html, %d KB' % (len(text) // 1000))
