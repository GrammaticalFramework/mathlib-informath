#!/usr/bin/env python3
"""The readings of the claims shown on index.html (MAIN and STEPS of
make-html.py) made again with Informath and the current symbol tables, without
reading the whole book:

    INFORMATH_ROOT=$HOME/claude/informath python3 scripts/read-claims.py [-n] [<Lean name> ...]
    python3 scripts/make-html.py

With Lean names, those declarations are read instead of the claims (those
that the book's reading left with an older reading, for instance).

The new readings and their macros go into work/index.json (with -n, they are
only printed). The macros of a table are numbered by their place in it, so the
new ones are renamed where the book has another macro of the same name.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, '..', 'work')
MI = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
EXPORT = os.path.abspath(os.path.join(HERE, '..', 'exporter', 'out'))
os.environ.setdefault('INFORMATH_ROOT', os.path.abspath(os.path.join(MI, '..', 'informath')))
os.environ['LANGUAGES'] = 'Eng'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


sys.path.insert(0, HERE)
from selfnames import rename_self
dry = '-n' in sys.argv[1:]
names = [a for a in sys.argv[1:] if a != '-n']
sys.argv = [sys.argv[0]]
html = load('make_html', os.path.join(HERE, 'make-html.py'))
bi = load('build_index', os.path.join(MI, 'build-index.py'))
bi.RUN = bi.informath()
bi.TMP = os.path.join(WORK, '.claims-')
index = json.load(open(os.path.join(WORK, 'index.json')))
decls = {d['lean']: d for d in index['declarations']}
claims = [decls[n] for n in names or [n for n, _ in html.MAIN + html.STEPS] if n in decls]
hides = sorted({os.path.join(EXPORT, d['module'] + '-hide.dkgf') for d in index['declarations']})
tables = [os.path.join(MI, t) for t in bi.TABLES] + [os.path.join(HERE, '..', t) for t in ('grh-names.dkgf', 'grh.dkgf')]
bi.TABLE = bi.write('table.dkgf', ''.join(open(t).read() + '\n' for t in tables + hides if os.path.exists(t)))
verbal = bi.verbal_table()
dk = bi.write('claims.dk', '\n\n'.join(rename_self(d['dedukti'].split(' :=')[0].rstrip('. \n').removeprefix('thm ') + '.' if d['kind'] == 'theorem' else d['dedukti'].strip())
                                      for d in claims) + '\n')
if names:
    # one at a time, at most READ_TIMEOUT seconds each (120; some take RunInformath far longer)
    import subprocess
    readings = {}
    for d in claims:
        one = bi.write('one.dk', rename_self(d['dedukti'].split(' :=')[0].rstrip('. \n').removeprefix('thm ') + '.'
                                             if d['kind'] == 'theorem' else d['dedukti'].strip()) + '\n')
        try:
            readings.update(bi.verbal_readings(one, verbal, ['Eng'], timeout=int(os.environ.get('READ_TIMEOUT', '120'))))
        except (RuntimeError, subprocess.TimeoutExpired) as e:
            print(d['lean'], 'not read:', str(e).split('\n')[0][:100], flush=True)
else:
    readings = bi.verbal_readings(dk, verbal, ['Eng'])

# the macros of the new readings
new = {}
for l in bi.run('-base=' + dk, verbal):
    m = re.match(r'\\newcommand\{\\(\w+)\}(?:\[(\d+)\])?\{(.*)\}\s*$', l.strip())
    if m:
        new[m.group(1)] = [m.group(3), int(m.group(2))] if m.group(2) else m.group(3)
old = index['macros']


def renamed(text):
    def one(m):
        name = m.group(1)
        if name not in new:
            return m.group(0)
        n = name
        while n in old and old[n] != new[name]:
            n += 'x'
        old[n] = new[name]
        return '\\' + n
    return re.sub(r'\\([A-Za-z]+MACRo[A-Z]+)(?![A-Za-z])', one, text)


for d in claims:
    t = readings.get(d['dk'], {}).get('Eng')
    if t:
        d['readings']['Eng'] = renamed(t)
        d['older'] = []
    print('%s: %s\n' % (d['lean'], d['readings']['Eng'] if t else 'NOT READ') if dry else d['lean'] + (' read' if t else ' NOT READ'))
if dry:
    print(json.dumps({m: old[m] for d in claims for m in re.findall(r'\\([A-Za-z]+MACRo\w+)', d['readings']['Eng']) if m in old}, ensure_ascii=False))
else:
    json.dump(index, open(os.path.join(WORK, 'index.json'), 'w'), ensure_ascii=False, indent=1)
for f in os.listdir(WORK):
    if f.startswith('.claims-'):
        os.remove(os.path.join(WORK, f))
