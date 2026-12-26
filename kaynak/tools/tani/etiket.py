# tür | Türkçe ad | İngilizce adlar
L='''
insan|insan|person;man;woman;child
insan|asker|soldier
insan|futbolcu|football player;soccer player;american football player;athlete in a sports uniform
insan|insansı robot|humanoid robot
insan|oyuncak bebek|doll
insan|aksiyon figürü|action figure
insan|heykel (insan)|statue of a person
dino|tyrannosaurus|tyrannosaurus rex;t-rex dinosaur;theropod dinosaur
dino|velociraptor|velociraptor dinosaur
dino|kanguru|kangaroo
dort|uzun boyunlu dinozor|brachiosaurus;sauropod dinosaur
dort|triceratops|triceratops dinosaur
dort|stegosaurus|stegosaurus dinosaur
dort|köpek|dog
dort|kurt|wolf
dort|tilki|fox
dort|kedi|cat
dort|aslan|lion
dort|kaplan|tiger
dort|leopar|leopard
dort|at|horse
dort|eşek|donkey
dort|zebra|zebra
dort|zürafa|giraffe
dort|inek|cow;bull
dort|koyun|sheep
dort|keçi|goat
dort|geyik|deer
dort|deve|camel
dort|fil|elephant
dort|gergedan|rhinoceros
dort|su aygırı|hippopotamus
dort|ayı|bear
dort|deniz aslanı|sea lion;seal
dort|panda|panda
dort|tavşan|rabbit
dort|fare|mouse animal;rat
dort|sincap|squirrel
dort|maymun|monkey
dort|goril|gorilla
dort|kertenkele|lizard
dort|timsah|crocodile
dort|kaplumbağa|turtle
dort|kurbağa|frog
kus|kuş|bird
kus|kartal|eagle
kus|baykuş|owl
kus|papağan|parrot
kus|tavuk|chicken;rooster
kus|ördek|duck
kus|kaz|goose;swan
kus|penguen|penguin
kus|devekuşu|ostrich
kus|flamingo|pink flamingo
kus|leylek|stork;white stork
kus|güvercin|pigeon
balik|balık|fish
balik|köpek balığı|shark
balik|yunus|dolphin
balik|balina|whale
yilan|yılan|snake
yilan|solucan|worm
orumcek|örümcek|spider
orumcek|akrep|scorpion
orumcek|yengeç|crab
bocek|böcek|beetle;insect
bocek|karınca|ant insect
bocek|kelebek|butterfly
bocek|arı|bee
araba|araba|car;sedan car;hatchback car;station wagon
araba|spor araba|sports car;racing car
araba|klasik araba|vintage car
araba|cip|SUV;jeep
araba|arazi aracı|Land Rover;off-road vehicle;4x4 truck
araba|minibüs|van;minivan
araba|kamyonet|pickup truck
araba|kamyon|truck;lorry;lorry with a tarpaulin
araba|otobüs|bus
araba|itfaiye aracı|fire truck
araba|ambulans|ambulance
araba|traktör|tractor
araba|oyuncak araba|toy car
ikiteker|motosiklet|motorcycle
ikiteker|bisiklet|bicycle
ikiteker|skuter|scooter
ucak|uçak|airplane;airliner
ucak|savaş uçağı|fighter jet
heli|helikopter|helicopter
heli|drone|quadcopter drone
gemi|gemi|ship
gemi|tekne|boat;sailboat
tren|tren|train;locomotive
tren|tramvay|tram
tank|tank|military tank
tank|ekskavatör|excavator;bulldozer
kapili|dolap|wardrobe;cabinet
kapili|çekmeceli dolap|chest of drawers
kapili|buzdolabı|refrigerator
kapili|çamaşır makinesi|washing machine
kapili|fırın|oven
kapili|mikrodalga|microwave oven
kapili|kasa|safe box
kapili|sandık|treasure chest;wooden chest
kapili|kutu|cardboard box
kapili|kapı|door
kapili|valiz|suitcase
kapili|laptop|laptop computer
yapi|ev|house
yapi|bina|building;skyscraper
yapi|kale|castle
yapi|cami|mosque
yapi|köprü|bridge
yapi|kule|tower
yapi|yel değirmeni|windmill
bitki|ağaç|tree
bitki|çiçek|flower
bitki|saksı bitkisi|potted plant
bitki|kaktüs|cactus
bitki|mantar|mushroom
esya|ayakkabı|shoe;sneaker
esya|çizme|boot
esya|çanta|handbag
esya|sırt çantası|backpack
esya|şapka|hat
esya|kask|helmet
esya|gözlük|glasses
esya|saat|wall clock;wristwatch
esya|sandalye|chair
esya|koltuk|armchair;sofa
esya|masa|table
esya|yatak|bed
esya|lamba|lamp
esya|vazo|vase
esya|fincan|mug;cup
esya|çaydanlık|teapot;kettle
esya|şişe|bottle
esya|tabak|plate;bowl
esya|tencere|cooking pot
esya|bıçak|knife
esya|kılıç|sword
esya|silah|gun
esya|çekiç|hammer
esya|matkap|power drill
esya|gitar|guitar
esya|piyano|piano
esya|keman|violin
esya|davul|drum
esya|gramofon|gramophone
esya|radyo|radio
esya|telefon|telephone;smartphone
esya|televizyon|television
esya|kamera|camera
esya|klavye|computer keyboard
esya|kulaklık|headphones
esya|top|ball;soccer ball
esya|oyuncak ayı|teddy bear
esya|kitap|book
esya|kupa|trophy
esya|yüzük|ring jewelry
esya|taç|crown
esya|fıçı|barrel
esya|kova|bucket
esya|şemsiye|umbrella
esya|bebek arabası|baby stroller
esya|çizgi film karakteri|cartoon character figurine
yemek|meyve|fruit
yemek|elma|apple
yemek|muz|banana
yemek|hamburger|hamburger
yemek|pizza|pizza
yemek|pasta|cake
yemek|ekmek|bread
tas|taş|rock
tas|kafatası|skull
tas|heykel|sculpture
'''
R=[(a,b,c.split(';')) for a,b,c in (l.split('|') for l in L.strip().split('\n'))]
P=['a photo of a {}.','a 3D render of a {}.','a {} isolated on a plain background.','a toy {}.','a photo of a {} from the side.','a drawing of a {}.','an old engraving of a {}.']
