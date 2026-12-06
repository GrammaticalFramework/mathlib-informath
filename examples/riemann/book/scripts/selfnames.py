"""The variable self of Lean's structure fields in the exported Dedukti, renamed
(read-modules.py, read-claims.py)."""
import re

# the variable self of Lean's structure fields and projections ("Let self be
# a parameter set") by the letter of its structure: P and D as in the
# project's guide ("Throughout, P : Parameters and D : Data P"), otherwise the
# initial of the structure's name (S for a shape), h for a proof; primed if
# the declaration has a variable of that name already
LETTERS = {'Parameters': 'P', 'Data': 'D'}
SELF = re.compile(r"(?<![\w'])self(?![\w'])")


def rename_self(block):
    m = re.search(r"\(self : (Elem|Proof)\s*\(?\s*([A-Za-z_][\w']*)", block)
    if not m:
        return block
    head = m.group(2).split('__')[-1]
    name = 'h' if m.group(1) == 'Proof' else LETTERS.get(head) or (head[0].upper() if head[0].isalpha() else 'x')
    used = set(re.findall(r"[A-Za-z_][\w']*", block))
    while name in used:
        name += "'"
    return SELF.sub(name, block)


