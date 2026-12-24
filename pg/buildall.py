# -*- coding: utf-8 -*-
"""يبني كل صفحات الموقع بترتيب ثابت. شغّله من /workspace/naqaa-site."""
import sys, os, importlib
sys.path.insert(0, '/workspace/naqaa-site/pg')

ORDER = [
    ('s_services', 'build_index'),
    ('s_services_a', 'build_sofa'),
    ('s_services_a', 'build_tanks'),
    ('s_services_c', 'build_office'),
    ('s_services_b', 'build_marble'),
]
DIST_MODULES = ['d_north1', 'd_north2', 'd_north3', 'd_east1', 'd_east2', 'd_west1', 'd_west2', 'd_south1', 'd_center1']

for mod, fn in ORDER:
    try:
        m = importlib.import_module(mod)
        getattr(m, fn)()
        print('built', mod, fn)
    except ModuleNotFoundError:
        print('skip missing', mod)

import distlib
for name in DIST_MODULES:
    try:
        m = importlib.import_module(name)
    except ModuleNotFoundError:
        continue
    for D in getattr(m, 'ALL', []):
        distlib.render(D)
        print('district', D['slug'])

import faqfix
faqfix.main()

import linkarticles
print('articles linked')

import hub
hub.build_hub()
print('hub built')

BLOG_MODULES = ['b_home', 'b_home2', 'b_home3', 'b_sofa', 'b_sofa2', 'b_sofa3', 'b_tanks', 'b_tanks2', 'b_marble', 'b_marble2', 'b_office', 'b_office2', 'b_mix']
try:
    import bloglib
    arts = []
    for name in BLOG_MODULES:
        try:
            m = importlib.import_module(name)
        except ModuleNotFoundError:
            continue
        for A in getattr(m, 'ALL', []):
            bloglib.render(A)
            arts.append(A)
    if arts:
        bloglib.build_index(arts)
        print('blog articles', len(arts))
except ModuleNotFoundError:
    pass

for extra in ('staticbuild',):
    try:
        m = importlib.import_module(extra)
        m.main()
        print('built', extra)
    except ModuleNotFoundError:
        pass
