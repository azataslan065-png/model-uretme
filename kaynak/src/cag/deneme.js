// geliştirme sayfası: sahneyi kurar, dışarıdan kamera ve kare istenir
import * as THREE from 'three';import{Sahne}from'./sahne.js';import*as C from'./canli.js';window.THREE=THREE;window.C=C;
const q=new URLSearchParams(location.search);const c=document.createElement('canvas');document.body.append(c);c.style.cssText='position:fixed;inset:0;width:100%;height:100%';
const s=window.S=new Sahne(c,{boy:+q.get('boy')||512,kalite:q.get('k')||'yuksek',sec:q.get('sec')?q.get('sec').split(','):null});await s.yukle(q.get('d')||'g1',q.get('h')||'cisenti');window.hazir=1;
// hareket levhası: bir canlı düz zeminde yürür, yandan kareler
window.yuru=async(ad,o,v,x0,z0,yon,n,ara,kam)=>{const k=await C.kalip(ad),a=new C.Canli(k,s.A,o);s.S.add(a.g);a.koy(x0,z0,yon);a.hv=a.v=v;a.hyon=yon;for(let i=0;i<40;i++)a.guncel(1/30);window.hayvan=a;return a};
