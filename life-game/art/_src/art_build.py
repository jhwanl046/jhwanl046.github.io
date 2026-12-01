#!/usr/bin/env python3
"""일러스트를 그려 내는 스크립트들(art_s1~3.py)을 돌려서 한 칸 위 폴더(life-game/art/)에 SVG 파일로 써요.
   사용:  python3 art_build.py            (전부 다시 만들기)
          python3 art_build.py art_s2     (한 묶음만)"""
import sys, importlib, os
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.abspath(os.path.join(here, '..'))
sys.path.insert(0, here)
for m in (sys.argv[1:] or ['art_s1', 'art_s2', 'art_s3']):
    M = importlib.import_module(m)
    for k, f in M.SCENES.items():
        open(os.path.join(out, k + '.svg'), 'w', encoding='utf8').write(f())
        print('wrote', k + '.svg')
