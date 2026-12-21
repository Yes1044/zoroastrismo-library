import re,json,difflib,sys
d=json.load(open('en_raw.json'))
mine=[(n,i,v) for n in ['1','2','3','4','6','7','8'] for i,v in enumerate(d[n],1)]
def norm(w): return re.sub(r'[^a-zA-Z]','',w).lower()
for path in sys.argv[1:]:
    t=open(path,encoding='utf-8',errors='replace').read()
    t=re.sub(r'\n\s*p\.? ?\d+[^\n]*\n','\n',t)
    # start at first "THE SACRIFICE COMMENCES" or first Yasna I stanza
    m=re.search(r'(?i)Ahura\s+Mazda,\s+the\s+Creator,\s+the\s+radiant',t)
    t=t[m.start()-60:]
    W=t.split(); WN=[norm(w) for w in W]
    cur=0; unmatched=0; out=[]
    for n,i,v in mine:
        a=v.split(); an=[norm(w) for w in a]
        key=[x for x in an[:5] if x]
        found=None
        for p in range(cur,min(cur+2500,len(WN))):
            if WN[p:p+len(key)]==key: found=p;break
        if found is None:
            unmatched+=1; out.append(f'{n}.{i}: sin anclaje'); continue
        win=WN[found:found+len(an)+25]
        sm=difflib.SequenceMatcher(None,an,win,autojunk=False)
        blocks=[b for b in sm.get_matching_blocks() if b.size>0]
        end=blocks[-1].b+blocks[-1].size
        for tag,i1,i2,j1,j2 in sm.get_opcodes():
            if tag!='equal' and j2<=end and i2<=len(an):
                x=' '.join(a[i1:i2]); y=' '.join(W[found+j1:found+j2])
                if norm(x)!=norm(y) and len(x)+len(y)<80: out.append(f'{n}.{i}: MIO «{x}» / OTRA «{y}»')
        cur=found+max(end,1)
    print('=====',path.split('/')[-1][:60],'sin anclaje:',unmatched)
    print('\n'.join(out))
