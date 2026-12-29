#!/usr/bin/env python3
"""How many occurrences of Lean constants have a symbol table entry, in the
Lean code that mathlib-informath.html gives access to: the definitions of all
of Mathlib, and the statements and proofs of the modules of index.json.

    python3 scripts/occurrences.py

Counted in the exported Dedukti (out/, made by build-definitions.py and
build-index.py). Left out: variables, arguments hidden by #HIDE and
#COERCION, instances (not exported), names of lemmas and rules, the constant
being defined, and Dedukti's own Set, Elem, Prop, Proof, forall, if. Of a
tactic proof, the formulas of its steps are counted, not the tactics.
"once/decl" counts a constant once for each declaration.
Then the constants that the English texts show as raw names: some have an
entry, which does not fit the use. The definitions of the modules are also
among all definitions, so the totals count them twice (about 1%).
"""
import json,re,sys,glob,os,collections,importlib.util
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(H); os.environ['INFORMATH_ROOT']=os.path.join(H,'..','informath')
def load(n,f):
    sp=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
sys.path.insert(0,H)
bd=load('bd','build-definitions.py'); dt=load('dt','definition-table.py')
ENTRY=set()
def rd(f,s):
    for l in open(f):
        m=re.match(r'^([^#\s]\S*) : ',l)
        if m: s.add(m.group(1))
for f in ['definitions.dkgf','mathlib.dkgf','structures.dkgf','../informath/share/baseconstants.dkgf']: rd(f,ENTRY)
defs=[json.loads(l) for l in open('out/definitions.jsonl')]
dt.STRUCTURES.update(d['lean'] for d in defs if d['structure'])
tables={}
for t in ['definitions.dkgf','mathlib.dkgf','structures.dkgf']: tables.update(bd.wordings(t))
cn=bd.class_nouns(defs,tables); tables.update(cn); ENTRY|=set(cn)
HIDE=collections.defaultdict(set)
for f in glob.glob('out/*-hide.dkgf')+['mathlib.dkgf','structures.dkgf']:
    for l in open(f):
        w=l.split()
        if w[:1]==['#HIDE']: HIDE[w[1]]|={int(x) for x in w[2:] if x.isdigit()}
        elif w[:1]==['#COERCION']: HIDE[w[1]].add(0)     # the coercion itself is not shown
FRAME={'Set','Type','Prop','Elem','Proof','forall','if','def','thm','inj'}
THM=set()
for l in open('out/counts.tsv'):
    c=l.rstrip('\n').split('\t')
    if c[3]=='theorem': THM.add(c[0].replace('.','__'))
for l in open('nd.dk'):
    m=re.match(r'\s*(?:def )?(\w+) :',l)
    if m: THM.add(m.group(1))
TOK=re.compile(r'"(?:[^"\\]|\\.)*"|:=|-->|->|=>|[(){}:.,\[\]]|[^\s(){}:,\[\]."]+')
STOP={')','->','=>',':',':=',',','.',']','-->'}
def toks(t): return TOK.findall(re.sub(r'\(;.*?;\)',' ',t,flags=re.S))
def binders(t):
    T=toks(t.replace('{','(').replace('}',')'))
    return {x for i,x in enumerate(T[:-1]) if T[i+1]=='=>' or (T[i+1]==':' and i and T[i-1]=='(')}
KN=set()
UNK=collections.Counter()
def isconst(x):
    if x in KN: return True
    y=re.sub(r'__(part\d+|app\d*|in|structure)$','',x)
    if y in KN: return True
    UNK[x]+=1; return False
def cons(t,ctx=()):
    """visible occurrences of identifiers, bound ones and hidden arguments removed"""
    t=t.replace('{','(').replace('}',')'); T=toks(t); bound=set(ctx); out=[]
    for i,x in enumerate(T[:-1]):
        if T[i+1]=='=>' or (T[i+1]==':' and i and T[i-1]=='('): bound.add(x)
    pos=0
    def seq(end,emit):
        nonlocal pos
        head=None; n=0; hid=set(); vis=emit
        while pos<len(T):
            x=T[pos]
            if x==')' : 
                return
            if x in STOP or x=='[':
                pos+=1; head=None; n=0; hid=set(); continue
            show=emit
            if head is not None:
                n+=1
                if n in hid: show=False
            if x=='(':
                pos+=1; seq(True,show)
                if pos<len(T): pos+=1
                if head is None: head='('
            else:
                pos+=1
                if head is None:
                    head=x; hid=HIDE.get(x,set())
                    if 0 in hid: show=False
                if show and x not in bound and x[0]!='"' and not x[0].isdigit(): out.append(x)
    while pos<len(T):
        seq(False,True); pos+=1
    return out
KN|=ENTRY|THM|{d['dk'] for d in defs}
for l in open('out/counts.tsv'): KN.add(l.split('\t')[0].replace('.','__'))
KN-={'_'}
class C:
    def __init__(s): s.n=s.e=s.dn=s.de=0; s.miss=collections.Counter(); s.lem=0; s.decl=0
    def add(s,t,own=None,ctx=()):
        s.decl+=1
        L=[]
        for x in cons(t,ctx):
            if x in FRAME or x==own or x=='_' or not isconst(x): continue
            if x in THM and x not in ENTRY: s.lem+=1; continue
            L.append(x)
        for x in L:
            s.n+=1
            if x in ENTRY: s.e+=1
            else: s.miss[x]+=1
        for x in set(L): s.dn+=1; s.de+=x in ENTRY
    def show(s,name):
        print('%-34s decl %6d  occ %8d entry %8d %.1f%% | once/decl %8d %.1f%% | lemma names %7d'%(name,s.decl,s.n,s.e,100*s.e/max(1,s.n),s.dn,100*s.de/max(1,s.dn),s.lem))
def plus(*cs):
    r=C()
    for c in cs:
        for a in 'n e dn de lem decl'.split(): setattr(r,a,getattr(r,a)+getattr(c,a))
        r.miss.update(c.miss)
    return r
DT,DV,ST,DM,PT,PC=C(),C(),C(),C(),C(),C()
rd_=json.load(open('out/definition-readings.json'))
rows=0; heads=0; hw=0
for d in defs:
    if not dt.wanted(d) or dt.suggest.signature(d['type'])[2]=='Proof': continue
    rows+=1; hw+= d['dk'] in ENTRY
    for c in bd.class_decls(d,tables):
        own=d['dk']
        if c.get('block'): DV.add(re.sub(re.escape(own)+r'__structure\b',own,c['block']),own); 
        else:
            DT.add(c['type'],own)
            if c.get('definiens'): DV.add(c['definiens'],own,binders(c['type']))
print('definition rows',rows,'worded heads',hw)
ix=json.load(open('index.json'))['declarations']
units={}
for f in glob.glob('out/*-tactic-units.json'):
    m=os.path.basename(f)[:-len('-tactic-units.json')]
    for u in json.load(open(f)): units[m,u['lean']]=u
nou=0; allc=set()
for d in ix:
    t=re.sub(r'\(;.*?;\)','',d['dedukti'],flags=re.S)
    if d['kind']!='theorem': DM.add(t,d['dk']); continue
    head,_,body=t.partition(':=')
    head=head.split(':',1)[1]
    ST.add(head,d['dk'])
    if not d['proof']: continue
    if d['tactics']:
        u=units.get((d['module'],d['lean']))
        if not u: nou+=1; continue
        parts=[]
        for s in u['steps']:
            for k,v in s.items():
                if k in ('unit','by','depth','name','names','rule','lemmas','cite','line','method'): continue
                def walk(v):
                    if isinstance(v,str): parts.append(v)
                    elif isinstance(v,(list,tuple)): [walk(x) for x in v]
                    elif isinstance(v,dict): [walk(x) for x in v.values()]
                walk(v)
        PC.add(' . '.join(parts),d['dk'],binders(t)|{h[0] for s in u['steps'] for h in s.get('hypos',[])})
    else: PT.add(body,d['dk'],binders(head))
print('index',len(ix),'tactic proofs without units',nou)
for n,c in [('definitions, types',DT),('definitions, definientia',DV),('82: definitions etc.',DM),('82: statements',ST),('82: term proofs',PT),('82: tactic proofs',PC)]:
    c.show(n); print('     missing:',c.miss.most_common(14))
plus(DT,DV).show('ALL DEFINITIONS'); plus(PT,PC).show('ALL PROOFS'); 
plus(DT,DV,ST,DM).show('NO PROOFS'); plus(DT,DV,ST,DM,PT,PC).show('EVERYTHING')

print('excluded, unknown:',sum(UNK.values()),UNK.most_common(70))
print('ALL missing',plus(DT,DV,ST,DM,PT,PC).miss.most_common(40))
print()
long={k:v for k,v in UNK.items() if '__' in k or len(k)>5}
print('excluded long names:',sum(long.values()),sorted(long.items(),key=lambda z:-z[1])[:40])
UP=re.compile(r'\\mathrm\{([^{}]*)\}')
def rawc(txt,ctx,own):
    o=[]
    for m in UP.findall(txt or ''):
        x=m.replace('\\_','_').replace("\\'","'")
        if x!=own and x not in FRAME and x not in ctx and x not in THM and isconst(x): o.append(x)
    return o
R=collections.defaultdict(collections.Counter)
for d in defs:
    if not dt.wanted(d) or dt.suggest.signature(d['type'])[2]=='Proof': continue
    for c in bd.class_decls(d,tables):
        r=(rd_.get(c['lean']) or {}).get('Eng')
        R['definitions'].update(rawc(r,binders(bd.declaration(c)),d['dk']))
for d in ix:
    ctx=binders(re.sub(r'\(;.*?;\)','',d['dedukti'],flags=re.S)); 
    R['82 statements' if d['kind']=='theorem' else '82 defs'].update(rawc(d['readings'].get('Eng'),ctx,d['dk']))
    if d['proof']:
        for l in d['proof'].get('Eng',[]): R['82 proofs '+('tactic' if d['tactics'] else 'term')].update(rawc(l[1],ctx,d['dk']))
for k,c in R.items(): print(k,'raw',sum(c.values()),'of which with an entry',sum(v for x,v in c.items() if x in ENTRY),c.most_common(6))
