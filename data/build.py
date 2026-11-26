# Combines data/<id>.json into phrases.json in the app's category order.
import json,os,sys
ORDER=['greet','intro','numbers','airport','border','hotel','taxi','transit','directions','restaurant','food','cafe','shop','money','sights','beach','phone','family','smalltalk','health','emergency']
here=os.path.dirname(os.path.abspath(__file__))
cats=[]
for cid in ORDER:
    f=os.path.join(here,cid+'.json')
    if not os.path.exists(f):print('missing',cid);continue
    d=json.load(open(f,encoding='utf-8'));cats.append({'id':d['id'],'name':d['name'],'items':d['items']})
json.dump({'v':1,'cats':cats},open(os.path.join(here,'..','phrases.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(cats),'categories',sum(len(c['items']) for c in cats),'phrases')
