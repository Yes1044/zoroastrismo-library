import re, json
S=open('/home/claude/t1/zoroastrismo-library-master/sources/SBE_Avesta_Darmesteter_Mills_completo.txt',encoding='utf-8',errors='replace').read()
a=S.find('YASNA I. \nTHE SACRIFICE COMMENCES'); b=S.find('YASNA IX.  THE HOM YAST')
T=S[a:b]
heads=[('1','YASNA I. \n'),('2','YASNA II. \n'),('3','YASNA III. \n'),('4','YASNA IV. \n'),('5','YASNA V. \n'),('6','YASNA VI.'),('7','YASNA VII. \n'),('8','YASNA VIII.')]
pos=[(n,T.find(h)) for n,h in heads]
print(pos)
EXP={'1':23,'2':18,'3':24,'4':26,'6':21,'7':27,'8':9}
def clean(s):
    s=re.sub(r'\n\s*p\.? ?\d+[^\n]*\n','\n',s)
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r' [;:«»|]+(?=[\s,.)\]!?]|$)','',s)
    s=re.sub(r'(?<=[A-Za-z\)\]\'’]) [0-9](?=[\s,.;:)\]!?]|$)','',s)
    s=re.sub(r'\s+([,.;:!?])',r'\1',s)
    return re.sub(r'\s{2,}',' ',s)
def pat(n):
    alts={1:r'(?:1|11|l|I)',11:r'(?:11|II|ll|I1|1I)'}.get(n,str(n))
    return re.compile(r'(?:(?:(?<=\s)|^)'+alts+r'(?: ?[0-9])?(?: ?\.{1,2}|,) ?(?=\S)|\('+str(n)+r'\) ?)')
OUT={}
for i,(n,p) in enumerate(pos):
    if n=='5': continue
    e=pos[i+1][1] if i+1<len(pos) else len(T)
    seg=T[p:e]
    fn=seg.find('\nFootnotes'); 
    if fn>0: seg=seg[:fn]
    # drop title lines
    seg=seg[seg.find('\n1')+0:] if False else seg
    m=re.search(r'\n\s*1\.\s*|\n\s*1\.[A-Za-z]',seg)
    # start at first stanza marker "1."
    m=re.search(r'(?m)^\s*1\s?\.\s*',seg)
    seg=seg[m.start():]
    # split with sequential pattern
    cur=0;poss=[]
    for k in range(1,EXP[n]+1):
        mm=pat(k).search(seg,cur)
        if not mm: print('MISSING',n,k);break
        poss.append((k,mm.start(),mm.end()));cur=mm.end()
    vs=[]
    for j,(k,s0,s1) in enumerate(poss):
        e0=poss[j+1][1] if j+1<len(poss) else len(seg)
        vs.append(clean(seg[s1:e0]))
    OUT[n]=vs
    print(n,len(vs),EXP[n])
json.dump(OUT,open('en_raw.json','w'),ensure_ascii=False,indent=1)
