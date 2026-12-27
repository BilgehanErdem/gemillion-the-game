# One In A Gemillion picks chosen by hand: niche games with 500+ reviews that fans love. Checked by pick.py (must fit the prompt, never a common answer).
P0='''Open World: sable; shadows of doubt
Souls-like: death's gambit; thymesia
Horror: iron lung; faith: the unholy
Survival: volcanoids; obenseuer
Puzzle: patrick's parabox; a monster's expedition
Racing: art of rally; inertial drift
City Builder: islanders; before we leave
Metroidvania: haiku, the robot; crypt custodian
Sandbox: poly bridge 2; grow home
Space: hardspace: shipbreaker; solar 2
Farming Sim: ooblets; roots of pacha
Card Game: cobalt core; wildfrost
FPS: northern journey; ion fury
Zombies: zombie night terror; death road to canada
Free: toribash; endless sky
Roguelike: caves of qud; cogmind
Platformer: pseudoregalia; thomas was alone
Stealth: gunpoint; aragami
Cyberpunk: ruiner; invisible, inc
Post-apocalyptic: atom rpg; death trash
Turn-Based Strategy: old world; xenonauts
Medieval: life is feudal: your own; reigns
Pirates: windward; the caribbean sail
Dinosaurs: dinosaur fossil hunter; paleo pines
RPG: moonring; underrail
Fantasy: eastshade; garden story
Anime: rabi-ribi; code vein ii
Sci-fi: the swapper; routine
Shooter: intravenous 2; nuclear blaze
Psychological Horror: the cat lady; detention
Visual Novel: the house in fata morgana; eliza
Management: news tower; mad games tycoon 2
Point & Click: the silent age; primordia
Hidden Object: hidden through time; under leaves
Magic: wizard of legend; spellsworn
Action RPG: tails of iron; astlibra revision
Walking Simulator: tacoma; dear esther
Crafting: bear and breakfast; volcanoids
Sports: wrestling empire; shredders
VR: vertigo 2; pistol whip
Survival Horror: tormented souls; crow country
Dark Fantasy: grime; book of demons
3D Platformer: lunistice; demon turf
Bullet Hell: picayune dreams; zeroranger
Puzzle Platformer: the pedestrian; braid
Life Sim: growing up; chinese parents
Dungeon Crawler: legend of grimrock 2; fate
JRPG: ys ix; epic battle fantasy 5
Detective: tangle tower; paradise killer
RTS: there are no orcs; beyond all
Tower Defense: emberward; dungeon warfare 2
Cats: cat quest; cats in time
Board Game: spirit island; root
Demons: agony; shadows of the damned
Robots: primordia; 9 years of shadows
Automation: factory town; opus magnum
Dystopian: beholder; not for broadcast
Beat 'em up: fight'n rage; one finger death punch 2
Crime: the precinct; this is the police
Parkour: hot lava; deadcore
Mythology: apotheon; jotun
Music: wandersong; thumper
Fighting: skullgirls; lethal league
Cooking: galaxy burger; cook, serve, delicious! 2
Colony Sim: fabledom; clanfolk
Space Sim: rebel galaxy; avorion
World War II: bomber crew; panzer corps gold
Mining: steamworld dig; dig or die
Dragons: slice & dice; century
MMORPG: project: gorgon; eterspire
Shop Keeper: discounty; potionomics
Mechs: hardcore mecha; override
Dogs: farewell north; dog sled saga
Underwater: beyond blue; aquanox
Steampunk: volcanoids; steamworld heist
Battle Royale: battlerite royale; realm royale
Time Travel: the sexy brutale; the messenger
Vampires: cabernet; bloodrayne 2
Tanks: sprocket; tank mechanic
Ninja: cyber shadow; aragami 2
Trains: train valley 2; station to station
Hacking: hacker simulator; quadrilateral cowboy
Western: gunman clive; steamworld dig
Assassins: thief gold; styx: shards
Superhero: gigabash; lego marvel's avengers
MOBA: bloodline champions; fallen arena
Archery: blacktail; in death
World War I: 11-11; conscript
Werewolves: wolvesville; the wolf among
Mars: deliver us mars; per aspera
Vikings: the banner saga 3; cultures
Espionage: i expect you to die; alpha protocol
Creature Collector: siralim ultimate; monster sanctuary
Co-op: mount your friends; unravel two
Local Multiplayer: crawl; hidden in plain sight
PvP: idol showdown; bapbap
Funny: turbo dismount; thank goodness
Cute: minami lane; a short hike
Story Rich: impostor factory; the red strings club
Difficult: will you snail; peaks of yore
Relaxing: whisper of the house; a monster's expedition
Mystery: the case of the golden idol; the painscreek killings
Female Protagonist: contrast; lorelai
Hand-drawn: pilgrims; milo and the magpies
Physics: heavenly bodies; world of goo
Cartoony: tinykin; cuphead x
Fast-Paced: anger foot; severed steel
Family Friendly: tinykin; unravel
Competitive: puyo puyotetris; lethal league blaze
eSports: esports godfather; guilty gear xrd rev
Retro: hrot; corn kidz 64
1980s: huntdown: overtime; retrowave
Remake: castle of illusion; pathologic 2
Dark Humor: kindergarten 2; this is the police
Villain Protagonist: overlord; party hard
Based On A Novel: dune: imperium; i have no mouth
Great Soundtrack: sayonara wild hearts; furi
Emotional: rakuen; finding paradise
Surreal: hylics 2; antichamber
Programming: exapunks; human resource machine
Lovecraftian: world of horror; call of the sea
Swordplay: en garde!; until you fall
Boomer Shooter: hedon bloodrite; nightmare reaper
Noir: genesis noir; backbone
Gothic: the house in fata morgana; risen
Grand Strategy: knights of honor; imperator'''
PICK={}
for l in P0.split('\n'):
    t,g=l.split(': ',1);PICK[t]=[x.strip() for x in g.split(';')]
REJECT="bad bitch blasters|haydee 2|haydee|kunkun defender|winion virus|vampire hunters|class of '09: the re-up|nukitashi 2|nicotine vs fulanwang|billionaire lovers|hitler is my crush|illusion carnival|catgirl|school days|ticy adventure club|gaming burnout treatment center|kandidatos|goooooooal!|durka simulator|knell of st. godhrkar|dungeon keeper 2|all-in-one sports vr|nazi zombies|the last of waifus|ann|bagel love story|the confession|bahamut2-dragon's bride|magical princess|drapline|slave|panelki|china: mao's legacy|the death game report|landfall archives|d1al-ogue|marfusha:sentinel girls|the witcher adventure game|horse magnifier: the full horse|there are no orcs|mole|the supper|eternal senia|narcissu 1st & 2nd|ginka|gym simulator 24|killdozer simulator|granny simulator|momotype|symphonic rain|screen cat|knock-knock|cookard|dub night live|portal 2 - the final hours|warota: i live next to the demon king's castle|cpm 2|apewar|hole|new retro arcade: neon|loading|bum simulator|hobo: tough life|rock simulator|a.v.a global".split('|')
PICK.update({'Pinball':['peggle extreme','roundguard','peggle nights'],'Pixel Graphics + Racing':['horsey game','victory heat rally'],'VR + Horror':['propagation vr','into the radius 2'],'VR + Racing':['distance','gp bikes'],'VR + Fighting':['the thrill of the fight','until you fall'],'Anime + Racing':['inertial drift','promise mascot agency']})
PICK.update({'Pinball':['peggle extreme','xenotilt'],'VR + Fighting':['swordsman vr','gorn 2'],'Anime + Racing':['buck up and drive','gensou skydrift'],'Pixel Graphics + Racing':['victory heat rally','golden lap'],'Animals':['webbed','equilinox'],'Aliens':['destroy all humans','unfortunate spacemen']})
