# Sınama için serbest lisanslı şehir ve sokak fotoğrafları (Wikimedia Commons); kaynak ve lisans kunye.json'da
import requests,json,os,re,time
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};O='/tmp/v';A='https://commons.wikimedia.org/w/api.php'
Q={'van':'Van Turkey city view','van2':'Van şehir manzara','erzurum':'Erzurum city panorama','kayseri':'Kayseri city view','sivas':'Sivas city view','ankara':'Ankara apartment buildings aerial view','izmir':'İzmir city view from Kadifekale','gaziantep':'Gaziantep city view castle','malatya':'Malatya city panorama','diyarbakir':'Diyarbakır city aerial','adana':'Adana city aerial','trabzon':'Trabzon city view Boztepe','istanbul':'Istanbul apartment blocks aerial residential','konya':'Konya city view','sokak':'Turkey city street apartment buildings sidewalk','sokak2':'Ankara street buildings trees cars','dron':'drone view residential city blocks','yaya':'pedestrians walking street portrait full body'}
K=[]
def al(u,**k):
    for i in range(6):
        r=requests.get(u,headers=H,timeout=90,**k)
        if r.status_code==200:return r
        print('BEKLE',r.status_code,r.headers.get('retry-after'),flush=True);time.sleep(max(int(r.headers.get('retry-after') or 0),8*(i+1)))
    r.raise_for_status();raise IOError('olmadı')
for k,q in Q.items():
    try: time.sleep(3);j=al(A,params=dict(action='query',format='json',generator='search',gsrnamespace=6,gsrlimit=20,maxlag=5,gsrsearch=q+' filetype:bitmap',prop='imageinfo',iiprop='url|size|extmetadata|mime',iiurlwidth=1280)).json()
    except Exception as e: print('HATA',k,e);continue
    n=0
    for p in sorted(j.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',99)):
        i=p['imageinfo'][0];m=i.get('extmetadata',{});l=m.get('LicenseShortName',{}).get('value','')
        if i['mime']!='image/jpeg' or i['width']<1500 or not re.match(r'(CC0|CC BY|Public domain|PD)',l,re.I) or re.search('NC|ND',l): continue
        if i['width']/i['height']>2.4: continue
        try:
            r=al(i['thumburl'])
        except Exception as e: print('HATA',p['title'],e);time.sleep(3);continue
        f=f'{k}_{n}.jpg';open(f'{O}/{f}','wb').write(r.content);K.append(dict(f=f,ad=p['title'],lisans=l,kim=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:120],url=i['descriptionurl']));n+=1;time.sleep(1.5)
        if n>=5: break
    print(k,n)
json.dump(K,open(f'{O}/kunye.json','w'),ensure_ascii=False,indent=1)
