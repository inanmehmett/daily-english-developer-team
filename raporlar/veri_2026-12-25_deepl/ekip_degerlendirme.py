import csv,collections
R='/home/claude/daily-english-developer-team/raporlar/2026-12-25_deepl_deneyi_'
P={int(a.split(':')[0]):a.split(':')[1] for a in open('puan.txt').read().split()}
K={int(list(x.values())[0]):x for x in csv.DictReader(open(R+'anahtar.csv',encoding='utf-8-sig'))}
O={int(x['no']):x for x in csv.DictReader(open(R+'ornek.csv',encoding='utf-8-sig'))}
V={int(list(x.values())[0]):list(x.values()) for x in csv.DictReader(open(R+'kor.csv',encoding='utf-8-sig'))}
c=collections.Counter();det=collections.defaultdict(list)
for n in range(1,208):
    s=P.get(n,'00'); k=list(K[n].values()); a_first=k[2].strip().upper().startswith('A')
    if V[n][3]==V[n][4]: assert s[0]==s[1],n
    A,B=(s[0],s[1]) if a_first else (s[1],s[0]); g=O[n]['grup']
    c[g,'A',A]+=1;c[g,'B',B]+=1
    if A!=B: c[g,'B iyi' if B=='0' else 'B kötü']+=1; det[g,'B iyi' if B=='0' else 'B kötü'].append(n)
for k in sorted(c): print(k,c[k])
for k in det: print(k,det[k])
