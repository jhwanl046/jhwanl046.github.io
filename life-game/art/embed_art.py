#!/usr/bin/env python3
"""art/*.svg 를 게임 HTML 안의 ART 상수로 넣어요.  사용: python3 embed_art.py <게임.html> <art 폴더>
   게임 HTML 안의 /* ART:BEGIN */ … /* ART:END */ 사이를 통째로 바꾸고, 표시가 없으면 마지막 boot(); 앞에 새로 넣어요. """
import sys, os, json, re
html_path, art_dir = sys.argv[1], sys.argv[2]
KEYS = {   # 파일 이름 → 게임에서 쓰는 키 (세계 사건은 WORLD의 n, 전쟁은 'war', 일반 사건 카드는 'c:' + 카드 제목)
    'card-dol': 'c:돌잔치', 'card-crash': 'c:접촉 사고',
}
art = {}
for f in sorted(os.listdir(art_dir)):
    if f.endswith('.svg'):
        k = f[:-4]
        art[KEYS.get(k, k)] = open(os.path.join(art_dir, f), encoding='utf8').read().strip()
block = '/* ART:BEGIN 일러스트 (life-game/art/*.svg 를 embed_art.py 로 넣은 것이라 직접 고치지 마세요) */\nconst ART = ' + json.dumps(art, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n/* ART:END */\n'
s = open(html_path, encoding='utf8').read()
if '/* ART:BEGIN' in s:
    s = re.sub(r'/\* ART:BEGIN.*?/\* ART:END \*/\n', lambda m: block, s, flags=re.S)
else:
    i = s.rindex('\nboot();')
    s = s[:i + 1] + block + s[i + 1:]
open(html_path, 'w', encoding='utf8').write(s)
print('embedded', len(art), 'illustrations,', len(block), 'bytes')
