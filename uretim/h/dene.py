from hrk import *
I=isk();print('kalça',I.kalca,I.len['Left'],I.uc['Left'])
L=[]
for a in('cmu-10_01','cmu-127_05','cmu-16_35'):
    G,H,d=mocap(a);print(a,len(G),d,H[0],H[-1]);n=len(G);an=type('A',(),dict(ad=a,d=d));H2=H.copy();H2[:,[0,2]]-=H[:,[0,2]];L.append(yaprak(an,8,60,cikti=(G,H2,np.zeros((n,2)))))
an=An('durus',1,{'hp':[(0,[0,I_y(),0])]});G,H,Y=an.cikar();print(denet(G,H,Y,False));L.append(yaprak(an,8,30,cikti=(G,H,Y)))
cv2.imwrite('/root/fab/t1.jpg',np.vstack(L))
