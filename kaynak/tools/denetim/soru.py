# Claude'un sorusunu (soru dalı: SORU.md + görüntüler) Gemini'ye iletir, ikisini de KONUSMA.md'ye yazar
import base64,glob,json,os,sys,time,datetime,urllib.request,urllib.error
DENETCI='gemini-4-hydrogen' # tek ve sabit denetçi: model değişince ölçü de değişiyordu
D,W=sys.argv[1:3];K=os.environ['GEMINI_API_KEY'];S=open(D+'/SORU.md').read().strip()
z=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime('%d.%m %H:%M')
DY=open(D+'/DOSYA').read().strip() if os.path.exists(D+'/DOSYA') else 'KONUSMA.md';f=W+'/'+DY;E=open(f).read() if os.path.exists(f) else '# Claude ile Gemini konuşması\n\nEn yeni konuşma en altta. Metinler değiştirilmeden yazılır.\n'
G=sorted(glob.glob(D+'/*.jpg'))[:18];gv=open(D+'/GOREV.md' if os.path.exists(D+'/GOREV.md') else 'GOREV.md').read()[:9000]
P=[{'text':'AZAT adlı kullanıcı yokken onun yerine karar veren bağımsız danışman ve denetçisin. Karşındaki, uygulamayı yapan Claude. Övme; AZAT telefonda bakınca neyi beğenmez, onu söyle. Görmediğin şeyi uydurma. Kısa, somut, Türkçe ve maddeli yaz; seçenek sorulursa birini seç. Kök sürüme onay veremezsin, onu yalnız AZAT verir.\n\n=== AZAT\'IN GÖREVİ ===\n'+gv+'\n\n=== ÖNCEKİ KONUŞMA ===\n'+E[-14000:]+'\n\n=== CLAUDE\'UN SORUSU ===\n'+S}]
for g in G:P+=[{'text':'Görüntü: '+os.path.basename(g)},{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(open(g,'rb').read()).decode()}}]
R=None
for t in range(24):
    for m in [DENETCI]:
        try:
            q=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/'+m+':generateContent',json.dumps({'contents':[{'role':'user','parts':P}],'generationConfig':{'temperature':.3}}).encode(),{'x-goog-api-key':K,'content-type':'application/json'});j=json.load(urllib.request.urlopen(q,timeout=400));R=''.join(p.get('text','') for p in j['candidates'][0]['content']['parts'] if not p.get('thought')).strip()
            if R:break
        except urllib.error.HTTPError as e:print(m,e.code,flush=True)
        except Exception as e:print(m,type(e).__name__,flush=True)
    if R:break
    time.sleep(45)
if not R:sys.exit('CEVAP YOK')
os.makedirs(W+'/konusma',exist_ok=True);r=[]
for g in G:
    n=f"{datetime.datetime.now().strftime('%m%d%H%M')}-{os.path.basename(g)}";open(W+'/konusma/'+n,'wb').write(open(g,'rb').read());r.append(f'[{os.path.basename(g)}](konusma/{n})')
open(f,'w').write(E.rstrip()+f'\n\n---\n\n## 🟠 Claude · {z()}\n\n{S}\n'+(f'\nGörüntüler: {", ".join(r)}\n' if r else '')+f'\n## 🔵 Gemini · {z()} · {m}\n\n{R}\n');print(R)
