#!/usr/bin/env python3
"""MP3 に埋め込まれた歌詞（USLT）から、サイトに載せる歌詞の原稿を作る。

    python3 -I _src/lyrics_from_mp3.py music/xxx.mp3 > _src/content/music/xxx.txt

- MP3 そのものは読むだけで、一切書き換えない（来歴署名 C2PA が無効になるため）。
- [Intro - ...] のような演奏指示の行だけを除き、指示があった位置を空行（連の区切り）にする。
- 歌詞の文字は一字も変えない。
要 mutagen（pip install mutagen）。
"""
import sys, re
from mutagen.id3 import ID3

tags = ID3(sys.argv[1])
uslt = [v for k, v in tags.items() if k.startswith('USLT')]
if not uslt:
    sys.exit('歌詞（USLT）が埋め込まれていません')
stanzas, cur = [], []
for line in str(uslt[0]).split('\n'):
    if re.match(r'^\[.*\]\s*$', line):
        if cur:
            stanzas.append(cur)
            cur = []
    else:
        cur.append(line)
if cur:
    stanzas.append(cur)
print('\n\n'.join('\n'.join(s) for s in stanzas))
