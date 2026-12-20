import json,re
B=json.load(open('blocks.json'))
EXP={'28':11,'29':11,'30':11,'31':22,'32':16,'33':14,'34':15,'43':16,'44':20,'45':11,'46':19,'47':6,'48':12,'49':12,'50':11,'51':22,'53':9}
def clean(s):
    s=re.sub(r'\n\s*p\.? ?\d+[^\n]*\n','\n',s)
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r' [;:«»|]+(?=[\s,.)\]!?]|$)','',s)
    s=re.sub(r'(?<=[A-Za-z\)\]\'’]) [0-9](?=[\s,.;:)\]!?]|$)','',s)
    s=re.sub(r'\s+([,.;:!?])',r'\1',s)
    return re.sub(r'\s{2,}',' ',s)
def pat(n):
    # tolera OCR: 1 -> "11", "l", "I"
    alts={1:r'(?:1|11|l|I)',11:r'(?:11|II|ll|I1|1I)'}.get(n,str(n))
    return re.compile(r'(?:(?<=\s)|^)'+alts+r'(?: ?[0-9])?(?: ?\.{1,2}|,) ?(?=\S)')
def split_verses(seg,n_exp,start_pat1=None):
    pos=[];cur=0
    for n in range(1,n_exp+1):
        m=pat(n).search(seg,cur)
        if not m: break
        pos.append((n,m.start(),m.end())); cur=m.end()
    out=[]
    for i,(n,a,b) in enumerate(pos):
        e=pos[i+1][1] if i+1<len(pos) else len(seg)
        out.append(seg[b:e])
    intro=seg[:pos[0][1]] if pos else ''
    return out,intro
def segment(blk,mark):
    seg=blk[mark:]
    seg=re.sub(r'^\s*Translation\.? *','',seg)
    return seg
R={};INTRO={}
def run(key,blk,mark,exp,tail_marker='\nFootnotes'):
    seg=segment(blk,mark)
    vs,intro=split_verses(seg,exp)
    if vs:
        last=vs[-1]; e=last.find(tail_marker)
        if e>0: vs[-1]=last[:e]
    R[key]=[clean(v) for v in vs]; INTRO[key]=clean(intro)
for n in ['28','29','30','31','32','33','34','43','44','45','46','47','48']:
    b=B[n]; run(n,b,b.find('\nTranslation')+1,EXP[n])
b=B['49']; run('49',b,b.find('\nTranslation')+1,11)   # el 12 va en el bloque 49b50
b=B['49b50']; seg=segment(b,b.find('\nTranslation')+1); i50=seg.find('Y. L, 1.')
R['_49_12']=clean(re.sub(r'^\s*Y\. XLIX, 12[^.]*\. *','',seg[:i50]))
seg50='1. '+re.sub(r'^Y\. L, 1\. *','',seg[i50:]); 
vs,_=split_verses(seg50,11); e=vs[-1].find('\nFootnotes'); vs[-1]=vs[-1][:e] if e>0 else vs[-1]
R['50']=[clean(v) for v in vs]
b=B['51']; ks=[m.start() for m in re.finditer(r'\nTranslation\.? *\n',b)]
run('51',b,ks[0]+1,22); run('53',b,ks[1]+1,9)
R['49'].append(R.pop('_49_12'))
lab=re.compile(r'\s*(\((?:The |She |He )[^()]{2,60}\.\))\s*$')
for key in ('53',):
    v=R[key]
    for i in range(len(v)-1):
        m=lab.search(v[i])
        if m:
            v[i+1]=m.group(1)+' '+v[i+1]; v[i]=v[i][:m.start()].rstrip()
json.dump({'v':R,'intro':INTRO},open('en_raw.json','w'),ensure_ascii=False,indent=1)
for k,e in EXP.items(): print(k,len(R[k]),e,'OK' if len(R[k])==e else '<<< REVISAR')
