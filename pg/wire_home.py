# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, '/workspace/naqaa-site/pg')
import registry as R

P = '/workspace/naqaa-site/parts/40-social.html'

def main():
    s = open(P, encoding='utf-8').read()
    i = s.index('id="districts"')
    j = s.index('</section>', i)
    block = s[i:j]
    n = 0
    for slug, name, reg in R.DISTRICTS:
        if not os.path.exists('/workspace/naqaa-site/districts/%s/index.html' % slug):
            continue
        if ('>%s</a>' % name) in block:
            continue
        # أول ظهور للاسم ككلمة مستقلة داخل المخطط
        for pat in (' · ' + name + ' ·', ' · ' + name + '<', '>' + name + ' ·'):
            if pat in block:
                rep = pat.replace(name, '<a href="/districts/%s/" class="font-700 text-brand underline decoration-amber/60 underline-offset-2">%s</a>' % (slug, name), 1)
                block = block.replace(pat, rep, 1); n += 1; break
    s = s[:i] + block + s[j:]
    open(P, 'w', encoding='utf-8').write(s)
    print('wired', n)

main()
