"""The authors and the links of https://leanprover-community.github.io/100.html.

    python3 scripts/leanprover.py 100.html    # a copy of the page -> leanprover.json

theorem number -> title, author (as the page has it), and its links in their
order: [text, url, the declaration that a 'docs' or 'source' link is for].
"""
import html, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://leanprover-community.github.io/'
text = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def absolute(u):
    return u if re.match(r'https?:', u) else SITE + u.replace('/./', '/').lstrip('./')


page = open(sys.argv[1]).read()
parts = re.split(r'<h5 [^>]*id="(\d+)">', page)
out = {}
for n, p in zip(parts[1::2], parts[2::2]):
    title = text(re.sub(r'<a class="hover-link".*?</a>', '', p.split('</h5>')[0])).split('. ', 1)[1]
    author = re.search(r'<p>(Authors?: .*?)</p>', p, re.S)
    links, decl = [], None
    # outside the statement: the names in it are links to the documentation
    for m in re.finditer(r'<span class="decl_name">(.*?)</a>|<p>(.*?)</p>|<li>(.*?)</li>', p, re.S):
        if m.group(1):
            decl = text(m.group(1))
            continue
        for u, t in re.findall(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', m.group(2) or m.group(3) or '', re.S):
            t = text(t)
            links.append([t, absolute(html.unescape(u)), decl if t in ('docs', 'source') else None])
    out[n] = {'title': title, 'author': text(author.group(1)) if author else None, 'links': links}
json.dump(out, open(os.path.join(ROOT, 'leanprover.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'theorems,', sum(len(e['links']) for e in out.values()), 'links')
