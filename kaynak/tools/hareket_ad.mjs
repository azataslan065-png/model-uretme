// kaynak adı → [Türkçe ad, küme, döngü mü]. Kümeler: temel yuru zipla dovus silah dans jest spor is yara zombi buyu otur
const T=`
angry|Öfkelenme|jest|1
attack-ground-pound|Yere yumruk|dovus|0
backflip|Geriye takla|zipla|0
bow|Selamlama (eğilme)|jest|0
bow-pull|Yay germe|silah|0
bow-pull-hold|Yay gerili bekleme|silah|1
bow-release|Ok atma|silah|0
burpee|Burpee|spor|1
cheer-one-arms|Tek kol tezahürat|jest|1
cheer-two-arms|Çift kol tezahürat|jest|1
chest-open|Sandık açma|is|0
chop-tree|Ağaç kesme|is|1
chop-wood|Odun kırma|is|1
clapping|Alkışlama|jest|1
climb-ladder|Merdiven tırmanma|zipla|1
climb-pipe|Boru tırmanma|zipla|1
climb-wall|Duvar tırmanma|zipla|1
climbup-1m-rm|Engele çıkma|zipla|0
confused|Şaşkınlık|jest|1
consume|Yeme|is|0
consume-powerup|Güç içeceği içme|is|0
crawl|Emekleme|yuru|1
crouch-idle|Çömelik bekleme|temel|1
crouch-walk|Çömelik yürüme|yuru|1
dab|Dab|dans|0
dagger-stab|Hançer saplama|silah|0
dance-arm-pump|Kol dansı|dans|1
dance-body-roll|Dalga dansı|dans|1
dance-charleston|Charleston|dans|1
dance-reach-hip|Kalça dansı|dans|1
dance-simple|Basit dans|dans|1
death-a|Ölüm: geriye|yara|0
death-b|Ölüm: öne|yara|0
death-c|Ölüm: diz üstü|yara|0
death-d|Ölüm: yana|yara|0
death-spin-rm|Ölüm: dönerek|yara|0
defend|Gard alma|dovus|1
dizzy|Baş dönmesi|yara|1
dodge-back|Geri kaçış|dovus|0
dodge-left|Sola kaçış|dovus|0
dodge-right|Sağa kaçış|dovus|0
driving|Araç sürme|otur|1
drumming|Davul çalma|is|1
drunk-walk|Sarhoş yürüyüşü|yuru|1
dual-wield-combo|Çift silah kombosu|silah|0
dual-wield-cross-slash|Çift silah çapraz|silah|0
farm-harvest|Hasat|is|1
farm-plantseed|Tohum ekme|is|1
farm-watering|Sulama|is|1
fighting-idle|Dövüş bekleme|dovus|1
fighting-left-jab|Sol direkt|dovus|0
fighting-right-jab|Sağ direkt|dovus|0
fishing-cast|Olta atma|is|0
fishing-catch|Balık yakalama|is|0
fishing-reel|Olta sarma|is|1
fixing-kneeling|Diz çöküp tamir|is|1
flying-forward|Uçma|buyu|1
flying-forward-super|Süper kahraman uçuşu|buyu|1
freefall|Serbest düşüş|zipla|1
glide|Süzülme|buyu|1
golf-drive|Golf vuruşu|spor|0
golf-idle|Golf bekleme|spor|1
greeting|El sallama|jest|1
grenade-throw|El bombası atma|silah|0
guitar-playing|Gitar çalma|is|1
hammering|Çekiçle vurma|is|1
head-nod|Baş sallama (evet)|jest|1
help-one-arm|Yardım çağırma|jest|1
help-two-arms|İki kolla yardım çağırma|jest|1
hit-chest|Göğse darbe|yara|0
hit-head|Başa darbe|yara|0
hit-knockback|Geri savrulma|yara|0
idle-a|Bekleme|temel|1
idle-foldarms|Kollar bağlı bekleme|temel|1
idle-hurt|Yaralı bekleme|temel|1
idle-lantern|Fenerle bekleme|temel|1
idle-listening|Dinleme|temel|1
idle-rail|Korkuluğa yaslanma|temel|1
idle-rail-call|Korkulukta seslenme|temel|1
idle-shakeoff|Silkelenme|temel|0
idle-shield|Kalkanlı bekleme|silah|1
idle-shield-break|Kalkan kırılması|silah|0
idle-subtle|Sakin bekleme|temel|1
idle-sword|Kılıçlı bekleme|silah|1
idle-talking|Konuşma|jest|1
idle-talkingphone|Telefonla konuşma|jest|1
idle-torch|Meşaleyle bekleme|temel|1
insult|Hakaret|jest|0
interact|Etkileşim (düğmeye basma)|is|0
jog|Hafif koşu|yuru|1
jump-2|Zıplama|zipla|0
jump-air|Havada kalma|zipla|1
jump-attack|Zıplayıp saldırma|dovus|0
jump-land|Yere iniş|zipla|0
jump-running|Koşarken zıplama|zipla|0
jump-start|Zıplama başlangıcı|zipla|0
jumping-jacks|Açılıp kapanma|spor|1
kick-breach|Kapı tekmeleme|dovus|0
kick-front|Ön tekme|dovus|0
kick-roundhouse|Döner tekme|dovus|0
kick-side|Yan tekme|dovus|0
kick-spin|Havada döner tekme|dovus|0
kneel|Diz çökme|jest|0
knife-throw|Bıçak atma|silah|0
knock|Kapı çalma|is|0
ladder-idle|Merdivende bekleme|zipla|1
land-three-point|Süper kahraman inişi|zipla|0
laytoidle|Yerden kalkma|otur|0
ledge-climb-up|Çıkıntıdan yukarı çekme|zipla|0
ledge-hang|Çıkıntıda asılma|zipla|1
levitate-entrance|Havalanma|buyu|0
levitate-idle|Havada bekleme|buyu|1
meditate|Meditasyon|otur|1
melee-hook|Kroşe|dovus|0
mining|Kazma vurma|is|1
moonwalk|Ay yürüyüşü|dans|1
mount-idle|Ata binme|otur|1
ninjajump-idle|Ninja havada|zipla|1
ninjajump-land|Ninja iniş|zipla|0
ninjajump-start|Ninja sıçrayış|zipla|0
one-hand-slash-combo|Tek el kılıç kombosu|silah|0
one-hand-weapon-idle|Tek el silahla bekleme|silah|1
open-door|Kapı açma|is|0
overhandthrow|Üstten fırlatma|spor|0
pick-up|Yerden alma|is|0
pickup-table|Masadan alma|is|0
pistol-aim-down|Tabanca aşağı nişan|silah|1
pistol-aim-neutral|Tabanca nişan|silah|1
pistol-aim-up|Tabanca yukarı nişan|silah|1
pistol-fire|Tabanca ateş|silah|0
pistol-idle|Tabancalı bekleme|silah|1
pistol-idle-aim|Tabancayla hazır|silah|1
pistol-prone|Yatarak nişan|silah|1
pistol-reload|Tabanca doldurma|silah|0
pistol-reload-2|Tabanca doldurma 2|silah|0
pistol-shoot|Tabanca seri ateş|silah|0
pistol-walk|Tabancayla yürüme|silah|1
polearm-idle|Mızraklı bekleme|silah|1
polearm-run|Mızrakla koşu|silah|1
power-burst|Güç patlaması|buyu|0
power-up|Güç toplama|buyu|1
pray|Dua etme|jest|1
punch-cross|Çapraz yumruk|dovus|0
punch-jab|Direkt yumruk|dovus|0
push|İtme|is|1
pushup|Şınav|spor|1
reject|Reddetme|jest|0
rifle-fire|Tüfek ateş|silah|0
rifle-idle|Tüfekli bekleme|silah|1
rifle-reload|Tüfek doldurma|silah|0
rifle-run|Tüfekle koşu|silah|1
rifle-walk|Tüfekle yürüme|silah|1
roll|Yuvarlanma|zipla|0
rope-hang|İpte asılma|zipla|1
rope-pull|Halat çekme|is|1
rope-swing|İpte sallanma|zipla|1
run-anime|Anime koşusu|yuru|1
run-female|Kadın koşusu|yuru|1
run-stealth|Gizlice koşu|yuru|1
salute|Asker selamı|jest|0
shield-dash-rm|Kalkanla atılma|silah|0
shield-oneshot|Kalkanla vurma|silah|0
shiver|Titreme (üşüme)|jest|1
shovel-dig|Kürekle kazma|is|1
singing|Şarkı söyleme|jest|1
sit-ground-crying|Yerde ağlama|otur|1
sit-ground-idle|Yerde oturma|otur|1
sitting-enter|Oturma|otur|0
sitting-exit|Sandalyeden kalkma|otur|0
sitting-idle|Sandalyede bekleme|otur|1
sitting-talking|Oturarak konuşma|otur|1
sitting-writing|Oturarak yazma|otur|1
sleeping|Uyuma|otur|1
slide|Kayma|zipla|1
slide-exit|Kaymadan kalkma|zipla|0
slide-start|Kaymaya başlama|zipla|0
spear-throw|Mızrak atma|silah|0
spear-thrust|Mızrak saplama|silah|0
spell-simple-enter|Büyüye başlama|buyu|0
spell-simple-exit|Büyüyü bitirme|buyu|0
spell-simple-idle|Büyü tutma|buyu|1
spell-simple-shoot|Büyü fırlatma|buyu|0
sprint|Depar|yuru|1
staff-combo|Asa kombosu|silah|0
staff-spin|Asa çevirme|silah|1
strafe-left|Sola yan yürüme|yuru|1
strafe-right|Sağa yan yürüme|yuru|1
swim-2|Serbest yüzme|spor|1
swim-fwd|Yüzme|spor|1
swim-idle|Suda bekleme|spor|1
sword-attack|Kılıç darbesi|silah|0
sword-attack-air-vertical|Havadan kılıç|silah|0
sword-block|Kılıçla blok|silah|0
sword-dash-rm|Kılıçla atılma|silah|0
sword-regular-a|Kılıç savurma 1|silah|0
sword-regular-b|Kılıç savurma 2|silah|0
sword-regular-c|Kılıç savurma 3|silah|0
sword-regular-combo|Kılıç kombosu|silah|0
texting-walk|Mesajlaşarak yürüme|yuru|1
throw-ball|Top atma|spor|0
tightrope-walk|İpte yürüme|yuru|1
tired-hunched|Yorgun, eğik|yara|1
tired-kneeling|Yorgun, diz çökmüş|yara|1
tumbling|Parende|spor|0
turn-left-180|Sola 180° dönme|temel|0
turn-left-90|Sola 90° dönme|temel|0
turn-right-180|Sağa 180° dönme|temel|0
turn-right-90|Sağa 90° dönme|temel|0
two-hand-blast|İki elle ışın|buyu|0
two-handed-horizontal-swing|İki el yatay savurma|silah|0
two-handed-overhead-slam|İki el tepeden vurma|silah|0
victory|Zafer|jest|1
victory-fist-pump|Yumruk sıkma (zafer)|jest|0
walk|Yürüme|yuru|1
walk-backwards|Geri geri yürüme|yuru|1
walk-carry|Taşıyarak yürüme|yuru|1
walk-cautious|Tedbirli yürüme|yuru|1
walk-female|Kadın yürüyüşü|yuru|1
walk-formal|Resmî yürüyüş|yuru|1
walk-happy|Neşeli yürüyüş|yuru|1
walk-injured|Topallama|yuru|1
walk-large|İri yürüyüş|yuru|1
walk-relaxed|Rahat yürüyüş|yuru|1
walk-stealth|Gizlice yürüme|yuru|1
wall-run|Duvarda koşma|zipla|1
weapon-block|Silahla blok|silah|0
weapon-draw|Silah çekme|silah|0
yes|Evet|jest|0
zombie-idle|Zombi bekleme|zombi|1
zombie-idle-2|Zombi bekleme 2|zombi|1
zombie-rise|Zombi kalkışı|zombi|0
zombie-run|Zombi koşusu|zombi|1
zombie-scratch|Zombi tırmalama|zombi|0
zombie-walk|Zombi yürüyüşü|zombi|1
zombie-walk-2|Zombi yürüyüşü 2|zombi|1
zombie-walk-3|Zombi yürüyüşü 3|zombi|1
zombie-yell|Zombi haykırışı|zombi|0`;
export const INSAN=T.trim().split('\n').map(l=>{const[f,a,g,d]=l.split('|');return{f,a,g,d:+d}});
export const KUME={temel:'Bekleme ve dönme',yuru:'Yürüme ve koşu',zipla:'Zıplama ve tırmanma',dovus:'Dövüş',silah:'Silah ve kılıç',dans:'Dans',jest:'Jest ve duygu',spor:'Spor',is:'İş ve günlük',otur:'Oturma ve yatma',yara:'Yaralanma ve ölüm',buyu:'Büyü ve uçma',zombi:'Zombi',canli:'Hareketler',arac:'Hareketler'};
// canlılar: hedef iskelet, kaynak, eşleme, hareketler
const ay=s=>{const o={};for(const p of s.trim().split(/\s+/)){const[a,b]=p.split(':');o[a]=b;if(/_l$/.test(a))o[a.slice(0,-1)+'r']=b.replace(/_l$/,'_r').replace(/_L$/,'_R')}return o};
const bas4='omuz:spine_3 boyun:spine_4 bas:head cene:mouth kuyruk_1:tail_1 kuyruk_2:tail_2 kuyruk_3:tail_3 kuyruk_uc:tail_4 kalca:hips bel:spine_2 arka_but_l:back_leg_upper_l arka_diz_l:back_leg_lower_l arka_topuk_l:back_leg_ankle_l arka_pati_l:back_leg_foot_l ';
export const CANLI=[
 {r:'dort',k:'fox',p:'dort-',m:ay(bas4+'on_kol_l:front_leg_upper_l on_dirsek_l:front_leg_lower_l on_bilek_l:front_leg_ankle_l on_pati_l:front_leg_foot_l kulak_l:ear_1_l'),h:{idle:['Bekleme (kedi köpek)',1],'idle-alert':['Tetikte bekleme',1],walk:['Yumuşak yürüyüş',1],trot:['Tırıs',1],run:['Hızlı koşu',1],sneak:['Sinsice yaklaşma',1],jump:['Zıplama',0],fall:['Düşüş',1],sit:['Oturma',0],sleep:['Uyuma',1],bark:['Havlama',0],howl:['Uluma',0],bite:['Isırma',0],fetch:['Getirme',0],flip:['Takla',0],'play-bow':['Oyuna davet',1],'scratch-ear':['Kulak kaşıma',1],'shake-off':['Silkelenme',0],swim:['Yüzme',1],death:['Ölme',0]}},
 {r:'dort',k:'horse',p:'at-',m:ay('omuz:spine_4 boyun:spine_5 bas:head cene:mouth kuyruk_1:tail_1 kuyruk_2:tail_2 kuyruk_3:tail_3 kuyruk_uc:tail_4 kalca:hips bel:spine_2 arka_but_l:back_leg_upper_l arka_diz_l:back_leg_lower_l arka_topuk_l:back_leg_ankle_l arka_pati_l:back_leg_foot_l on_kol_l:front_leg_upper_l on_dirsek_l:front_leg_lower_l on_bilek_l:front_leg_ankle_l on_pati_l:front_leg_foot_l kulak_l:ear_1_l'),h:{idle:['At: bekleme',1],walk:['At: yürüyüş',1],trot:['At: tırıs',1],run:['At: dörtnala',1],rear:['At: şahlanma',0],kick:['At: çifte atma',0],eating:['At: otlama',1],headbut:['At: kafa atma',0],'turn-left':['At: sola dönme',1],'turn-right':['At: sağa dönme',1],sleep:['At: uyuma',1],'lay-to-idle':['At: yerden kalkma',0],death:['At: ölme',0]}},
 {r:'kus',k:'bird',p:'kus-',m:ay('govde:hips boyun:spine_2 bas:head kuyruk_1:tail_1 kuyruk_uc:tail_3 kanat_1_l:wing_1_L kanat_2_l:wing_2_L kanat_3_l:wing_4_L kanat_uc_l:wing_5_L but_l:UpperLeg_L bilek_l:AnkleLeg_L pence_l:Toes_L'),h:{idle:['Doğal bekleme',1],walk:['Doğal yürüyüş',1],hop:['Sekme',1],flap:['Yerinde kanat çırpma',1],glide:['Doğal süzülme',1],'take-off':['Havalanma',0],land:['Konma',0],death:['Ölme',0]}},
 {r:'dino',k:'kaiju',p:'dino-',m:ay('kalca:hips gogus:spine_3 boyun:spine_4 bas:head cene:mouth kol_l:front_leg_upper_l dirsek_l:front_leg_lower_l el_l:hand_l but_l:back_leg_upper_l diz_l:back_leg_lower_l topuk_l:back_leg_ankle_l ayak_l:back_leg_foot_l kuyruk_1:tail_1 kuyruk_2:tail_2 kuyruk_3:tail_3 kuyruk_4:tail_4 kuyruk_uc:tail_5'),h:{idle:['Ağır bekleme',1],walk:['Ağır yürüyüş',1],attack:['Pençe saldırısı',0],'tail-attack':['Kuyruk saldırısı',0],roar:['Uzun kükreme',0],hit:['Darbe alma',0],swim:['Yüzme',1],death:['Ölme',0]}},
 {r:'balik',k:'shark',p:'balik-',m:ay('govde:pelvis bas:neck cene:mouth_1 kuyruk_1:tail_2 kuyruk_2:tail_4 kuyruk_3:tail_6 kuyruk_4:tail_7 kuyruk_uc:tail_8 yuzgec_l:front_fin_1_l yuzgec_uc_l:front_fin_2_l'),h:{idle:['Suda bekleme',1],'swim-horizontal':['Köpek balığı yüzüşü',1],'swim-vertical':['Yunus yüzüşü',1],bite:['Saldırıp ısırma',0],hit:['Darbe alma',0],'dead-floating':['Ölü yüzme',1]}},
 {r:'orumcek',k:'spider',p:'orumcek-',m:ay('govde:hips karin:tail_1 bas:head '+['a','b','c','d'].map((x,i)=>`b${i+1}_1_l:leg_${x}_1_l b${i+1}_2_l:leg_${x}_2_l b${i+1}_3_l:leg_${x}_3_l`).join(' ')),h:{idle:['Doğal bekleme',1],walk:['Doğal yürüyüş',1],jump:['Sıçrama',0],attack:['Ön bacakla saldırı',0],bite:['Isırma',0],eating:['Yeme',1],'threat-display':['Tehdit duruşu',1],hit:['Darbe alma',0],death:['Ölme',0]}},
];
