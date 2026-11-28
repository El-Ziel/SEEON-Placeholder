#!/usr/bin/env python3
"""Regenerates sitemap.xml with lastmod from git (today for files changed in the working tree)."""
import subprocess, datetime, os
SITE='/home/claude/seeon-placeholder'
LANGS=['','de/','fr/','es/','pt/','it/']
PAGES=['','tradefairs/','businesstravel/','traveljourney/']
URLS=[l+p for l in LANGS for p in PAGES]+['experience/','de/experience/','faq/','de/faq/','privacy/']
today=datetime.date.today().isoformat()
dirty=set(subprocess.run(['git','-C',SITE,'status','--porcelain'],capture_output=True,text=True).stdout.split())
out=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in URLS:
    f=u+'index.html'
    assert os.path.exists(os.path.join(SITE,f)),f
    d=today if f in dirty else subprocess.run(['git','-C',SITE,'log','-1','--format=%cs','--',f],capture_output=True,text=True).stdout.strip() or today
    out.append(f'  <url><loc>https://seeon.io/{u}</loc><lastmod>{d}</lastmod></url>')
out.append('</urlset>')
open(os.path.join(SITE,'sitemap.xml'),'w').write('\n'.join(out)+'\n'); print(len(URLS),'urls')
