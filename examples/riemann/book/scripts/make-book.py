#!/usr/bin/env python3
r"""The informalization of grh-lean (compact edition) as one book, to be read
from beginning to end: grh-book.tex, typeset as grh-book.pdf.

    python3 scripts/make-book.py                  # -> grh-book.tex
    latexmk -xelatex grh-book.tex                 # -> grh-book.pdf

The book has an introduction on how it was made, the main theorem and the
main steps of the proof as on index.html, and then every file of the web
pages (pages/<Module>.html) in the same order and with the same numbers:
the files under the folders of the source as chapters, each declaration with
Informath's reading of its statement (work/index.json), the comment of the
source, and for a theorem its proof of one line, the declarations of the
project it names (linked to their statements in the book) and the theorems of
Mathlib it names. make-html.py gives the order, the numbering and the
citations, so that the book and the web pages agree.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.abspath(os.path.join(HERE, '..'))
WORK = os.path.join(BOOK, 'work')
OUT = os.path.join(BOOK, 'grh-book.tex')

_spec = importlib.util.spec_from_file_location('make_html', os.path.join(HERE, 'make-html.py'))
mh = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mh)


def esc(s):
    """Text in LaTeX, special characters escaped."""
    return (s.replace('\\', '\\textbackslash{}').replace('_', '\\_').replace('&', '\\&').replace('%', '\\%')
            .replace('#', '\\#').replace('{', '\\{').replace('}', '\\}').replace('$', '\\$')
            .replace('^', '\\^{}').replace('~', '\\~{}'))


def target(name):
    return 'd:' + re.sub(r"[^A-Za-z0-9.]", lambda m: '-%d-' % ord(m.group(0)), name)


def url(u):
    return u.replace('\\', '/').replace('#', '\\#').replace('%', '\\%')


DEF = re.compile(r'\\newcommand\{\\(\w+)\}(?:\[(\d+)\])?\{(.*)\}\s*$')
ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix']
END = re.compile(r'\\(end\w+)')


# the commands that take an argument: an argument after them stays braced
ARGCMDS = ('bar|overline|underline|hat|widehat|tilde|widetilde|vec|dot|ddot|check|breve|acute|grave|sqrt|'
           'mathrm|mathbb|mathcal|mathfrak|mathscr|mathsf|mathbf|mathit|boldsymbol|operatorname|text|'
           'overrightarrow|overleftarrow|overbrace|underbrace|not|left|right|big|Big|bigg|Bigg')


def ends_with_script(body):
    """Whether body ends with a superscript or a subscript (e^{x}, x_1)."""
    b = body.rstrip()
    if b.endswith('}'):
        depth, i = 0, len(b) - 1
        while i >= 0:
            depth += {'}': 1, '{': -1}.get(b[i], 0)
            if depth == 0:
                break
            i -= 1
        return b[:i].rstrip().endswith(('^', '_')) and not b[:i].rstrip().endswith(('\\^', '\\_'))
    return len(b) > 1 and b[-2] in '^_'


def define(name, arity, body):
    """A macro definition; more than nine arguments in two steps (as
    godement-index/rocq/book/make-book.py)."""
    name = END.sub(lambda m: '\\X' + m.group(1), '\\' + name)[1:]
    # the arguments bare, so that a long formula can break inside them; braced
    # only next to a superscript or subscript (x^{-1}) and after a command (\bar{x}); and \left( \right) as
    # plain parentheses, which can break too
    body = re.sub(r'(?<![\^_])#(\d+)(?![\^_])', r'#\1', body)
    body = re.sub(r'#(\d+)(?=\s*[\^_])|(?<=[\^_])(\s*)#(\d+)|(\\(?:%s)\s*)#(\d+)' % ARGCMDS,
                  lambda m: (m.group(4) or m.group(2) or '') + '{#%s}' % (m.group(1) or m.group(3) or m.group(5)), body)
    body = re.sub(r'\\(left|right)\s*([()\[\]])', r'\2', body)
    body = re.sub(r',\s*', r',\\allowbreak ', body)
    # a body that ends with a superscript or subscript is one group: x^{-1} followed by ^n
    # would be a double superscript in LaTeX
    if ends_with_script(body):
        body = '{' + body + '}'
    if arity <= 9:
        return '\\providecommand{\\%s}%s{%s}' % (name, '[%d]' % arity if arity else '', body)
    store = ''.join('\\def\\%sArg%s{#%d}' % (name, ROMAN[i], i + 1) for i in range(9))
    rest = body
    for i in range(arity, 9, -1):
        rest = rest.replace('#%d' % i, '#@%d' % (i - 9))
    for i in range(9, 0, -1):
        rest = rest.replace('#%d' % i, '\\%sArg%s{}' % (name, ROMAN[i - 1]))
    rest = rest.replace('#@', '#')
    return ('\\providecommand{\\%s}[9]{%s\\%sRest}\n\\providecommand{\\%sRest}[%d]{%s}'
            % (name, store, name, name, arity - 9, rest))


def macros(index, used):
    """The definitions of the macros that the readings use, and of those
    that their definitions use."""
    out = []
    todo, used = list(used), set()
    while todo:
        k = todo.pop()
        if k in used or k not in index.get('macros', {}):
            continue
        used.add(k)
        v = index['macros'][k]
        todo += re.findall(r'\\([A-Za-z]+)', v[0] if isinstance(v, list) else v)
    for k, v in index.get('macros', {}).items():
        if k in used:
            body, arity = (v[0], int(v[1])) if isinstance(v, list) else (v, 0)
            out.append(define(k, arity, body))
    return '\n'.join(out)


PREAMBLE = r'''\documentclass[10pt,openany]{book}
\usepackage[english]{babel}
\usepackage[a4paper,margin=2.2cm]{geometry}
\usepackage{fontspec}
\usepackage{amsmath,amssymb,mathrsfs}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage[most]{tcolorbox}
\usepackage[hidelinks]{hyperref}
\setsansfont{Arial Unicode MS}
\newfontfamily\leanfont[Scale=0.85]{Arial Unicode MS}
\definecolor{lnk}{HTML}{0645AD}
\definecolor{frame}{HTML}{1F4E79}
\setlist[itemize]{nosep,leftmargin=1.6em}
\newtcolorbox{srccomment}{breakable,colback=gray!5,colframe=gray!40,boxrule=0.4pt,arc=2pt,
  left=5pt,right=5pt,top=2pt,bottom=2pt,fontupper=\footnotesize\sffamily}
\newtcolorbox{claim}{breakable,colback=blue!2,colframe=frame,boxrule=0pt,leftrule=2pt,arc=0pt,
  left=6pt,right=6pt,top=3pt,bottom=3pt}
\newcommand{\decl}[4]{\par\medskip\noindent\hypertarget{#3}{}\textbf{#1}\enspace
  {\footnotesize\href{#4}{\color{lnk}\texttt{#2}}}\par\nopagebreak\noindent}
\newcommand{\lcite}[2]{\hyperlink{#1}{\color{lnk}\texttt{#2}}}
\newcommand{\xcite}[2]{\href{#1}{\color{lnk}\texttt{#2}}}
\newcommand{\lean}[1]{{\leanfont #1}}
\usepackage{ragged2e}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2pt}
\emergencystretch=3em
\sloppy
'''

INTRO = r'''\chapter*{Introduction}\addcontentsline{toc}{chapter}{Introduction}\markboth{Introduction}{Introduction}

This book is an informalization of
\href{https://github.com/lsernau/grh-lean/tree/%(commit)s/grh-compact}{\color{lnk}grh-lean}, a
Lean~4 proof of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet
L-functions. The proof is Levent Alp\"oge's, with Claude
(\href{https://alpo.ge/remark.pdf}{\color{lnk}remark.pdf}); grh-lean is a shorter rewriting of his
Lean proof, made at Anthropic with Claude, which follows its method and proves many steps by other
arguments. It is built on
\href{https://github.com/leanprover-community/mathlib4/tree/%(mathlib)s}{\color{lnk}Mathlib} and uses
only Lean's axioms \texttt{propext}, \texttt{Classical.choice} and \texttt{Quot.sound}. grh-lean
comes in two editions; this book reads the compact one (\texttt{grh-compact}, about 76,000 lines of
Lean).

\section*{How the book was made}

The book contains every declaration of the project that the five theorems of
\texttt{src/Main.lean} depend on, and no others: %(total)s declarations in %(files)s files of Lean,
the background results that Mathlib lacks (\texttt{src/Lib}) and the steps of the argument
(\texttt{src/New}). It was made in four steps, all of them by programs:
\begin{enumerate}[nosep]
\item The declarations were exported from Lean to Dedukti, a logical framework, with their
  dependencies, the comments of their source, and the names that their proofs use.
\item They were put in an order where nothing is used before it is stated: each file after the files
  it imports, and in each file the order of its source.
\item Each statement was read in English by
  \href{https://github.com/GrammaticalFramework/informath}{\color{lnk}Informath}, which translates
  Dedukti to natural language with grammars written in GF (Grammatical Framework). The words for the
  notions of Mathlib come from the symbol tables of
  \href{https://github.com/aarneranta/mathlib-informath}{\color{lnk}mathlib-informath}, and those
  of the project from a table of this book: hand-written entries for its main notions, and the Lean
  names of the others, shown as operators.
\item The readings were typeset, as web pages and as this book.
\end{enumerate}
Nothing in the statements is written by hand. A reading says what the Lean statement says, in words
where the tables have words for its notions and in formulas otherwise; it can be long, and some
notions are shown by their Lean names. Where Informath has no reading, Lean's own statement is shown.

\section*{How to read it}

The summary that follows gives the main theorem in its five forms and the main steps of the proof, as
\texttt{src/New/Main.lean} describes them, each with a link to its place in the book. The book itself
has one chapter for each folder of the source (a folder comes back, ``continued'', where the order
requires it), and one section for each file, numbered as in the web version of the book. Each
declaration is shown with
\begin{itemize}
\item its statement, as Informath reads it;
\item the comment that the source gives it, if any, in a grey frame;
\item for a theorem, its proof in one line: the declarations of the project that the proof names,
  each linked to its statement in the book, and the theorems of Mathlib that it names. Only what the
  source of the proof names is cited, not what Lean's tactics find on their own; a proof that names
  nothing is done by the tactics alone;
\item its file and identifier in grh-lean, linked to the line of the source.
\end{itemize}
As in grh-lean's guide, $P$ is a parameter set and $D$ an admissible system for $P$ throughout, and the
parts of $D$ and $P$ are written without them: $x$, $m$, $a$ for D.x, D.m, D.a, $d$ for P.d.

The proofs are not read: the book says what each proof relies on, not how. To check that the theorems
hold, one checks the Lean proof itself; the book is a way to read what is proved, and from what.
'''


def breakable(t):
    """A reading whose formulas may break after commas and before
    parentheses: the long formulas would run into the margin otherwise."""
    def math(m):
        s = m.group(0)
        s = re.sub(r',\s', r',\\allowbreak ', s)
        s = re.sub(r'(?<=[A-Za-z}])\s*\(', r'\\allowbreak(', s)
        return s
    return re.sub(r'\$[^$]+\$', math, t)


def saturate(t, arity):
    """A reading whose macros all have their arguments: Informath may apply a
    macro to fewer arguments than its table entry has (a function left
    unapplied, thetaShift(a, b) as a function of two more), which MathJax
    lets pass but LaTeX does not. The missing arguments are shown as dots."""
    out, i = [], 0
    for m in re.finditer(r'\\([A-Za-z]+)(?![A-Za-z])', t):
        if m.start() < i:
            continue                 # inside the arguments of a macro already done
        k = arity.get(m.group(1), 0)
        if not k:
            continue
        n, j, args = 0, m.end(), []
        while n < k:
            while j < len(t) and t[j] == ' ':
                j += 1
            if j >= len(t) or t[j] != '{':
                break
            depth, a = 0, j
            while j < len(t):
                depth += {'{': 1, '}': -1}.get(t[j], 0)
                j += 1
                if depth == 0:
                    break
            args.append('{' + saturate(t[a + 1:j - 1], arity) + '}')
            n += 1
        out.append(t[i:m.end()] + ' ' + ''.join(args) + '{\\cdot}' * (k - n))
        i = j
    return ''.join(out) + t[i:]


def main():
    deps = {d['name']: d for d in json.load(open(os.path.join(WORK, 'deps.json')))}
    order = json.load(open(os.path.join(WORK, 'order.json')))
    index = json.load(open(os.path.join(WORK, 'index.json')))
    readings = {d['lean']: d for d in index['declarations']}
    mloc = json.load(open(os.path.join(WORK, 'mathlib-locations.json')))
    where = {x: o['module'] for o in order for x in o['decls']}
    shown = lambda x: deps[x]['kind'] not in mh.SKIP and deps[x]['line']
    # the numbers of the declarations, as on the web pages: file.declaration
    number = {}
    for mi, o in enumerate(order, 1):
        num = 0
        for x in o['decls']:
            if shown(x):
                num += 1
                number[x] = '%d.%d' % (mi, num)

    body, used = [], set()
    arity = {k: int(v[1]) for k, v in index.get('macros', {}).items() if isinstance(v, list)}

    def reading(x, d):
        rd = (readings.get(x) or {}).get('readings', {})
        if rd.get('Eng'):
            used.update(re.findall(r'\\([A-Za-z]+)', rd['Eng']))
            # d' ^ {e}: LaTeX's prime takes a superscript after it only without the space
            t = re.sub(r"'\s+\^", "'^", rd['Eng'])
            t = END.sub(lambda m: '\\X' + m.group(1), t)    # as in define: \endPreserving is \XendPreserving
            # the text between the formulas may have Lean names (a proof read with its statement)
            t = re.sub(r'(\$[^$]*\$)|_', lambda m: m.group(1) or '\\_', t)
            return breakable(saturate(t, arity)), True
        if x not in readings:
            return '\\lean{%s}' % esc(mh.source_head(d)), True
        st = (readings.get(x) or {}).get('statement') or ''
        return '{\\small\\itshape Not read; the Lean statement:} \\lean{%s}' % esc(st), False

    def claim(name, title):
        d = deps[name]
        t, _ = reading(name, d)
        return ('\\begin{claim}\\textbf{%s.} %s\\par\\smallskip{\\footnotesize\\hyperlink{%s}{\\color{lnk}%s %s}'
                ' in the book, \\texttt{src/%s.lean: %s}}\\end{claim}'
                % (esc(title), t, target(name), mh.KINDS.get(d['kind'], 'Definition'), number.get(name, ''),
                   esc(d['module'].replace('.', '/')), esc(name)))

    summary = ['\\chapter*{Summary}\\addcontentsline{toc}{chapter}{Summary}\\markboth{Summary}{Summary}',
               '\\section*{The main theorem}']
    summary += [claim(n, t) for n, t in mh.MAIN]
    summary.append('\\section*{The main steps}The spine of the proof, as \\texttt{src/New/Main.lean} describes it, '
                   'from the admissible data to GRH.')
    summary += [claim(n, t) for n, t in mh.STEPS if n in deps]

    folder, seen, total, unread = None, set(), 0, 0
    for mi, o in enumerate(order, 1):
        mod = o['module']
        path = mod.replace('.', '/')
        if o['folder'] != folder:
            folder = o['folder']
            title = mh.FOLDERS.get(folder, folder) + (' (continued)' if folder in seen else '')
            seen.add(folder)
            body.append('\\chapter{%s}' % esc(title))
        body.append('\\section*{%d.\\enspace\\texttt{%s}}\\addcontentsline{toc}{section}{%d.\\enspace\\texttt{%s}}'
                    % (mi, esc(mod), mi, esc(mod)))
        body.append('{\\footnotesize\\href{%s}{\\color{lnk}\\texttt{src/%s.lean}}}\\par'
                    % (url(mh.GRH_URL.replace('#L%d', '') % path), esc(path)))
        s = mh.module_summary(mod)
        if s:
            body.append('\\begin{srccomment}%s\\end{srccomment}' % esc(s))
        for x in o['decls']:
            if not shown(x):
                continue
            d = deps[x]
            mh.named(d)    # loads the source of the module
            total += 1
            inst = x not in readings
            kind = 'Instance' if inst else mh.KINDS.get(d['kind'], 'Definition')
            body.append('\\decl{%s %s}{src/%s.lean: %s}{%s}{%s}'
                        % (kind, number[x], esc(path), esc(x), target(x), url(mh.GRH_URL % (path, d['line'] or 1))))
            t, ok = reading(x, d)
            unread += not ok
            body.append(t)
            if d.get('doc', '').strip():
                body.append('\\begin{srccomment}%s\\end{srccomment}' % esc(d['doc'].strip()))
            if d['kind'] == 'theorem' and not inst:
                uses, mathlib = mh.named(d)
                cites = ['\\lcite{%s}{%s}' % (target(u), esc(u)) for u in uses
                         if u in deps and u in where and shown(u)]
                ml = []
                for u in mathlib:
                    if u.startswith(('Mathlib.', 'Lean.', 'Std.', 'Batteries.Tactic')):
                        continue
                    loc = mloc.get(u)
                    ml.append('\\xcite{%s}{%s}' % (url(mh.MATHLIB_URL % (loc[0].replace('.', '/'), loc[1] or 1)), esc(u))
                              if loc else '\\texttt{%s}' % esc(u))
                parts = []
                if cites:
                    parts.append(', '.join(cites))
                if ml:
                    parts.append('Mathlib: ' + ', '.join(ml))
                body.append('\\par{\\small\\raggedright\\textit{Proof.} %s.\\hfill$\\square$\\par}'
                            % ('By ' + '; '.join(parts) if parts else 'By Lean\'s tactics, without named lemmas'))
    title = ('\\begin{titlepage}\\centering\\vspace*{5cm}{\\Huge The Generalized Riemann Hypothesis}\\par'
             '\\vspace{1.5em}{\\Large grh-lean (compact edition), read by Informath}\\par\\vspace{3em}'
             '{\\large %d declarations in %d files}\\par\\vfill'
             '{\\small Made with Informath and mathlib-informath, \\today}\\end{titlepage}' % (total, len(order)))
    intro = INTRO % {'commit': mh.GRH_COMMIT, 'mathlib': mh.MATHLIB_COMMIT,
                     'total': '{:,}'.format(total), 'files': len(order)}
    out = [PREAMBLE, macros(index, used), '\\begin{document}', '\\RaggedRight', '\\frontmatter', title, '\\tableofcontents',
           intro] + summary + ['\\mainmatter'] + body + ['\\end{document}']
    open(OUT, 'w').write('\n'.join(out) + '\n')
    print('%d files, %d declarations (%d not read) -> %s' % (len(order), total, unread, OUT))


if __name__ == '__main__':
    main()
