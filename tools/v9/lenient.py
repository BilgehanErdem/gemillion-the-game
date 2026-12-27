# Lenient layer (Dec 26): a game people can fairly argue fits is accepted, but never becomes one of the 12 common answers or a gem.
# RULE: theme -> [(all of these themes, none of these, min reviews, min % liked)]
import re
A=lambda *t,no=(),rev=0,pct=0:(set(t),set(no),rev,pct)
DARK=('Horror','Gore','Violent','Sexual Content','Mature','Nudity','Blood','Psychological Horror','Shooter','Zombies','Crime','War','Hentai','Memes','Dark Humor')
def any_(*ts,**k): return [A(t,**k) for t in ts]
RULE={
'Great Soundtrack':[A(rev=1500,pct=80)]+any_('Rhythm','Music'),
'Difficult':any_('Souls-like','Competitive','eSports','Roguelike','Bullet Hell','Precision Platformer','Metroidvania','Grand Strategy','RTS','Fighting','MOBA','Perma Death','Unforgiving','Survival','4X','Boomer Shooter','CRPG','Extraction Shooter','Battle Royale','Tactical','Sokoban','Chess'),
'Story Rich':any_('JRPG','RPG','Visual Novel','Detective','Choices Matter','Multiple Endings','Point & Click','Emotional','Walking Simulator','Narration','Cinematic','Lore-Rich','Interactive Fiction','Text-Based')+[A('Adventure',rev=2000),A('Action-Adventure',rev=1000),A('Horror',rev=5000)],
'Funny':any_('Memes','Party Game','Dark Humor','Parody','Satire','Comedy','Villain Protagonist')+[A('Physics','Multiplayer')],
'Relaxing':any_('Farming Sim','Cozy','Wholesome','Life Sim','Idler','Hidden Object','Decorating','Cleaning','Fishing','Job Simulator','City Builder','Walking Simulator','Trains','Solitaire','Match 3','Jigsaw','Building',no=('Horror','PvP','Shooter','War'))+[A('Casual',no=('Horror','PvP','Difficult','Shooter')),A('Puzzle',no=('Horror','Difficult')),A('Driving','Simulation'),A('Management',no=('Horror','War'))],
'Cute':any_('Wholesome','Cozy','Cats','Dogs','Creature Collector','Colorful','Cartoony','Family Friendly',no=('Horror','Gore','Sexual Content','War','Zombies','Violent')),
'Family Friendly':any_('Cute','Cartoony','Racing','Sports','City Builder','Farming Sim','Puzzle','Platformer','Casual','Party Game','Board Game','Card Game','Life Sim','Trains','Building','Sandbox','Music','Management',no=DARK),
'Exploration':any_('Open World','Metroidvania','Walking Simulator','Space Sim','Sandbox','Open World Survival Craft','Adventure','Dungeon Crawler','Survival','Underwater'),
'Fast-Paced':any_('Shooter','Racing','Bullet Hell','Hack and Slash','Fighting','Character Action Game','Arcade','Battle Royale','Action Roguelike','Parkour','Precision Platformer','Rhythm',"Beat 'em up",'Bullet Heaven','Spectacle fighter','eSports','Action'),
'Futuristic':any_('Sci-fi','Space','Cyberpunk','Mechs','Dystopian','Robots'),
'Retro':any_('Pixel Graphics','1980s',"1990's",'Old School','Arcade','Boomer Shooter')+[A('q:old')],
'Emotional':[A('Story Rich',rev=1000,pct=85),A('Drama')],
'Choices Matter':any_('Multiple Endings','CRPG','Choose Your Own Adventure','Political Sim','Visual Novel','Life Sim','Interactive Fiction'),
'Multiple Endings':any_('Choices Matter','Visual Novel','Choose Your Own Adventure')+[A('Psychological Horror',rev=500),A('Souls-like')],
'Surreal':any_('Psychedelic','Abstract','Psychological Horror','Lovecraftian','Experimental','Memes','Philosophical','Psychological'),
'Mystery':any_('Detective','Investigation','Psychological Horror','Point & Click','Hidden Object','Thriller','Conspiracy','Noir','Escape Room','Social Deduction'),
'Destruction':any_('Vehicular Combat','Mechs','Tanks')+[A('Physics','Sandbox'),A('Physics','Action')],
'Physics':[A('Destruction'),A('Funny','Sandbox'),A('Funny','Co-op',rev=1000),A('Vehicular Combat')],
'Character Customization':any_('MMORPG','CRPG','Looter Shooter','Open World Survival Craft','Life Sim','Fashion','Character Action Game','Souls-like','Action RPG'),
'Competitive':any_('PvP','eSports','Fighting','MOBA','Sports','RTS','Battle Royale','Racing','Chess'),
'eSports':[A('Competitive','PvP',rev=3000),A('Fighting','PvP',rev=1000),A('MOBA')],
'Massively Multiplayer':any_('MMORPG','Battle Royale')+[A('PvP',rev=20000),A('Co-op',rev=60000)],
'Loot':any_('Looter Shooter','Extraction Shooter','Dungeon Crawler','Action RPG','MMORPG','Battle Royale','Hack and Slash')+[A('RPG',rev=1000),A('Survival','Open World')],
'Moddable':[A('Sandbox',rev=5000),A('RPG',rev=20000),A('Simulation',rev=10000),A('Building',rev=5000),A('Strategy',rev=10000),A('Open World',rev=20000)],
'Cartoony':any_('Cute','Comic Book','Stylized','Hand-drawn','Colorful','Family Friendly'),
'Hand-drawn':any_('Comic Book')+[A('2D','Stylized'),A('Cartoony','2D')],
'Female Protagonist':any_('Character Customization','Otome'),
'Dark Humor':[A('Funny','Horror'),A('Funny','Gore'),A('Funny','Violent'),A('Funny','Crime'),A('Satire'),A('Dark Comedy'),A('Funny','Villain Protagonist'),A('Funny','Dystopian'),A('Funny','Shooter')],
'Memes':[A('Funny',rev=3000),A('Parody')],
'Jump Scare':any_('Survival Horror','Psychological Horror','Horror'),
'Side Scroller':any_('2D Platformer')+[A('Metroidvania','2D'),A('Platformer','2D'),A("Beat 'em up",'2D')],
'Open World':any_('Sandbox','Open World Survival Craft','MMORPG'),
'Action RPG':any_('Souls-like')+[A('RPG','Action'),A('RPG','Shooter'),A('RPG','Hack and Slash')],
'RPG':any_('Souls-like','Dungeon Crawler','MMORPG','Looter Shooter')+[A('Character Customization','Loot')],
'Fantasy':any_('Magic','Dragons','Mythology','Vampires','Dwarves','Demons','Werewolves','Dungeon Crawler','Dark Fantasy','JRPG','God Game'),
'Dark Fantasy':[A('Gothic','Fantasy'),A('Vampires','Fantasy'),A('Souls-like'),A('Demons','Fantasy'),A('Fantasy','Horror'),A('Fantasy','Gore')],
'Sci-fi':any_('Robots','Time Travel','Dystopian','Post-apocalyptic','Artificial Intelligence','Futuristic','Superhero'),
'Shooter':any_('Battle Royale','Extraction Shooter','Sniper','Boomer Shooter','Gun Customization'),
'War':any_('Military','Tanks','Naval Combat','Grand Strategy','RTS','4X'),
'Historical':any_('Rome','Western','World War II','Cold War','Alternate History','Samurai','Vikings','Pirates')+[A('Medieval',no=('Fantasy','Magic'))],
'Medieval':any_('Vikings')+[A('Swordplay','Fantasy'),A('Dragons','RPG')],
'Management':any_('City Builder','Colony Sim','Shop Keeper','Automation','Job Simulator','Farming Sim','Grand Strategy','Resource Management','Economy','Tycoon'),
'Building':any_('Base Building','City Builder','Open World Survival Craft','Automation','Colony Sim','Voxel','Decorating'),
'Base Building':any_('Open World Survival Craft','Automation','Colony Sim','City Builder','RTS')+[A('Survival','Building')],
'City Builder':any_('Colony Sim')+[A('Building','Management')],
'Colony Sim':[A('City Builder','Survival'),A('Base Building','Management')],
'Crafting':any_('Open World Survival Craft','Farming Sim')+[A('Survival','Building'),A('Survival','Open World'),A('Sandbox','Survival')],
'Survival':any_('Survival Horror','Open World Survival Craft','Colony Sim','Extraction Shooter','Battle Royale','Zombies')+[A('Horror',rev=300),A('Post-apocalyptic')],
'Open World Survival Craft':[A('Survival','Open World','Crafting'),A('Survival','Sandbox','Crafting')],
'Horror':any_('Survival Horror','Psychological Horror','Jump Scare','Lovecraftian')+[A('Zombies','Gore')],
'Survival Horror':[A('Survival','Horror')],
'Psychological Horror':[A('Horror','Psychological'),A('Horror','Mystery'),A('Horror','Story Rich'),A('Horror','Atmospheric')],
'Sandbox':any_('Open World Survival Craft','Automation','City Builder','Colony Sim','Voxel')+[A('Open World','Building'),A('Open World','Physics'),A('Open World','Crafting'),A('Physics','Building')],
'Stealth':any_('Assassins','Espionage','Heist','Immersive Sim','Ninja'),
'Swordplay':any_('Hack and Slash','Samurai','Souls-like','Ninja','Vikings')+[A('Medieval','Action'),A('Medieval','RPG'),A('Fantasy','Action RPG')],
'Magic':[A('Fantasy','RPG'),A('Fantasy','Roguelike'),A('Fantasy','Card Game'),A('Fantasy','MOBA'),A('Fantasy','Strategy')],
'Robots':any_('Mechs','Artificial Intelligence','Cyberpunk'),
'Detective':any_('Investigation')+[A('Crime','Mystery')],
'Crime':any_('Heist','Detective','Noir','Mafia','Hacking'),
'Driving':any_('Racing','Offroad','Vehicular Combat','Tanks','Motorbike','Automobile Sim')+[A('Open World','Crime'),A('Transportation')],
'Racing':any_('Automobile Sim','Motorbike','Vehicular Combat')+[A('Driving','Open World')],
'Sports':any_('Racing','Skateboarding','Fishing','Hunting','Motorbike'),
'Hack and Slash':any_('Souls-like','Character Action Game','Spectacle fighter','Musou')+[A('Action RPG',rev=300),A("Beat 'em up")],
"Beat 'em up":any_('Fighting','Musou','Spectacle fighter')+[A('Hack and Slash')],
'Fighting':any_("Beat 'em up",'Martial Arts','Boxing','Wrestling'),
'Souls-like':[A('Action RPG','Difficult'),A('Metroidvania','Difficult','Dark Fantasy')],
'Platformer':any_('Metroidvania','Parkour','3D Platformer','2D Platformer'),
'3D Platformer':[A('Platformer','3D')],
'Puzzle Platformer':[A('Puzzle','Platformer')],
'Precision Platformer':[A('Platformer','Difficult')],
'Metroidvania':[A('Platformer','Exploration','Action')],
'Dungeon Crawler':[A('Roguelike','RPG'),A('Hack and Slash','Loot'),A('Action RPG','Loot')],
'Roguelike':any_('Roguelite','Action Roguelike','Bullet Heaven'),
'Roguelike Deckbuilder':[A('Roguelike','Card Game')],
'Deckbuilding':any_('Card Game'),
'Bullet Hell':any_('Bullet Heaven')+[A('Roguelike','Shooter'),A("Shoot 'Em Up")],
'Bullet Heaven':[A('Bullet Hell','Roguelike')],
'Turn-Based Strategy':any_('Turn-Based Tactics','4X','Tactical RPG','Strategy RPG')+[A('Turn-Based','Strategy'),A('Turn-Based','Tactical')],
'Turn-Based':any_('Turn-Based Combat','Turn-Based Tactics','Turn-Based Strategy','JRPG','Card Battler','Chess','Board Game','Deckbuilding'),
'Grand Strategy':any_('4X')+[A('Strategy','Political Sim')],
'RTS':[A('Real-Time','Strategy'),A('Real Time Tactics'),A('Strategy','Base Building','War'),A('Real-Time with Pause','Strategy')],
'JRPG':[A('RPG','Anime')],
'Anime':any_('JRPG','Visual Novel'),
'Point & Click':any_('Hidden Object','Escape Room')+[A('Adventure','Puzzle','2D')],
'Visual Novel':any_('Dating Sim','Otome')+[A('Interactive Fiction')],
'Walking Simulator':[A('Exploration','Story Rich','Atmospheric',no=('RPG','Shooter','Strategy'))],
'Party Game':[A('Local Multiplayer','Funny'),A('Social Deduction'),A('Multiplayer','Funny','Casual')],
'Local Multiplayer':any_('Split Screen','Party Game')+[A('Fighting','PvP')],
'Split Screen':any_('Local Multiplayer'),
'Co-op':any_('MMORPG','MOBA','Massively Multiplayer','Hero Shooter','Party Game','Battle Royale','Team-Based','Online Co-Op','Local Co-Op')+[A('Multiplayer','Survival')],
'PvP':any_('MOBA','Battle Royale','eSports','Fighting','Hero Shooter','Extraction Shooter','Arena Shooter','MMORPG','Social Deduction','Team-Based')+[A('Multiplayer','Competitive'),A('Multiplayer','FPS'),A('Multiplayer','RTS')],
'Third-Person Shooter':[A('Shooter','Third Person')],
'FPS':[A('Shooter','First-Person')],
'Hero Shooter':[A('Shooter','Class-Based')],
'Extraction Shooter':[],
'Space':any_('Space Sim','Spaceships','Mars'),
'Aliens':[A('Space','Shooter'),A('Space','Strategy')],
'Flight':[A('Space Sim')],
'Animals':any_('Cats','Dogs','Horses','Birds','Dinosaurs','Fishing','Hunting','Creature Collector','Farming Sim'),
'Sailing':any_('Pirates','Naval Combat','Naval'),
'Naval Combat':[A('Sailing','Action'),A('Submarine','War'),A('Pirates','Action')],
'Pirates':[A('Sailing','Open World')],
'Underwater':any_('Submarine','Diving'),
'Gothic':any_('Vampires')+[A('Dark Fantasy','Souls-like'),A('Dark Fantasy','Horror')],
'Lovecraftian':[],
'Demons':[A('Dark Fantasy','Hack and Slash')],
'Mythology':any_('God Game')+[A('Gods')],
'Post-apocalyptic':[A('Zombies','Survival'),A('Zombies','Open World')],
'Dystopian':any_('Cyberpunk','Post-apocalyptic','Political'),
'Cyberpunk':[A('Futuristic','Dystopian')],
'Superhero':[],
'Comic Book':any_('Superhero'),
'Espionage':[A('Stealth','Military')],
'Assassins':[A('Stealth','Ninja')],
'Heist':[A('Stealth','Crime')],
'Hacking':any_('Programming'),
'Programming':[A('Automation','Puzzle'),A('Hacking')],
'Automation':[A('Factory Sim')],
'Shop Keeper':[A('Job Simulator','Management')],
'Job Simulator':any_('Cooking','Cleaning','Medical Sim','Shop Keeper','Trains')+[A('Transportation','Simulation'),A('Automobile Sim','Simulation')],
'Life Sim':[A('Farming Sim'),A('Social Sim')],
'Farming Sim':[A('Life Sim','Crafting')],
'Party Game ':[],
'Board Game':any_('Tabletop','Chess','Dice'),
'Trivia':[],
'Archery':[A('Medieval','Open World','RPG')],
'Hunting':[],
'Offroad':[A('Driving','Exploration')],
'Vehicular Combat':any_('Tanks')+[A('Racing','Combat Racing')],
'Voxel':[],
'Sniper':[A('Military','FPS')],
'Boomer Shooter':[A('FPS','Retro')],
'Escape Room':[A('Puzzle','Horror','First-Person')],
'Martial Arts':[A('Fighting'),A('Ninja')],
'Pixel Graphics':[A('Retro','2D')],
'Idler':any_('Clicker','Incremental'),
'Time Manipulation':any_('Time Travel'),
'Time Travel':any_('Time Manipulation'),
'Massively':[],
'Based On A Novel':[],
'Extraction':[],
}
RULE={k:v for k,v in RULE.items() if v}
# taken out of a prompt's common answers in deny.py, but still fine as an answer
SOFT='''Puzzle|half-life 2|hogwarts|star wars jedi|batman|tomb raider
Racing|grand theft auto|umamusume
City Builder|age of empires|factorio|rimworld|satisfactory
Metroidvania|star wars jedi
Platformer|brawlhalla|peak|tomb raider|rise of the tomb|shadow of the tomb|doom eternal
Stealth|r.e.p.o.|dead by daylight|schedule i|pubg
Cyberpunk|metal gear rising|atomic heart
Dinosaurs|apex legends
RPG|terraria|hollow knight|dota 2
Fantasy|brawlhalla|destiny 2
Anime|vrchat|palworld|smite|helltaker
Psychological Horror|lethal company|dead by daylight|ready or not
Visual Novel|helltaker|disco elysium|the wolf among
Point & Click|runescape
Action RPG|hollow knight
Walking Simulator|the long dark|outlast|soma
Crafting|team fortress 2|elden ring|dying light 2
Sports|thehunter|beat saber|fps chess|umamusume|need for speed|carx|forza|assetto corsa
VR|forza horizon 5
Survival Horror|vrchat x|left 4 dead 2|don't starve|dayz|project zomboid|subnautica
3D Platformer|portal|stumble guys|crab game
Bullet Hell|risk of rain
Life Sim|crusader kings
Dungeon Crawler|lethal company|slay the spire|cult of the lamb|muck
JRPG|monster hunter|south park|code vein|deltarune
War|ready or not|tom clancy's rainbow six siege
Detective|the witcher 3|outer wilds|persona 5
RTS|dota 2|crusader kings|hearts of iron|total war
Tower Defense|7 days to die|dota underlords|minion masters
Driving|half-life 2|schedule i
Cats|battleblock|inzoi
Board Game|keep talking|dota underlords|kards|marvel snap
Demons|phasmophobia|total war: warhammer
Automation|schedule i
Dystopian|rust|r.e.p.o.|unturned|borderlands|satisfactory|left 4 dead|lethal company|dayz|project zomboid|dying light|7 days to die|kenshi
Crime|batman|teardown|red dead online
Flight|dyson sphere|ftl|stellaris
Music|hotline miami|bastion|sekiro
Fighting|star wars jedi|batman|blade and sorcery|mordhau|rounds
Martial Arts|black myth
Cooking|black desert|pizza tower|the elder scrolls
Mining|muck|icarus|victoria 3
MMORPG|path of exile|vrchat|monster hunter|smite|idleon
Dogs|watch_dogs|call of duty: ghosts
Mechs|helldivers|generation zero|orion
Underwater|bioshock infinite|raft|monster hunter
Battle Royale|crab game|hunt: showdown|stumble guys|dark and darker|battlefield v
Escape Room|escape the backrooms|the escapists
Time Travel|superliminal|loop hero|last epoch
Vampires|terraria|total war: warhammer|baldur's gate 3
Animals|rust|elden ring|no man's sky|rimworld|hogwarts|the witcher 3|red dead redemption 2|black myth
Trains|metro|victoria 3|stormworks
Assassins|middle-earth
Superhero|south park
Heist|metal gear solid|persona 5|just cause|crime scene cleaner
MOBA|for honor|overwatch|paladins
Horses|stardew valley|rust
Submarine|abyssus
Social Deduction|x
Creature Collector|ark: |webfishing|spirit city
God Game|hades|smite|planet coaster
Hero Shooter|battlefield|call of duty|titanfall
Relaxing|thehunter|big walk
Mystery|town of salem|big walk
Family Friendly|brick rigs|banana|inzoi|totally accurate
Massively Multiplayer|monster hunter|path of exile
Loot|payday|unturned
Remake|dead space 2|dead space (2008)|black desert
Extraction Shooter|helldivers|far far west
Artificial Intelligence|x
Vehicular Combat|farlight|brick rigs
Political Sim|worldbox|disco elysium
Bullet Heaven|ball x pit|neon abyss
Colony Sim|cult of the lamb|northgard|manor lords|spore
Grand Strategy|against the storm|manor lords
Lovecraftian|dusk|secret world
Dragons|total war: warhammer
Magic|total war: warhammer
Football (Soccer)|football street
Robots|left 4 x
Shooter|x
'''
SOFTD={l.split('|')[0]:tuple(l.split('|')[1:]) for l in SOFT.strip().split('\n')}
