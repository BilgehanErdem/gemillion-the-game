# Gemillion prompt list v9 (Dec 25): varied, answerable prompts. Almost none are about the title.
import sys;sys.path.insert(0,'/tmp/build/human')
from texts import HUMAN as H0
ORIG={"Open World":["Name an open-world game","Açık dünya bir oyun söyle"],"Souls-like":["Name a hard game like Dark Souls","Dark Souls gibi zor bir oyun söyle"],"Horror":["Name a horror game","Bir korku oyunu söyle"],"Survival":["Name a survival game","Bir hayatta kalma oyunu söyle"],"Puzzle":["Name a puzzle game","Bir bulmaca oyunu söyle"],"Racing":["Name a racing game","Bir yarış oyunu söyle"],"City Builder":["Name a city-building game","Bir şehir kurma oyunu söyle"],"Metroidvania":["Name a Metroidvania (like Hollow Knight)","Bir Metroidvania söyle (Hollow Knight gibi)"],"Sandbox":["Name a sandbox game","Bir sandbox oyunu söyle"],"Space":["Name a game set in space","Uzayda geçen bir oyun söyle"],"Farming Sim":["Name a farming game","Bir çiftlik oyunu söyle"],"Card Game":["Name a card game","Bir kart oyunu söyle"],"FPS":["Name a first-person shooter","Bir FPS (birinci şahıs nişancı) oyunu söyle"],"Zombies":["Name a game with zombies in it","İçinde zombi olan bir oyun söyle"],"Free":["Name a free game on Steam","Steam'de ücretsiz bir oyun söyle"],"Roguelike":["Name a roguelike (die and start over)","Bir roguelike oyun söyle (ölünce baştan başlanan)"],"Platformer":["Name a platformer","Bir platform oyunu söyle"],"Stealth":["Name a game where you sneak around","Gizlice ilerlediğin bir oyun söyle"],"Cyberpunk":["Name a cyberpunk game","Cyberpunk temalı bir oyun söyle"],"Post-apocalyptic":["Name a game set after the end of the world","Dünyanın sonundan sonra geçen bir oyun söyle"],"Turn-Based Strategy":["Name a turn-based strategy game","Sıra tabanlı bir strateji oyunu söyle"],"Medieval":["Name a game with knights and castles","Şövalyeli, kaleli bir oyun söyle"],"Pirates":["Name a game with pirates","İçinde korsan olan bir oyun söyle"],"Dinosaurs":["Name a game with dinosaurs","İçinde dinozor olan bir oyun söyle"]}
H=dict(H0)
for k in ['Runner','Creature Collector','Auto Battler','God Game','Looter Shooter','Hero Shooter','ATV','BMX','Skating','Cycling','Bikes','Boss Rush','Capybaras','Spaceships','2D Platformer','Building','Military','Rhythm','Falling Blocks','Skiing','Snowboarding','Foxes','Bowling','Dice','Top-Down Shooter',"Shoot 'Em Up",'Action-Adventure','Job Simulator','Motocross','Trading Card Game','Tennis','Baseball','Hockey']: H.pop(k,None)
H.update({
"Creature Collector":["Name a game where you catch creatures (like Pokémon)","Yaratık yakaladığın bir oyun söyle (Pokémon gibi)"],
"Job Simulator":["Name a game where you do a normal job","Normal bir iş yaptığın bir oyun söyle"],
"God Game":["Name a game where you play as a god","Tanrı olarak oynadığın bir oyun söyle"],
"Hero Shooter":["Name a shooter with different heroes (like Overwatch)","Farklı kahramanları olan bir nişancı oyunu söyle (Overwatch gibi)"],
"Dystopian":["Name a game set in a dark, messed-up future","Karanlık, bozulmuş bir gelecekte geçen bir oyun söyle"],
"Automation":["Name a game where you build a factory","Fabrika kurduğun bir oyun söyle"],
"Colony Sim":["Name a game where you run a colony","Koloni yönettiğin bir oyun söyle"],
"Walking Simulator":["Name a game that is mostly walking and story","Çoğunlukla yürüyüp hikâye izlediğin bir oyun söyle"],
"Beat 'em up":["Name a game where you punch your way through","Yumruk atarak ilerlediğin bir oyun söyle"],
"Parkour":["Name a game with parkour","İçinde parkur olan bir oyun söyle"],
"Crime":["Name a game about crime","Suçla ilgili bir oyun söyle"],
"Demons":["Name a game where you fight demons","İblislerle savaştığın bir oyun söyle"],
"Robots":["Name a game with robots","İçinde robot olan bir oyun söyle"],
"Co-op":["Name a game you can play with a friend","Arkadaşınla oynayabileceğin bir oyun söyle"],
"Split Screen":["Name a split-screen game","Bölünmüş ekranla oynanan bir oyun söyle"],
"Local Multiplayer":["Name a game to play on one couch with friends","Aynı koltukta arkadaşlarla oynanan bir oyun söyle"],
"PvP":["Name a game where you fight other players","Diğer oyuncularla savaştığın bir oyun söyle"],
"Funny":["Name a funny game","Komik bir oyun söyle"],
"Cute":["Name a cute game","Sevimli bir oyun söyle"],
"Pixel Graphics":["Name a pixel-art game","Piksel grafikli bir oyun söyle"],
"Story Rich":["Name a game with a great story","Hikâyesi güzel bir oyun söyle"],
"Difficult":["Name a really hard game","Çok zor bir oyun söyle"],
"Relaxing":["Name a relaxing game","Rahatlatıcı bir oyun söyle"],
"Mystery":["Name a mystery game","Bir gizem oyunu söyle"],
"Female Protagonist":["Name a game where you play as a girl or woman","Kız ya da kadın karakterle oynadığın bir oyun söyle"],
"Choices Matter":["Name a game where your choices change the story","Seçimlerinin hikâyeyi değiştirdiği bir oyun söyle"],
"Multiple Endings":["Name a game with more than one ending","Birden fazla sonu olan bir oyun söyle"],
"Hand-drawn":["Name a game with hand-drawn art","Elle çizilmiş gibi görünen bir oyun söyle"],
"Physics":["Name a game with silly or fun physics","Fiziği eğlenceli bir oyun söyle"],
"Destruction":["Name a game where you smash everything","Her şeyi yıktığın bir oyun söyle"],
"Cartoony":["Name a game that looks like a cartoon","Çizgi film gibi görünen bir oyun söyle"],
"Memes":["Name a meme game","Bir meme oyunu söyle"],
"Snow":["Name a game with lots of snow","Bol karlı bir oyun söyle"],
"Fast-Paced":["Name a fast-paced game","Çok hızlı bir oyun söyle"],
"Character Customization":["Name a game where you make your own character","Kendi karakterini yarattığın bir oyun söyle"],
"Family Friendly":["Name a game the whole family can play","Tüm ailenin oynayabileceği bir oyun söyle"],
"Competitive":["Name a competitive game","Rekabetçi bir oyun söyle"],
"Massively Multiplayer":["Name a game with tons of players online","Çok fazla oyuncunun birlikte oynadığı bir oyun söyle"],
"eSports":["Name an esports game","Bir e-spor oyunu söyle"],
"Loot":["Name a game about collecting loot","Ganimet topladığın bir oyun söyle"],
"Retro":["Name a retro-style game","Retro tarzı bir oyun söyle"],
"1980s":["Name a game with an 80s feel","80'ler havası olan bir oyun söyle"],
"Arcade":["Name an arcade game","Bir arcade oyunu söyle"],
"Level Editor":["Name a game where you can build your own levels","Kendi bölümlerini yapabildiğin bir oyun söyle"],
"Moddable":["Name a game people love to mod","Modlarıyla ünlü bir oyun söyle"],
"Remake":["Name a remake of an older game","Eski bir oyunun yeniden yapımını söyle"],
"Dark Humor":["Name a game with dark humor","Kara mizahlı bir oyun söyle"],
"Villain Protagonist":["Name a game where you play the bad guy","Kötü adamı oynadığın bir oyun söyle"],
"Cleaning":["Name a game where you clean things","Temizlik yaptığın bir oyun söyle"],
"Decorating":["Name a game where you decorate","Dekorasyon yaptığın bir oyun söyle"],
"Typing":["Name a typing game","Klavyede yazı yazarak oynanan bir oyun söyle"],
"Based On A Novel":["Name a game based on a book","Bir kitaptan uyarlanan bir oyun söyle"],
"Education":["Name a game that teaches you something","Sana bir şey öğreten bir oyun söyle"],
"Futuristic":["Name a game set in the future","Gelecekte geçen bir oyun söyle"],
"Jump Scare":["Name a game with jump scares","Aniden korkutan (jump scare) bir oyun söyle"],
"Great Soundtrack":["Name a game with great music","Müzikleri harika bir oyun söyle"],
"Bullet Time":["Name a game with slow motion","Ağır çekim olan bir oyun söyle"],
"Side Scroller":["Name a side-scrolling game","Yandan görünümlü (side-scroller) bir oyun söyle"],
"Emotional":["Name a game that can make you cry","Seni ağlatabilecek bir oyun söyle"],
"Surreal":["Name a really weird game","Çok tuhaf bir oyun söyle"],
"Programming":["Name a game about coding","Kodlamayla ilgili bir oyun söyle"],
"Exploration":["Name a game about exploring","Keşfetmekle ilgili bir oyun söyle"],
"Grand Strategy":["Name a game where you rule a country","Ülke yönettiğin bir oyun söyle"],
"Lovecraftian":["Name a game with creepy tentacle monsters (like Cthulhu)","Cthulhu gibi canavarları olan bir oyun söyle"],
"Swordplay":["Name a game with sword fights","Kılıç dövüşü olan bir oyun söyle"],
"Extraction Shooter":["Name a game where you grab loot and escape","Ganimeti kapıp kaçtığın bir oyun söyle"],
"Open World Survival Craft":["Name a game where you gather, craft and survive","Toplayıp üretip hayatta kaldığın bir oyun söyle"],
"Naval Combat":["Name a game with ship battles","Gemi savaşları olan bir oyun söyle"],
"Artificial Intelligence":["Name a game about AI","Yapay zekâ hakkında bir oyun söyle"],
"Medical Sim":["Name a game where you are a doctor or run a hospital","Doktor olduğun ya da hastane yönettiğin bir oyun söyle"],
"Vehicular Combat":["Name a game where vehicles fight","Araçların savaştığı bir oyun söyle"],
"Alternate History":["Name a game where history went differently","Tarihin farklı geliştiği bir oyun söyle"],
"Voxel":["Name a game made of blocks (like Minecraft)","Bloklardan yapılmış bir oyun söyle (Minecraft gibi)"],
"Political Sim":["Name a game about politics","Siyasetle ilgili bir oyun söyle"],
"Precision Platformer":["Name a platformer that makes you rage","Seni sinirlendiren zor bir platform oyunu söyle"],
"Sokoban":["Name a game where you push boxes","Kutu ittiğin bir bulmaca oyunu söyle"],
"Time Manipulation":["Name a game where you control time","Zamanı kontrol ettiğin bir oyun söyle"],
"Bullet Heaven":["Name a game like Vampire Survivors","Vampire Survivors gibi bir oyun söyle"],
"Boomer Shooter":["Name an old-school shooter (like DOOM)","Eski tarz bir nişancı oyunu söyle (DOOM gibi)"],
"FMV":["Name a game with real filmed actors","Gerçek oyuncuların filme alındığı bir oyun söyle"],
"Cold War":["Name a Cold War game","Soğuk Savaş'ta geçen bir oyun söyle"],
"Noir":["Name a dark detective-movie-style game (noir)","Kara film (noir) tarzı bir oyun söyle"],
"CRPG":["Name a classic-style RPG (like Baldur's Gate)","Klasik tarz bir RPG söyle (Baldur's Gate gibi)"],
"Gothic":["Name a gothic game (dark castles, vampires)","Gotik bir oyun söyle (karanlık kaleler, vampirler)"],
})
TAGS={**ORIG,**H}
# ---- natural combinations: adjective + kind + ending, written out by hand
NOUN={"Horror":("horror game","korku oyunu"),"Racing":("racing game","yarış oyunu"),"Puzzle":("puzzle game","bulmaca oyunu"),"Survival":("survival game","hayatta kalma oyunu"),"Platformer":("platformer","platform oyunu"),"FPS":("first-person shooter","FPS oyunu"),"Shooter":("shooter","nişancı oyunu"),"RPG":("RPG","RPG oyunu"),"Sports":("sports game","spor oyunu"),"Card Game":("card game","kart oyunu"),"Fighting":("fighting game","dövüş oyunu"),"City Builder":("city-building game","şehir kurma oyunu"),"Farming Sim":("farming game","çiftlik oyunu"),"Management":("management game","yönetim oyunu"),"Open World":("open-world game","açık dünya oyunu"),"Roguelike":("roguelike","roguelike oyun"),"Visual Novel":("visual novel","görsel roman"),"Tower Defense":("tower defense game","kule savunma oyunu"),"Sandbox":("sandbox game","sandbox oyunu"),"Metroidvania":("Metroidvania","Metroidvania oyunu"),"Point & Click":("point-and-click game","tıkla-oyna oyunu"),"Party Game":("party game","parti oyunu"),"Life Sim":("life sim","yaşam simülasyonu"),"RTS":("real-time strategy game","gerçek zamanlı strateji oyunu"),"Turn-Based Strategy":("turn-based strategy game","sıra tabanlı strateji oyunu"),"MMORPG":("MMORPG","MMORPG oyunu"),"Stealth":("stealth game","gizlilik oyunu"),"Hidden Object":("hidden object game","gizli nesne oyunu"),"Building":("building game","inşa oyunu"),"Action RPG":("action RPG","aksiyon RPG oyunu"),"Beat 'em up":("beat 'em up","beat 'em up oyunu"),"Driving":("driving game","araba sürme oyunu"),"Dungeon Crawler":("dungeon crawler","zindan oyunu"),"Crafting":("crafting game","üretim oyunu"),"Souls-like":("Souls-like game","Souls-like oyun"),"Flight":("flying game","uçuş oyunu"),"Simulator":("simulator","simülatör"),"Third-Person Shooter":("third-person shooter","üçüncü şahıs nişancı oyunu"),"Base Building":("base-building game","üs kurma oyunu"),"Bullet Hell":("bullet hell game","mermi yağmuru oyunu")}
ADJ={"Free":("free","ücretsiz"),"Co-op":("co-op","co-op (arkadaşla oynanan)"),"Funny":("funny","komik"),"Cute":("cute","sevimli"),"Pixel Graphics":("pixel-art","piksel grafikli"),"Anime":("anime-style","anime tarzı"),"Relaxing":("relaxing","rahatlatıcı"),"Difficult":("really hard","çok zor"),"VR":("VR","VR"),"Fantasy":("fantasy","fantastik"),"Sci-fi":("sci-fi","bilim kurgu"),"Retro":("retro","retro tarzı"),"Medieval":("medieval","orta çağ"),"Open World":("open-world","açık dünya"),"PvP":("player-vs-player","oyunculara karşı oynanan"),"Hand-drawn":("hand-drawn","elle çizilmiş"),"Dark Fantasy":("dark fantasy","karanlık fantastik"),"Psychological Horror":("psychological horror","psikolojik korku"),"Cyberpunk":("cyberpunk","cyberpunk"),"Turn-Based":("turn-based","sıra tabanlı"),"Survival":("survival","hayatta kalma temalı")}
SUF={"Zombies":("with zombies","zombili"),"Space":("set in space","uzayda geçen"),"Post-apocalyptic":("set after the end of the world","dünyanın sonundan sonra geçen"),"Story Rich":("with a great story","hikâyesi güzel"),"World War II":("set in World War II","İkinci Dünya Savaşı'nda geçen"),"Magic":("with magic","büyülü"),"Aliens":("with aliens","uzaylılı"),"Robots":("with robots","robotlu"),"Dragons":("with dragons","ejderhalı"),"Cats":("with cats","kedili"),"Female Protagonist":("where you play as a girl or woman","kız ya da kadın karakterle oynanan"),"Multiple Endings":("with more than one ending","birden fazla sonu olan"),"Great Soundtrack":("with great music","müzikleri harika"),"Crafting":("with crafting","üretim yapılan"),"Vampires":("with vampires","vampirli"),"Choices Matter":("where your choices matter","seçimlerin önemli olduğu"),"Mystery":("with a mystery to solve","gizem çözdüğün"),"Local Multiplayer":("you can play on one couch","aynı koltukta oynanan"),"Demons":("with demons","iblisli"),"Physics":("with fun physics","fiziği eğlenceli"),"Base Building":("where you build a base","üs kurduğun")}
A="""Free:Shooter,RPG,Horror,Racing,Card Game,Platformer,Puzzle,Survival,Visual Novel,Fighting,Tower Defense,Party Game,MMORPG,Open World
Co-op:Horror,Survival,Shooter,Puzzle,RPG,Platformer,Roguelike,Open World,Building,Racing,FPS,Tower Defense,Dungeon Crawler,Beat 'em up,Crafting
Funny:Horror,RPG,Platformer,Puzzle,Racing,Shooter,Point & Click,Party Game,Card Game,Visual Novel,Fighting,Management
Cute:Platformer,Puzzle,RPG,Farming Sim,Horror,Card Game,Management,Life Sim,Visual Novel,Roguelike,Party Game,Tower Defense
Pixel Graphics:RPG,Platformer,Horror,Shooter,Roguelike,Metroidvania,Puzzle,Survival,Farming Sim,Point & Click,Management,Racing
Anime:RPG,Fighting,Shooter,Card Game,Platformer,Visual Novel,Action RPG,Horror,Puzzle,Open World
Relaxing:Puzzle,Building,City Builder,Farming Sim,Driving,Management,Card Game,Hidden Object
Difficult:Platformer,Puzzle,Shooter,RPG,Roguelike,Horror,Racing,Bullet Hell
VR:Horror,Shooter,Puzzle,Racing,Sports,RPG,Flight,Survival
Fantasy:Card Game,Turn-Based Strategy,Open World,Roguelike,Tower Defense,City Builder,Visual Novel,RTS,Platformer,Survival
Sci-fi:Horror,RPG,RTS,Puzzle,Survival,Platformer,Card Game,Racing,Turn-Based Strategy,City Builder
Retro:Shooter,Horror,Platformer,RPG,Racing,Beat 'em up
Medieval:RPG,Survival,City Builder,RTS,Open World,Building
Open World:RPG,Survival,Shooter,Horror,Racing,Crafting
PvP:Shooter,Card Game,Survival,Racing
Hand-drawn:Platformer,Puzzle,RPG,Horror,Point & Click
Dark Fantasy:Action RPG,Card Game,Roguelike,Souls-like
Turn-Based:RPG,Roguelike,Card Game
Cyberpunk:RPG,Shooter
Co-op:Action RPG,Sandbox,Farming Sim,Party Game,Management,Stealth
Free:FPS,Roguelike,Sandbox,RTS,Turn-Based Strategy
Funny:Stealth,Survival,Open World
Cute:Survival,City Builder,Crafting,Shooter
Pixel Graphics:Open World,Card Game,Fighting,Tower Defense,Stealth,City Builder,Dungeon Crawler,Sandbox
Anime:Roguelike,Survival,Racing
Relaxing:Platformer,Open World,Survival,Crafting,Point & Click
Difficult:FPS,Metroidvania,Survival,Turn-Based Strategy
VR:FPS,Fighting,Driving,Sandbox,Stealth
Fantasy:Shooter,Puzzle,Crafting,Dungeon Crawler
Sci-fi:Metroidvania,Stealth,Building,Open World,Visual Novel,Point & Click,Roguelike
Retro:Puzzle,Fighting,FPS"""
S="""Zombies:Shooter,Survival,FPS,Open World,Tower Defense
Space:Shooter,RTS,Survival,RPG,Building,Horror
Post-apocalyptic:Survival,RPG,Shooter
Story Rich:Horror,Puzzle,Shooter,Platformer,Visual Novel,Point & Click,Open World
World War II:Shooter,Turn-Based Strategy,RTS,FPS
Magic:RPG,Roguelike,Card Game
Aliens:Shooter,Horror
Robots:Shooter,Puzzle,Platformer
Dragons:RPG
Cats:Puzzle,Platformer
Female Protagonist:Horror,RPG,Platformer,Puzzle
Multiple Endings:Horror,RPG,Visual Novel
Great Soundtrack:Platformer,RPG,Shooter,Puzzle
Crafting:Survival,RPG
Choices Matter:RPG,Horror
Mystery:Horror,Puzzle,Point & Click
Local Multiplayer:Fighting,Racing,Platformer
Demons:Shooter,RPG
Physics:Puzzle,Platformer
Base Building:Survival,RTS
Zombies:RPG,Puzzle
Space:Sandbox,Puzzle,Roguelike,Open World
Robots:RPG
Aliens:RTS,Survival
Mystery:Visual Novel,RPG
Female Protagonist:Visual Novel,Action RPG"""
DROPC="Hand-drawn + RPG|Hand-drawn + Horror|Retro + Puzzle|Retro + Fighting|VR + Stealth|VR + RPG|Relaxing + Survival|Anime + Survival|Cute + Shooter|Funny + Card Game|Cute + Horror|Funny + Puzzle|Hand-drawn + Puzzle|Pixel Graphics + Tower Defense|Pixel Graphics + Fighting|VR + Puzzle|Medieval + Survival|Sci-fi + Racing|Free + Platformer|Free + Puzzle|Retro + Horror|Difficult + Horror".split('|')
A2="""
Free:Idler,MOBA,Zombies,Battle Royale
VR:Zombies,Fishing
Co-op:Zombies,Heist,Party Game
Horror:Point & Click,Visual Novel,Puzzle,Shooter,FPS
Anime:JRPG,Hack and Slash
Medieval:Strategy
"""
COMBO={}
def art(w): return 'an ' if (w[0].lower() in 'aeiou' or w[:3] in('RPG','FPS')) else 'a '
def cap(s): return ('İ' if s[0]=='i' else s[0].upper())+s[1:]
for l in A.split('\n'):
    a,ns=l.split(':')
    for n in ns.split(','):
        e=ADJ[a][0]+' '+NOUN[n][0];COMBO[a+' + '+n]=["Name "+art(e)+e,cap(ADJ[a][1]+' bir '+NOUN[n][1])+' söyle']
for l in S.split('\n'):
    a,ns=l.split(':')
    for n in ns.split(','):
        e=NOUN[n][0]+' '+SUF[a][0];COMBO[n+' + '+a]=["Name "+art(e)+e,cap(SUF[a][1]+' bir '+NOUN[n][1])+' söyle']
NOUN.update({"Idler":("idle or clicker game","boşta (idle) ya da tıklama oyunu"),"MOBA":("MOBA","MOBA oyunu"),"Battle Royale":("battle royale game","battle royale oyunu"),"JRPG":("Japanese RPG","Japon RPG'si"),"Hack and Slash":("hack and slash game","kes-biç oyunu"),"Fishing":("fishing game","balık tutma oyunu"),"Zombies":("zombie game","zombi oyunu"),"Heist":("heist or robbery game","soygun oyunu")})
ADJ["Horror"]=("horror","korku türünde")
for l in A2.strip().split('\n'):
    a,ns=l.split(':')
    for n in ns.split(','):
        if n in NOUN and a in ADJ:
            e=ADJ[a][0]+' '+NOUN[n][0];COMBO[a+' + '+n]=["Name "+art(e)+e,cap(ADJ[a][1]+' bir '+NOUN[n][1])+' söyle']
for c in DROPC: COMBO.pop(c,None)
if __name__=='__main__': print(len(ORIG),len(TAGS),len(COMBO));print(list(COMBO.values())[::17])
