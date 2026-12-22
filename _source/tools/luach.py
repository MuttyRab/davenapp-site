import json,re,sys
P={'Achrei Mot':'Acharei Mos','Achrei Mot-Kedoshim':'Acharei Mos-Kedoshim','Bechukotai':'Bechukosai','Behar-Bechukotai':'Behar-Bechukosai','Beha’alotcha':'Beha’aloscha','Bereshit':'Bereishis','Chayei Sara':'Chayei Sarah','Chukat':'Chukas','Chukat-Balak':'Chukas-Balak','Ki Tavo':'Ki Savo','Ki Teitzei':'Ki Seitzei','Ki Tisa':'Ki Sisa','Matot-Masei':'Matos-Masei','Nasso':'Naso','Shemot':'Shemos','Shmini':'Shemini','Sh’lach':'Shelach','Toldot':'Toldos','Vaetchanan':'Va’eschanan','Vaera':'Va’era','Vayetzei':'Vayeitzei','Yitro':'Yisro','Vayeilech':'Vayeilech'}
M={'Tevet':('טֵבֵת','Teves'),"Sh'vat":('שְׁבָט','Shevat'),'Adar':('אֲדָר','Adar'),'Adar I':('אֲדָר א׳','Adar I'),'Adar II':('אֲדָר ב׳','Adar II'),'Nisan':('נִיסָן','Nisan'),'Iyyar':('אִיָּר','Iyar'),'Sivan':('סִיוָן','Sivan'),'Tamuz':('תַּמּוּז','Tammuz'),'Av':('אָב','Av'),'Elul':('אֱלוּל','Elul'),'Tishrei':('תִּשְׁרֵי','Tishrei'),'Cheshvan':('חֶשְׁוָן','Cheshvan'),'Kislev':('כִּסְלֵו','Kislev')}
OMIT=re.compile(r'Chag HaBanot|Sigd|HaAliyah|Yom Kippur Katan|BeHaB|Leil Selichos|LaBeheimos|HaAtzma|HaShoah|HaZikaron|Yerushalayim|Hebrew Language Day|Family Day|Herzl Day|Jabotinsky Day|Rabin Memorial|Ben-Gurion Day|Purim Koton$(?<!Shushan Purim Koton)x')
def ev(x,il):
    out=[]
    for e in x['ev']:
        if OMIT.search(e): continue
        m=re.match(r'Chanukah: (\d)',e)
        if m:
            n=int(m[1]); 
            if '8th Day' in e: e='Chanukah, day 8'
            else: e='Erev Chanukah' if n==1 else f'Chanukah, day {n-1}'
        if re.search('CH’’M',e): e='Chol HaMoed '+e.split()[0]
        if 'Hoshana Raba' in e: e='Hoshana Rabbah'
        e=re.sub(r'^(Rosh Hashana) \d+$',r'Rosh Hashanah',e); e=e.replace('Rosh Hashana II','Rosh Hashanah, day 2').replace('Erev Rosh Hashana','Erev Rosh Hashanah')
        e=re.sub(r'^(Pesach|Sukkos|Shavuos) I$',r'\1',e)if not re.search('Shavuos I$',e) else 'Shavuos'
        e=re.sub(r'^(Pesach|Sukkos|Shavuos) II$',r'\1, day 2',e); e=e.replace('Pesach VIII','Acharon shel Pesach').replace('Pesach VII','Shevi’i shel Pesach')
        e=e.replace('Tish’a','Tisha').replace(' (observed)','').replace('Tzom Tammuz','Shivah Asar B’Tammuz').replace('Sh’vat','Shevat').replace('Tamuz','Tammuz').replace('Iyyar','Iyar').replace('BiShvat','BiShevat').replace('Koton','Katan').replace('Shmini','Shemini').replace('Asara B','Asarah B')
        if x['w']!=6 and e.startswith('Shabbos '): continue
        out.append(e)
    # the more specific occasion leads: Rosh Chodesh before Chanukah
    out.sort(key=lambda e:0 if e.startswith('Rosh Chodesh') else 1)
    return ' and '.join(dict.fromkeys(out))
E_,PL=[''],['']
def idx(L,v):
    if v not in L:L.append(v)
    return L.index(v)
def codes(x):
    if x['chag']: return 'X'
    if x['w']==6: return 'S'
    r=set(x['r']);s=x['sub'];c=''
    if 'Hallel' in s:c+='H'
    if 'Kinnot' in s:c+='K'
    if 'Torah reading' in s:c+='T'
    if 'Musaf' in s:c+='M'
    for k,t in(('Y','yaaleh-vyavo'),('A','al-hanissim'),('N','aneinu'),('C','nachem'),('Z','aseret'),('U','tal-umatar'),('G','geshem'),('B','barech'),('D','tal')):
        if t in r:c+=k
    if x['ld']:c+='L'
    c+= 't' if x['t'] and x['mt'] else 'f' if x['t'] else 'n'
    return c
res={}
for f in('di','il'):
    L=json.load(open(f'luach-{f}.json'));res[f]=[f"{codes(x)}.{idx(E_,ev(x,f=='il')) or ''}.{idx(PL,P.get((x.get('p')or'').replace('Parashat ',''),(x.get('p')or'').replace('Parashat ',''))) or ''}".rstrip('.') for x in L]
L=json.load(open('luach-di.json'));months=[]
for i,x in enumerate(L):
    if i==0 or x['hd']==1: months.append([i-(x['hd']-1),x['hm'],x['he'].rsplit(' ',1)[1],x['hy']])
mk=list(M);mo=[[a,mk.index(b),c,d] for a,b,c,d in months]
diff={i:b for i,(a,b) in enumerate(zip(res['di'],res['il'])) if a!=b}
hy={}
data={'start':L[0]['d'],'months':[M[k] for k in mk],'m':[[a,b] for a,b,c,d in mo],'years':{d:c for a,b,c,d in mo},'y':[d for a,b,c,d in mo],'e':E_,'p':PL,'d':'/'.join(res['di']),'i':'/'.join(f'{k}:{v}' for k,v in diff.items())}
js='window.DAVEN_LUACH='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';'
open(sys.argv[1],'w').write('/* Generated from Daven 1.0.11: what the app adds to each day, 1 December 2026 to 31 December 2031, nusach Ashkenaz. Do not edit by hand. */\n'+js+'\n')
import gzip;print(len(js),len(gzip.compress(js.encode())),len(diff));print(E_)
for i,x in enumerate(L):
    if x['d'] in('2026-12-11','2026-12-15','2026-12-18','2026-12-20','2026-12-22','2027-04-20','2027-08-12','2027-10-07','2027-10-11'):print(x['d'],res['di'][i],res['il'][i])
