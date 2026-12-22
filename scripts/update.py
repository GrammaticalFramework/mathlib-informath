#!/usr/bin/env python3
"""Update everything that depends on Mathlib's definitions, in the right order:

    python3 scripts/update.py -check          # tells what is out of date, changes nothing
    python3 scripts/update.py                 # makes it again
    python3 scripts/update.py -new-mathlib    # the same, after moving ../mathlib4 to a new version

  renames      Mathlib's renamings       -> the files written by hand (rename-constants.py)
  counts       the uses of constants     -> out/counts.tsv
  signatures   their Lean signatures     -> out/signatures.tsv
  export       all definitions           -> out/definitions.jsonl
  table        the generated wordings    -> definitions.dkgf
  synopsis     the synoptic view         -> synopsis.html, layers/signatures.tsv
  pages        the definition pages      -> definitions.html, definitions/
  types        Lean types for mathlex    -> ../mathlex/from-mathlib/lean-types.jsonl.gz
  mathlex      the data and its index    -> ../mathlex/from-mathlib/mathlib.jsonl, index/

A step is run if the contents of its inputs have changed since it was last run
(out/update-state.json), so a stopped update goes on from where it was.  The
first failure stops the update.  The version of Mathlib is fixed in
mathlib-version: another one in ../mathlib4 is an error without -new-mathlib.

To move to a new Mathlib, a few times a year:

    (cd ../mathlib4 && git fetch && git checkout <version> && lake exe cache get)
    cp ../mathlib4/lean-toolchain .
    python3 scripts/update.py -new-mathlib

mathlib4, informath and (if wanted) mathlex are the directories beside this one.
Nothing is committed or pushed.  Not included: the informalized modules
(mathlib-informath.html; see Building in README.md), which a new Mathlib makes
out of date too.  Do not compile the GF grammars during an update.
"""
import argparse, fcntl, glob, gzip, hashlib, json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
# the Informath beside this directory, as mathlex uses, whatever INFORMATH_ROOT is in the shell
ROOT = os.environ['INFORMATH_ROOT'] = os.path.abspath(os.path.join(HERE, '..', 'informath'))
MATHLIB, MATHLEX = '../mathlib4', '../mathlex'
STATE, VERSION = 'out/update-state.json', 'mathlib-version'
TYPES = MATHLEX + '/from-mathlib/lean-types.jsonl.gz'
GRAMMAR = [ROOT + '/share/InformathFull.pgf', ROOT + '/share/baseconstants.dk', ROOT + '/share/baseconstants.dkgf']
# The table, the synopsis and the pages use the English grammar (parsing) and the French
# and LaTeX ones (readings), not German, Swedish or Czech: they follow the sources of the
# grammar without those languages instead of the compiled grammar, so that a change in
# German alone does not reread the 41,000 definitions (an hour); mathlex has them all.
# The compiled grammar must be newer than these sources (check_grammar).
OTHER_LANGUAGES = ('Ger', 'Swe', 'Cze', 'Fin', 'Pol')
READING_SOURCES = sorted(p for p in glob.glob(ROOT + '/grammars/*.gf') + glob.glob(ROOT + '/grammars/next/*.gf')
                         if not p.endswith(tuple(l + '.gf' for l in OTHER_LANGUAGES)))
READING_GRAMMAR = READING_SOURCES + [ROOT + '/grammars/Informath.probs', ROOT + '/share/InformathEng.pgf',
                                     ROOT + '/share/baseconstants.dk', ROOT + '/share/baseconstants.dkgf']
TABLES = ['definitions.dkgf', 'mathlib.dkgf', 'structures.dkgf']
MAX_LOSS = 0.05         # an export or a table that loses more than this of its entries is an error
WORKERS = 8


class Failed(Exception):
    pass


def run(args, out=None, stdin=None):
    """a command; with out, its output goes there when it has succeeded"""
    print('  $ ' + ' '.join(args) + (' > ' + out if out else ''), flush=True)
    f = open(out + '.tmp', 'w') if out else None
    try:
        r = subprocess.run(args, stdout=f, input=stdin, text=True)
    finally:
        if f:
            f.close()
    if r.returncode:
        raise Failed('%s: exit code %d' % (args[0], r.returncode))
    if out:
        if not os.path.getsize(out + '.tmp'):
            raise Failed('no output for ' + out)
        os.replace(out + '.tmp', out)


def output(args, cwd=None):
    r = subprocess.run(args, capture_output=True, text=True, cwd=cwd)
    if r.returncode:
        raise Failed('%s: %s' % (' '.join(args), (r.stderr or r.stdout).strip()[-500:]))
    return r.stdout.strip()


def count_entries(path):
    if not os.path.exists(path):
        return 0
    with open(path, encoding='utf-8') as f:
        return sum(1 for l in f if l.startswith('{') or re.match(r'[^#\s]\S* : ', l))


def guarded(path, make):
    """make(), with the old file put back if the new one has lost too many entries"""
    old = open(path, 'rb').read() if os.path.exists(path) else None
    before = count_entries(path)
    try:
        make()
        after = count_entries(path)
        print('  %s: %d entries, before %d' % (path, after, before))
        if after < before * (1 - MAX_LOSS):
            with open(path + '.rejected', 'wb') as f:
                f.write(open(path, 'rb').read())
            raise Failed('%s lost %d of %d entries; the new one is in %s.rejected' % (path, before - after, before, path))
    except BaseException:
        if old is not None:
            with open(path, 'wb') as f:
                f.write(old)
        raise


# ---------------------------------------------------------------- the steps

def renames(state):
    run(['lake', 'env', 'lean', '--run', 'scripts/Renames.lean'], 'out/renames.tsv')
    run([sys.executable, 'scripts/rename-constants.py', '-write'])


def counts(state):
    run(['lake', 'env', 'lean', '--run', 'scripts/Counts.lean'], 'out/counts.tsv')


def signatures(state):
    names = []
    for l in open('out/counts.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if p[1].isdigit() and int(p[1]) > 0 and p[3] not in ('theorem', 'recursor'):
            names.append(p[0])
    run(['lake', 'env', 'lean', '--run', 'scripts/Signatures.lean'], 'out/signatures.tsv', '\n'.join(names) + '\n')


def export(state):
    guarded('out/definitions.jsonl', lambda: run(['lake', 'exe', 'export', '--definitions']))


def table(state):
    guarded('definitions.dkgf', lambda: run([sys.executable, 'definition-table.py']))


def synopsis(state):
    run([sys.executable, 'scripts/synopsis.py'])
    # the revised entries against the new signatures
    run([sys.executable, 'scripts/check-layer.py', 'layers/revised.dkgf'])


def pages(state):
    # build-definitions.py notices new declarations and tables, not a new grammar
    grammar = fingerprint(READING_GRAMMAR)
    new = state.get('pages-grammar') not in (None, grammar)
    run([sys.executable, '-u', 'build-definitions.py', '-workers=%d' % WORKERS] + (['-reread'] if new else []))
    state['pages-grammar'] = grammar


def types(state):
    """the types of the new constants only, unless Mathlib is new"""
    want = output([sys.executable, MATHLEX + '/scripts/symbol_table.py', '.']).split('\n')
    have = {}
    version = fingerprint([VERSION, MATHLEX + '/scripts/LeanTypes.lean'])
    if os.path.exists(TYPES) and state.get('types-version') in (None, version):
        have = {json.loads(l)['lean']: l for l in gzip.open(TYPES, 'rt', encoding='utf-8')}
    todo = [n for n in want if n not in have]
    print('  %d constants, %d without a type' % (len(want), len(todo)))
    if todo:
        tmp = 'out/new-types.jsonl'
        run(['lake', 'env', 'lean', '--run', MATHLEX + '/scripts/LeanTypes.lean'], tmp, '\n'.join(todo) + '\n')
        for l in open(tmp, encoding='utf-8'):
            d = json.loads(l)
            have[d['lean']] = json.dumps(d, ensure_ascii=False, sort_keys=True) + '\n'
        os.remove(tmp)
    missing = [n for n in want if n not in have]
    if len(missing) > MAX_LOSS * len(want):
        raise Failed('%d constants without a Lean type, such as %s' % (len(missing), ', '.join(missing[:5])))
    data = gzip.compress(''.join(have[n] for n in want if n in have).encode(), 9, mtime=0)
    with open(TYPES + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(TYPES + '.tmp', TYPES)
    state['types-version'] = version


def mathlex(state):
    run([sys.executable, MATHLEX + '/scripts/from_mathlib.py'])
    run([sys.executable, MATHLEX + '/scripts/index_html.py'])


LEAN = [VERSION, 'lean-toolchain']
HAND = ['mathlib.dkgf', 'structures.dkgf', 'mapping.tsv', 'binders.txt']
X = MATHLEX + '/from-mathlib/'
# name, function, inputs, outputs that must exist.  The export reads definitions.dkgf too (the
# nouns of classes), which the table makes from the export: that circle is left out on purpose.
STEPS = [
    ('renames', renames, LEAN + ['scripts/Renames.lean', 'scripts/rename-constants.py'], ['out/renames.tsv']),
    ('counts', counts, LEAN + ['scripts/Counts.lean'], ['out/counts.tsv']),
    ('signatures', signatures, LEAN + ['out/counts.tsv', 'scripts/Signatures.lean'], ['out/signatures.tsv']),
    ('export', export, LEAN + HAND + ['Export.lean'], ['out/definitions.jsonl']),
    ('table', table, ['out/definitions.jsonl', 'definition-table.py', 'suggest-entries.py', 'layers/revised.dkgf',
                      'translations.tsv'] + HAND + READING_GRAMMAR, ['definitions.dkgf', 'out/definition-table.tsv']),
    ('synopsis', synopsis, ['out/counts.tsv', 'out/signatures.tsv', 'out/definitions.jsonl', 'out/definition-table.tsv',
                            'scripts/synopsis.py', 'scripts/synopsis-template.html', 'layers/revised.dkgf',
                            'layers/revised-notes.tsv'] + TABLES + READING_GRAMMAR, ['synopsis.html', 'synopsis-data.js', 'layers/signatures.tsv']),
    ('pages', pages, ['out/definitions.jsonl', 'out/definition-table.tsv', 'build-definitions.py', 'build-html.py',
                      'build-index.py'] + TABLES + READING_GRAMMAR, ['definitions.html', 'definitions-data.js', 'definitions/']),
    ('types', types, LEAN + ['out/definitions.jsonl', 'out/signatures.tsv', 'mapping.tsv', MATHLEX + '/scripts/LeanTypes.lean',
                             MATHLEX + '/scripts/symbol_table.py'] + TABLES, [TYPES]),
    ('mathlex', mathlex, [TYPES, X + 'alignments.tsv', 'out/definitions.jsonl', 'out/definition-table.tsv', 'out/signatures.tsv',
                          'definitions/', 'mapping.tsv', MATHLEX + '/scripts/from_mathlib.py', MATHLEX + '/scripts/index_html.py',
                          MATHLEX + '/scripts/symbol_table.py'] + TABLES + GRAMMAR,
     [X + 'mathlib.jsonl', X + 'mathlib.jsonl.gz', MATHLEX + '/mathlex-index.html', MATHLEX + '/index/']),
]


# ---------------------------------------------------------------- what is out of date

def files(paths):
    for p in paths:
        yield from sorted(glob.glob(p + '*.html')) if p.endswith('/') else [p]


def digest(path, memo={}):
    try:
        s = os.stat(path)
    except FileNotFoundError:
        return 'missing'
    key = (path, s.st_mtime_ns, s.st_size)
    if key not in memo:
        with open(path, 'rb') as f:
            memo[key] = hashlib.file_digest(f, 'sha256').hexdigest() if hasattr(hashlib, 'file_digest') else \
                hashlib.sha256(f.read()).hexdigest()
    return memo[key]


def fingerprint(paths):
    return hashlib.sha256(''.join(digest(f) + '\n' for f in files(paths)).encode()).hexdigest()


def inputs_now(inputs):
    return {p: fingerprint([p]) for p in inputs}


def reason(name, inputs, outputs, state):
    """why a step has to be run, or None"""
    gone = [o for o in outputs if not list(f for f in files([o]) if os.path.exists(f))]
    if gone:
        return 'missing: ' + ', '.join(gone)
    old = state['steps'].get(name)
    if old is None:
        return 'not run by update.py before'
    new = inputs_now(inputs)
    changed = [p for p in new if old.get(p) != new[p]]
    return 'changed: ' + ', '.join(os.path.relpath(p) for p in changed) if changed else None


def check_grammar():
    """the compiled grammars are newer than their sources: a step that follows the sources
    must not read a grammar compiled before they changed"""
    eng = [p for p in READING_SOURCES if not p.endswith('Fre.gf')]
    for pgf, sources in ((ROOT + '/share/InformathFull.pgf', READING_SOURCES + glob.glob(ROOT + '/grammars/*.gf')),
                         (ROOT + '/share/InformathEng.pgf', eng)):
        newest = max(sources, key=os.path.getmtime)
        if os.path.getmtime(pgf) < os.path.getmtime(newest):
            raise Failed('%s is older than %s: compile the grammars first (make full_grammar, '
                         'make -B share/InformathEng.pgf in %s)' % (os.path.relpath(pgf), os.path.relpath(newest), ROOT))


def check_mathlib(new_mathlib, dry):
    """the version of Mathlib is the one of mathlib-version, and it is built"""
    head = output(['git', 'rev-parse', 'HEAD'], MATHLIB)
    when = output(['git', 'log', '-1', '--format=%cs'], MATHLIB)
    if output(['git', 'status', '--porcelain', '--untracked-files=no'], MATHLIB):
        raise Failed('%s has uncommitted changes' % MATHLIB)
    if open('lean-toolchain').read().split() != open(MATHLIB + '/lean-toolchain').read().split():
        raise Failed('another Lean version in Mathlib: cp %s/lean-toolchain .' % MATHLIB)
    pinned = open(VERSION).read().split() if os.path.exists(VERSION) else None
    if pinned and pinned[0] != head and not new_mathlib:
        raise Failed('%s is at %s (%s), mathlib-version says %s (%s): check that one out, or give -new-mathlib'
                     % (MATHLIB, head[:10], when, pinned[0][:10], pinned[1]))
    # not to compile Mathlib from its sources for hours
    r = subprocess.run(['lake', 'build', '--no-build', 'Mathlib'], cwd=MATHLIB, capture_output=True, text=True)
    if r.returncode:
        raise Failed('Mathlib is not built: (cd %s && lake exe cache get)' % MATHLIB)
    print('Mathlib %s of %s' % (head[:10], when))
    if not dry and (not pinned or pinned[0] != head):
        with open(VERSION, 'w') as f:
            f.write('%s %s\n' % (head, when))
    return bool(pinned) and pinned[0] != head


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('-check', action='store_true', help='tell what is out of date (exit code 1 if something is), change nothing')
    ap.add_argument('-new-mathlib', action='store_true', help='accept the version in ../mathlib4 and write it in mathlib-version')
    ap.add_argument('-to', choices=[s[0] for s in STEPS], help='stop after this step')
    opt = ap.parse_args()
    os.makedirs('out', exist_ok=True)
    lock = open('out/.update-lock', 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit('another update is running')
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    state.setdefault('steps', {})
    start, stale = time.time(), []
    try:
        new = check_mathlib(opt.new_mathlib, opt.check)
        check_grammar()
        if not opt.check:
            run(['lake', 'build', 'export'])
        for name, step, inputs, outputs in STEPS:
            if name in ('types', 'mathlex') and not os.path.isdir(MATHLEX):
                print('%-11s skipped, no %s' % (name, MATHLEX))
                continue
            why = reason(name, inputs, outputs, state)
            if why is None and opt.check and stale:
                why = 'perhaps, after ' + ', '.join(stale)
            elif why and opt.check:
                stale.append(name)
            print('%-11s %s' % (name, why or 'up to date'), flush=True)
            if not opt.check and why:
                t = time.time()
                # the inputs as they are before the step: one changed meanwhile makes it run again;
                # but the renamings change files that are inputs of later steps only
                before = inputs_now(inputs)
                step(state)
                state['steps'][name] = before
                with open(STATE + '.tmp', 'w') as f:
                    json.dump(state, f, indent=1, sort_keys=True)
                os.replace(STATE + '.tmp', STATE)
                print('%-11s done in %d min %02d s' % (name, *divmod(int(time.time() - t), 60)), flush=True)
            if name == opt.to:
                break
    except Failed as e:
        sys.exit('STOPPED: %s' % e)
    if opt.check:
        sys.exit(1 if stale else 0)
    print('finished in %d min; to review and commit: git status here%s' % (
        (time.time() - start) / 60, ' and in ' + MATHLEX if os.path.isdir(MATHLEX) else ''))
    if new:
        print('A new Mathlib: the informalized modules (Building in README.md) are to be made again too.')


if __name__ == '__main__':
    main()
