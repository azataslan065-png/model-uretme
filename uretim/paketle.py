import json,struct,os,glob,zipfile,shutil
K='/root/fab/cikti/';O='/home/claude/gonder/paket/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
S={'saha-modeller':sorted(glob.glob(K+'saha/saha_*.glb')),'saha-hareketler':sorted(glob.glob(K+'hareket/saha/*.glb')),'yalikent-hareketler':sorted(glob.glob(K+'hareket/yalikent/*.glb'))}
G=dict(insanlar='polis_erkek polis_kadin saglikci doktor itfaiyeci yasli_adam yasli_kadin is_adami is_kadini isci esnaf turist kurye plaj_erkek',araclar='itfaiye cop_kamyonu modern_ambulans sehir_otobusu dolmus cekici tir ustu_acik polis_motoru kurye_motoru',tekneler='surat_teknesi jetski balikci_teknesi vapur yat',binalar='itfaiye_binasi havaalani_terminali kontrol_kulesi hangar deniz_feneri cankurtaran_kulesi plaj_bari vapur_iskelesi tamirhane',hayvanlar='sokak_kedisi sokak_kopegi marti guvercin')
h={os.path.basename(f)[:-4] for f in glob.glob(K+'yalikent/*.glb')};G['esyalar']=' '.join(sorted(h-set(' '.join(G.values()).split())))
for k,v in G.items():
    for a in v.split(): assert a in h,a
    S['yalikent-'+k]=[K+f'yalikent/{a}.glb' for a in v.split()]
M=['# Model listesi','','Hepsi GLB; ölçü metre, taban yerde, ön yüz +Z. İnsanlar ve hareketler Mixamo kemik adlarını kullanır.','','Oyunda kullanırken: hareketin Hips konumunu karakterin kalça yüksekliği / 0,986 oranıyla çarpın. Oturma ve diz çökmede karakterin en alt noktasını yere oturtun; boyu 1,80 olmayanlarda ayak 3-7 cm batabilir ya da kalkabilir.','Hareketler yerinde oynar; kök yolu animasyonun extras.kok_yolu_xz alanındadır. sedye_tasi iki kişiliktir (ikinci iskelet arka_ ön eklidir).','Kaynak: MakeHuman (CC0) insan gövdesi, CMU ve Quaternius (CC0) hareket verisi üstüne elle kurulan hareketler; geri kalanı bu proje için üretildi.','']
def oz(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);t=0
    for x in j['nodes']:
        if 'mesh' in x:
            for p in j['meshes'][x['mesh']]['primitives']: t+=j['accessors'][p['indices']]['count']//3
    return t,[x.get('name') for x in j['nodes'] if 'mesh' in x],[(a['name'],a.get('extras',{})) for a in j.get('animations',[])],len(b)
for k,L in S.items():
    M+=['## '+k+f' ({len(L)} dosya)','']
    if 'hareket' in k: M+=['| Dosya | Süre | Döngü |','|---|---|---|']
    else: M+=['| Dosya | Üçgen | Parçalar | MB |','|---|---|---|---|']
    for f in L:
        t,p,a,b=oz(f);n=os.path.basename(f)
        if 'hareket' in k: e=a[0][1];M.append(f"| {n} | {e.get('sure',0):.2f} sn | {'evet' if e.get('dongu') else 'hayır'} |")
        else: M.append(f"| {n} | {t} | {', '.join(p)}{' — hareketler: '+', '.join(x[0] for x in a) if a else ''} | {b/1e6:.1f} |")
    M.append('')
    with zipfile.ZipFile(O+k+'.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in L: z.write(f,os.path.basename(f))
    print(k,len(L),round(os.path.getsize(O+k+'.zip')/1e6,1),'MB')
open(O+'MODELLER.md','w').write('\n'.join(M))
