# Poly Haven ve ambientCG (CC0) adaylarının ad listesi: çağ paketi seçimi için
import requests,json,os
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};O='/tmp/v';R={}
for t in('textures','models','hdris'):
    j=requests.get('https://api.polyhaven.com/assets?t='+t,headers=H,timeout=90).json();R[t]={k:[v.get('name'),v.get('categories'),v.get('tags'),v.get('dimensions')] for k,v in j.items()}
A=[]
for q in('lava','ground','moss','bark','rock','leaf','foliage','mud','gravel'):
    try:
        j=requests.get('https://ambientcg.com/api/v2/full_json',params={'type':'Material,Atlas,Decal','q':q,'limit':100,'include':'tagData'},headers=H,timeout=90).json();A+=[[x['assetId'],x.get('tags')] for x in j['foundAssets']]
    except Exception as e: print('HATA',q,e)
R['acg']=A;json.dump(R,open(O+'/liste.json','w'));print({k:len(v) for k,v in R.items()})
