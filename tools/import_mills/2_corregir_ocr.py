import json,re
C=json.load(open('en_clean.json')); INTRO=json.load(open('en_raw.json'))['intro']
# (himno, verso(1-based), viejo, nuevo)
FIX=[
('28',1,'Gathas.!)','Gathas!)'),('28',2,'O Mazda s,','O Mazda,'),('28',4,'to helps! }','to help!'),
('28',5,'pass s)','pass)'),('28',5,'Iam','I am'),('28',5,'(And) So long','(And) so long'),
('28',6,'most hold off','must hold off'),('28',6,'foulness) z!','foulness)!'),
('28',10,'since.we','since we'),('28',11,'(my.)','(my)'),
('29',1,'by, whom','by whom'),('29',1,'blow, of','blow of'),('29',2,'peZ ','') ,('29',2,'Righteousness How','Righteousness: How'),
('29',3,'war capable','was capable'),('29',6,'named s (as','named (as'),('29',5,'in our doubt; (and He will answer)','in our doubt); (and He will answer)'),('29',6,'ground.!','ground!'),
('29',8,'good abode: (and','good abode (and'),('29',9,'lamented (: Woe','lamented (Woe'),
('30',5,'And,He chose','And He chose'),('30',5,'whichdare performed)','which (are performed)'),
('30',6,'(They made their pr32 fo} fatal decision.)','(They made their fatal decision.)'),
('30',7,'Power,.the','Power, the'),('30',7,'so let; (that, p: 33 body) be','so let (that body) be'),
('30',8,'Daé€évas','Daévas'),('30',8,'two hands.; of','two hands of'),('30',9,'Mazda; (even)','Mazda (even)'),
('30',10,'Shall gather','shall gather'),('30',11,'portion.)!','portion)!'),
('31',3,'Spirit.,','Spirit,'),('31',3,'believers s!','believers!'),('31',4,'appeal.,','appeal,'),('31',5,'may be:.','may be.'),
('31',6,'victory.)','victory)'),('31',6,'(glory <)!','(glory)!'),('31',7,'may’st. Thou','may’st Thou'),
('31',9,'choice.) t','choice.)'),('31',10,'creed >.','creed.'),('31',12,'spirits. (not','spirits (not'),
('31',15,'award; for','award for'),('31',16,'so be.?','so be?'),('31',20,'Long life Shall','Long life shall'),('31',20,'speech Shall','speech shall'),
('31',21,'friend u,','friend,'),
('32',1,'His: lord','His lord'),('32',2,'Shall she','shall she'),('32',3,'perversion s.','perversion.'),('32',4,'thoughts s,','thoughts,'),
('32',7,'knowest.,','knowest,'),('32',8,'to content, our','to content our'),('32',11,'the great: of','the great of'),
('32',14,'Grehma s;','Grehma;'),('32',14,'Said (to be set)','said (to be set)'),('32',15,'Heaven).!','Heaven)!'),
('33',2,'good z,','good,'),('33',5,'1, who','I, who'),('33',7,'p: 75 ',''),('33',7,'zeal.!)','zeal!)'),
('33',10,'doI pray, but for us; as well','do I pray, but for us as well'),('33',11,'whatsoever.!','whatsoever!'),('33',14,'Power.!','Power!'),
('34',1,'sight,),','sight),'),('34',2,'Spirit;s','Spirit'),('34',2,'You s,','You,'),('34',2,'praisers p','praisers.'),
('34',3,'meat- offering','meat-offering'),('34',3,'blessing. é','blessing.'),('34',4,'hands i u','hands.'),
('34',5,'Daévas., and','Daévas, and'),('34',6,'sign: of','sign of'),('34',7,'woe <?','woe?'),('34',8,'samong','among'),
('34',9,'from us s (Thy','from us (Thy'),('34',12,'saints:>.','saints.'),('34',13,'Righteousness s.','Righteousness.'),
('34',14,'mother. Kine','mother Kine'),
('43',1,'(he may be.)!','(he may be)!'),('43',1,'maintaining. Righteousness','maintaining Righteousness'),
('43',2,'wisdom., those','wisdom, those'),('43',4,'I will: regard','I will regard'),('43',4,'comes +','comes.'),
('43',10,'mighty,whene’er','mighty, whene’er'),('43',13,'(that blessing.) which','(that blessing) which'),
('43',14,'I stand forth: to go','I stand forth to go'),('43',14,'well-remembered. Mathra','well-remembered Mathra'),
('44',1,'This Iask','This I ask'),('44',2,'world,; yea','world; yea'),('44',2,'a friend ps 113','a friend.'),
('44',3,'Save Thee.?','save Thee?'),('44',3,'I know s,','I know,'),('44',4,'This Iask','This I ask'),
('44',5,'This ask Thee','This I ask Thee'),('44',5,'(Spread)','(spread)'),('44',6,'Shall speak','shall speak'),
('44',6,'Mother- kine','Mother-kine'),('44',6,'joy.?','joy?'),('44',7,'beloved <?)','beloved?)'),
('44',9,'This Iask','This I ask'),('44',19,'Knowing well','knowing well'),
('46',1,'part of 2a kinsman','part of a kinsman'),('46',5,'(hostile.) lord','(hostile) lord'),('46',6,'the power., and','the power, and'),('46',6,'reproof s)','reproof)'),
('46',7,'hast Thou: set','hast Thou set'),('46',7,'(had J)','(had I)'),('46',9,'creator. Spake','creator spake'),('46',10,'lead on. (at last).','lead on (at last).'),
('46',12,'Shall not thus fall','shall not thus fall'),('46',15,'to establish. (firmly','to establish (firmly'),
('46',16,'Hv6gva','Hvógva'),('46',16,'Hvégvas','Hvógvas'),('46',17,'Hvdgva','Hvógva'),('46',17,'unlawful. (which','unlawful (which'),('46',17,'(attend) t','(attend).'),
('46',18,'my u € (spirit','my (spirit'),('46',18,'who,as oppressor','who, as oppressor'),('46',18,'will. ‘','will.'),('46',19,'most wise! i n','most wise!'),
('47',1,'folk).,','folk).'),('47',2,'Anura','Ahura'),('47',3,'as S joyful','as joyful'),('47',5,'Anura','Ahura'),
('48',1,'Demon-of- the-Lie','Demon-of-the-Lie'),('48',1,'Shall come','shall come'),('48',1,'then Shall','then shall'),('48',2,'is Known','is known'),
('48',2,'then, Lord?','then, Lord'),('48',3,'chieftain s)','chieftain)'),('48',5,'be given., and','be given, and'),('48',7,'in Thy world. ‘i','in Thy world.'),
('48',10,'joy., whereby','joy, whereby'),('48',10,'crush us s,','crush us,'),('48',10,'evil rule <?','evil rule?'),('48',12,'Shall go on','shall go on'),
('49',1,'Bendva: has','Bendva has'),('49',1,'death.!','death!'),('49',2,'receiving.from','receiving from'),('49',2,'Lord!.','Lord!'),
('49',5,'Wrath.), and','Wrath), and'),('49',7,'(for God s)?','(for God)?'),('49',11,'Shall meet','shall meet'),('49',11,'reprobates); the souls','reprobates) the souls'),
('50',2,'many.splendours','many splendours'),('50',4,'heaven- bound','heaven-bound'),('50',6,'glory.),','glory),'),('50',8,'helper., and','helper, and'),
('50',10,'to make full.) these','to make full) these'),('50',10,'Thy.,praise','Thy praise'),('50',11,'Iam thus','I am thus'),('50',11,'cause)! i u','cause)!'),
('51',4,'fear., the','fear, the'),('51',6,'good yea,','good, yea,'),('51',9,'the.wounding','the wounding'),('51',10,'a son; of','a son of'),('51',11,'Spitama z,','Spitama,'),
('51',12,'impure power h','impure power.'),('51',13,'tongue\'s u (cursing','tongue\'s (cursing'),('51',13,'patins','paths'),
('51',15,'Garéddman, \" i and','Garodman, and'),('51',16,'Mathra.); yea','Mathra); yea'),('51',17,'Hvégva','Hvógva'),('51',18,'Gamdspa the Hvdgva.!','Gamaspa the Hvógva!'),
('51',19,'Maidhy6é-mah','Maidhyó-mah'),('51',20,'disposed.) to grant','disposed) to grant'),('51',22,'Anura','Ahura'),('51',22,'(thrones -)','(thrones)'),
('53',1,'might: grant','might grant'),('53',3,'guardian z.','guardian.'),('53',3,'(She answers.) t','(She answers.)'),('53',4,'Anura','Ahura'),
('53',6,'women.!]','women!]'),('53',6,'Vayu s,','Vayu,'),('53',8,'(our champion.) deliver, the smiter s (as','(our champion) deliver the smiter (as'),('53',9,'poor.!','poor!'),
('45',1,'soeak','speak'),('45',2,'harmful Neither','harmful: Neither'),('45',8,'song., His','song, His'),('45',11,'power., a friend','power, a friend'),

]
def apply(C):
    miss=[]
    for h,v,a,b in FIX:
        t=C[h][v-1]
        if a not in t: miss.append((h,v,a)); continue
        C[h][v-1]=t.replace(a,b,1)
    return miss
# Y28: dividir el verso 11 en 11 y 12
t=C['28'][10]; i=t.find(' 12. ')
C['28'][10:]=[t[:i].strip(), t[i+5:].strip()]
miss=apply(C); print('fixes no aplicados:',miss)
# Y29: rótulos de interlocutor al comienzo del verso siguiente
lab=re.compile(r' ((?:Ahura speaks|Asha answers|Zarathustra intervenes|Ahura|The Ameshéspends|The Geus Urvan|Zarathustra)\.)\s*$')
v=C['29']
for i in range(len(v)-1):
    m=lab.search(v[i])
    if m: v[i+1]='['+m.group(1)+'] '+v[i+1]; v[i]=v[i][:m.start()].rstrip()
# Y53: rótulos de interlocutor
v=C['53']
m=re.search(r'\s*(\(She answers\.\))\s*$',v[2])
if m: v[3]=m.group(1)+' '+v[3]; v[2]=v[2][:m.start()].rstrip()
for i in range(len(v)):
    v[i]=re.sub(r'^\((The (?:priestly )?master of the feast\.|She answers\.)\)',r'[\1]',v[i])
# Y32: introducción entre paréntesis (versos perdidos)
intro=INTRO['32'].strip().replace('death,,','death,')
C['32'][0]=intro+' '+C['32'][0] if intro else C['32'][0]
json.dump(C,open('en_final.json','w'),ensure_ascii=False,indent=1)
print({k:len(x) for k,x in C.items()})
print('32.1:',C['32'][0][:330]); print('29.2:',C['29'][1][:80],'| 29.9:',C['29'][8][:60])
