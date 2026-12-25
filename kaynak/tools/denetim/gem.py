# Gemini'ye ortak çağrı: güçlü modeller önce, hafifler yalnız uzun beklemeden sonra
import os,json,time,re,base64,urllib.request,urllib.error
U='https://generativelanguage.googleapis.com/v1beta/models/'
def resim(f):return{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(open(f,'rb').read()).decode()}}
def sor(P,sema=None,sic=.2,tur=12,guclu=6):
    g={'contents':[{'role':'user','parts':P}],'generationConfig':{'temperature':sic,**({'responseMimeType':'application/json','responseSchema':sema} if sema else {})}}
    for t in range(tur):
        for m in ['gemini-4-hydrogen','gemini-4-helium']+(['gemini-3.8-flash','gemini-3.7-flash'] if t>=guclu else []):
            try:
                q=urllib.request.Request(U+m+':generateContent',json.dumps(g).encode(),{'x-goog-api-key':os.environ['GEMINI_API_KEY'],'content-type':'application/json'});j=json.load(urllib.request.urlopen(q,timeout=600));y=''.join(p.get('text','') for p in j['candidates'][0]['content']['parts'] if not p.get('thought')).strip()
                return(json.loads(y) if sema else y),j.get('modelVersion',m)
            except urllib.error.HTTPError as e:print(m,e.code,re.sub(r'\s+',' ',e.read().decode(errors='ignore'))[:140],flush=True)
            except Exception as e:print(m,type(e).__name__,str(e)[:140],flush=True)
        time.sleep(75)
    raise SystemExit('GEMINI CEVAP VERMEDİ')
s=lambda *e:{'type':'STRING',**({'enum':list(e)} if e else {})};n={'type':'INTEGER'};ar=lambda i:{'type':'ARRAY','items':i};ob=lambda g,**p:{'type':'OBJECT','properties':p,'required':g}
