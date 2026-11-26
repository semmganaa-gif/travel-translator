import json,sys,re
bad=0
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf-8'))
    assert set(d)=={'id','name','items'},f'{f}: keys'
    seen=set()
    for i,it in enumerate(d['items']):
        p=f'{f}#{i} {it[0] if it else ""}'
        def e(m):
            global bad;bad+=1;print('ERR',p,'|',m)
        if not(isinstance(it,list) and len(it)==6 and all(isinstance(x,str) and x.strip() for x in it)):e('need 6 non-empty strings');continue
        mn,en,zh,py,th,tr=it
        if mn in seen:e('duplicate mn')
        seen.add(mn)
        if not re.search('[Ѐ-ӿ]',mn):e('mn not Cyrillic')
        if not re.search('[一-鿿]',zh):e('zh has no Chinese')
        if re.search('[一-鿿]',py) or not re.search('[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]',py):e('pinyin missing tone marks or has hanzi')
        if not re.search('[฀-๿]',th):e('th has no Thai')
        if re.search('ดิฉัน|ค่ะ|คะ|ฉัน',th):e('female/neutral form in th')
        if th.count('ผม')!=tr.count('phǒm'):e('ผม/phǒm count mismatch')
        if th.count('ครับ')!=tr.count('khráp'):e('ครับ/khráp count mismatch')
        if re.search('[฀-๿]',tr):e('Thai script in romanization')
        if mn.rstrip().endswith('?')!=(en.rstrip().endswith('?')):e('question mark mismatch mn/en')
    print(f'{f}: {len(d["items"])} items')
print('OK' if not bad else f'{bad} problems')
