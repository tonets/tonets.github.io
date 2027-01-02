#!/usr/bin/env python3
"""Check generated pages, local links, images, fragments, and leaked Wiki URLs."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
import sys

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links, self.images, self.duplicates = path, set(), [], [], []
        self.in_article = False
        self.article_links = []
        html = path.read_text(encoding='utf-8')
        self.bad_encoding = '\ufffd' in html
        self.feed(html)
        self.close()
    def handle_endtag(self, tag):
        if tag == 'article':
            self.in_article = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'article':
            self.in_article = True
        if self.in_article and tag == 'a' and 'href' in a:
            self.article_links.append(a['href'] or '')
        if 'id' in a:
            if a['id'] in self.ids: self.duplicates.append(a['id'])
            self.ids.add(a['id'])
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
        if tag in ('img', 'script') and a.get('src'): self.images.append(a['src'])
        if tag == 'link' and a.get('rel') in ('stylesheet', 'icon', 'apple-touch-icon'):
            self.images.append(a['href'])

root = Path(sys.argv[1] if len(sys.argv)>1 else 'public').resolve()
pages = {p.resolve(): Page(p) for p in root.rglob('*.html')}
home = pages[root/'index.html']
style = next(x for x in home.images if urlsplit(x).path.endswith('/assets/site.css'))
prefix = urlsplit(style).path.removesuffix('/assets/site.css')
errors=[]; checked=0
for path, page in pages.items():
    if page.bad_encoding:
        errors.append(f'{path.relative_to(root)}: Unicode replacement character')
    # Navigation and the all-pages index link home intentionally. Citations should not.
    for link in page.article_links:
        if not link or link == '#' or (link == prefix+'/' and path != root/'archive/index.html'):
            errors.append(f'{path.relative_to(root)}: empty or placeholder article link {link!r}')
    for duplicate in page.duplicates: errors.append(f'{path.relative_to(root)}: duplicate ID {duplicate}')
    for link in page.links + page.images:
        u=urlsplit(link)
        if u.scheme or u.netloc: continue
        dest=unquote(u.path)
        if dest.startswith('/'):
            if prefix and not dest.startswith(prefix+'/'): errors.append(f'{path}: wrong base path {link}');continue
            dest=dest[len(prefix):].lstrip('/')
            target=root/dest
        else: target=path.parent/dest if dest else path
        if target.is_dir():target=target/'index.html'
        target=target.resolve();checked+=1
        if not target.exists():errors.append(f'{path.relative_to(root)}: missing {link}');continue
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(f'{path.relative_to(root)}: missing fragment {link}')
    for link in page.links + page.images:
        u=urlsplit(link)
        if u.hostname=='www.bi.cs.titech.ac.jp' and unquote(u.path).startswith('/~ohue/'):
            # Original static PDFs are independent of PukiWiki. Keep rejecting Wiki pages and assets.
            pdf = re.fullmatch(r'/~ohue/(paper|slide)/[A-Za-z0-9_-]+\.pdf', u.path)
            if not (pdf and u.scheme == 'https' and not u.query and link in page.article_links and link not in page.images):
                errors.append(f'{path.relative_to(root)}: legacy dependency {link}')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} HTML pages; {checked} local links, assets and fragments; base path {prefix or "/"}')
