import json,re
d=json.load(open('en_raw.json'))
def fix(s):
    s=re.sub(r'^(?:l|1) ?announce','I announce',s)
    s=re.sub(r'^1 would','I would',s)
    s=s.replace('Da€évas','Daévas').replace('Anura','Ahura').replace('wooc-','wood-')
    s=re.sub(r'(Fire) i\.$',r'\1.',s)
    s=s.replace('later s moon','later moon')
    s=re.sub(r'(Dahvyuma)(?:,,|\*|’%|%)',r'\1,',s)
    s=s.replace('Aibigaya.,','Aibigaya,')
    s=s.replace('error., I','error, I').replace('water,, and','water, and')
    s=s.replace('zeal <?)','zeal ?)')
    s=s.replace("(Rectitude ;?)","(Rectitude ?)")
    s=re.sub(r"\(as complete\)\. ‘$",'(as complete).',s)
    s=re.sub(r"(Ahura Mazda's son!) h$",r'\1',s)
    s=re.sub(r"(Mazda-made\.) n u$",r'\1',s)
    s=re.sub(r"(Mazda gave\.) a$",r'\1',s)
    s=re.sub(r"(saints\.) p$",r'\1',s)
    s=re.sub(r"(ritual order\.) a$",r'\1',s)
    s=re.sub(r"(Mazda's Fire\.) p$",r'\1',s)
    s=re.sub(r"(Mazda created\.) r$",r'\1',s)
    s=s.replace('Ahd','Ahú')
    s=s.replace('(The Zaotar speaks :)','(The Zaotar speaks:)')
    s=re.sub(r'forth to me\. r \(The Zaotar again','forth to me. (The Zaotar again',s)
    s=s.replace('The Yénhé hatam','The Yénhé hátam').replace('(The Yénhé hatam follows.)','(The Yénhé hátam follows.)')
    # proper-name normalisation (OCR inconsistent between copies)
    for a,b in [('Aiwisrdthrima','Aiwisrúthrima'),('Aiwisrathrima','Aiwisrúthrima'),('Zarathustrdétema','Zarathustrótema'),('Zarathustrdtema','Zarathustrótema'),('Zarathustré6tema','Zarathustrótema'),('Zarathustrétema','Zarathustrótema'),
                ('Maidy6-zaremya','Maidhyó-zaremaya'),('Maidhy6-zaremaya','Maidhyó-zaremaya'),('Maidhy6-shema','Maidhyó-shema'),('Maidhyd-shema','Maidhyó-shema'),('Maidy6-shema','Maidhyó-shema'),
                ('Maidhydirya','Maidhyáirya'),('Maidhyairya','Maidhyáirya'),('Maidhyadirya','Maidhyáirya'),('Maidhyairya','Maidhyáirya'),
                ('Patishahya','Paitishahya'),('Hadhdnaépata','Hadhánaépata'),('Ydirya','Yáirya'),('Madhya','Mahya'),('Fradat-vispadam-hugyaiti','Fradat-vispam-hugaiti'),('Fradat-vispam-hugyaiti','Fradat-vispam-hugaiti'),
                ('Apbam-napat','Apam-napat'),('Napat-apam','Napat-apam')]:
        s=s.replace(a,b)
    s=re.sub(r'Fradat- (fshu|vispam)',r'Fradat-\1',s).replace('Mazda- made','Mazda-made').replace('ever- helpful','ever-helpful').replace('Fradat- fshu','Fradat-fshu')
    s=s.replace('water- springs','water-springs').replace('Mazda- \nmade','Mazda-made')
    s=re.sub(r'\s{2,}',' ',s).strip()
    return s
out={n:[fix(v) for v in vs] for n,vs in d.items()}
json.dump(out,open('en_clean.json','w'),ensure_ascii=False,indent=1)
bad=[r'€',r'\s[a-z]$',r'[*™¢%]',r'wooc',r'Anura',r'<\?',r',,',r'\s[;:]\s',r'‘$']
for n,vs in out.items():
    for i,s in enumerate(vs,1):
        for p in bad:
            if re.search(p,s): print('RESTO',n,i,p,s[-60:])
print({n:len(v) for n,v in out.items()})
for k in ['1','3','7']:
    print(k, out[k][0][:200]); 
print(out['3'][23]); print(out['7'][26]); print(out['8'][0])
