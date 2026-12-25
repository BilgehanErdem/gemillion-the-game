# Knowledge layer: what players would say, where Steam's own tags are silent. IMPLY: tag -> also these tags. SERIES: title pattern -> tags.
IMPLY={"Cyberpunk":["Dystopian","Sci-fi","Futuristic"],"Post-apocalyptic":["Dystopian"],"Space Sim":["Space","Sci-fi","Flight"],"Spaceships":["Space","Sci-fi"],"Mars":["Space","Sci-fi"],"Space":["Sci-fi"],"Aliens":["Sci-fi"],"Mechs":["Robots","Sci-fi"],
"Action RPG":["RPG"],"JRPG":["RPG"],"CRPG":["RPG"],"MMORPG":["RPG","Massively Multiplayer"],"Strategy RPG":["RPG"],"Tactical RPG":["RPG"],"Party-Based RPG":["RPG"],
"FPS":["Shooter"],"Third-Person Shooter":["Shooter"],"Top-Down Shooter":["Shooter"],"Hero Shooter":["Shooter","PvP"],"Looter Shooter":["Shooter","Loot"],"Arena Shooter":["Shooter"],"Boomer Shooter":["Shooter","FPS"],"Extraction Shooter":["Shooter"],"Battle Royale":["PvP"],"Shoot 'Em Up":["Shooter"],"On-Rails Shooter":["Shooter"],"Twin Stick Shooter":["Shooter"],
"Survival Horror":["Horror"],"2D Platformer":["Platformer","Side Scroller"],"3D Platformer":["Platformer"],"Precision Platformer":["Platformer","Difficult"],"Puzzle Platformer":["Platformer","Puzzle"],"Sokoban":["Puzzle"],"Match 3":["Puzzle"],"Falling Blocks":["Puzzle"],
"Racing":["Driving"],"Automobile Sim":["Driving"],"Offroad":["Driving"],"Motocross":["Racing","Motorbike","Driving"],"World War II":["War","Historical"],"World War I":["War","Historical"],"Tanks":["War"],"Wargame":["War"],"Rome":["Historical"],"Cold War":["Historical"],
"Dark Fantasy":["Fantasy"],"Dragons":["Fantasy"],"Magic":["Fantasy"],"Roguelite":["Roguelike"],"Action Roguelike":["Roguelike"],"Traditional Roguelike":["Roguelike"],"Roguelike Deckbuilder":["Roguelike","Deckbuilding","Card Game"],"Card Battler":["Card Game"],"Deckbuilding":["Card Game"],"Trading Card Game":["Card Game"],"Solitaire":["Card Game"],"Poker":["Card Game"],
"Football (Soccer)":["Sports"],"Football (American)":["Sports"],"Basketball":["Sports"],"Golf":["Sports"],"Mini Golf":["Golf","Sports"],"Boxing":["Sports"],"Hockey":["Sports"],"Baseball":["Sports"],"Tennis":["Sports"],"Skateboarding":["Sports"],"Snowboarding":["Sports","Snow"],"Skiing":["Sports","Snow"],"Billiards":["Sports"],"Bowling":["Sports"],"Wrestling":["Sports"],
"Farming":["Farming Sim"],"Agriculture":["Farming Sim"],"City Builder":["Building","Management"],"Base Building":["Building"],"Open World Survival Craft":["Survival","Crafting","Open World","Base Building"],"Colony Sim":["Management","Base Building"],"2D Fighter":["Fighting"],"3D Fighter":["Fighting"],
"Cats":["Animals"],"Dogs":["Animals"],"Horses":["Animals"],"Birds":["Animals"],"Foxes":["Animals"],"Capybaras":["Animals"],"Wolves":["Animals"],"Zoo":["Animals"],"Heist":["Crime"],"Investigation":["Detective"],"Incremental":["Idler"],"Tabletop":["Board Game"],"Chess":["Board Game"],"Superhero":["Comic Book"],"Submarine":["Underwater"],"Rhythm":["Music"],"Online Co-Op":["Co-op"],"Local Co-Op":["Co-op","Local Multiplayer"],"Split Screen":["Local Multiplayer"],"4X":["Turn-Based Strategy"],"Turn-Based Tactics":["Turn-Based Strategy","Turn-Based"],"Turn-Based Strategy":["Turn-Based"],"Turn-Based Combat":["Turn-Based"],"Naval":["Naval Combat"],"Sailing":[],"Psychological Horror":[],"Vampires":[],"Dark Comedy":["Dark Humor","Funny"],"Dark Humor":["Funny"],"Comedy":["Funny"],"Parody":["Funny"],"Memes":["Funny"],"Precision Platformer":["Platformer","Difficult"],"Souls-like":["Difficult"],"Bullet Heaven":["Roguelike"],"Cozy":["Relaxing"],"Wholesome":["Relaxing"],"Investigation ":[],"Old School":["Retro"],"1990's":["Retro"],"1980s":["Retro"],"Cartoon":["Cartoony"],"Diplomacy":[],"Fishing":[],"Psychedelic":["Surreal"],"Team-Based":["PvP"],"Emotional":[],"Shop Keeper":["Management"],"Sniper":["Shooter"],"Robots":[],"Futuristic":[],"Time Travel":[]}
S=r'''fallout|Post-apocalyptic,Dystopian,Robots,Open World,RPG,Sci-fi,Futuristic,Choices Matter,Alternate History,Moddable,Dark Humor
^fallout (3|4|76|new vegas|: new vegas)|FPS,Action RPG,Character Customization,Base Building
^fallout: new vegas|Western
^cyberpunk 2077|Cyberpunk,Dystopian,Open World,RPG,FPS,Sci-fi,Futuristic,Choices Matter,Driving,Robots,Hacking,Stealth,Character Customization,Crime,Story Rich,Action RPG,Multiple Endings
^half-life 2$|Dystopian,Robots,Zombies,Aliens,Post-apocalyptic,Physics,Story Rich,FPS,Sci-fi,Driving
^half-life|Aliens,Sci-fi,FPS,Shooter
^black mesa$|Aliens,Sci-fi,FPS,Shooter,Remake
^portal( 2)?$|Puzzle,Sci-fi,Robots,Dystopian,Artificial Intelligence,Funny,FPS,Dark Humor,Physics,Female Protagonist
^portal 2|Co-op,Split Screen,Level Editor
^bioshock|Dystopian,FPS,Shooter,Story Rich,Horror,Sci-fi,Alternate History,Steampunk
^bioshock(™|:| 2|® 2|$)|Underwater
^metro (2033|exodus|: last|last)|Post-apocalyptic,Dystopian,FPS,Shooter,Survival,Horror,Stealth,Sci-fi,Trains,Story Rich
s\.t\.a\.l\.k\.e\.r|Post-apocalyptic,Dystopian,FPS,Shooter,Survival,Horror,Open World,Sci-fi
^the last of us|Post-apocalyptic,Zombies,Survival,Horror,Stealth,Story Rich,Third-Person Shooter,Shooter,Dystopian,Emotional,Survival Horror,Crafting
^detroit: become|Dystopian,Robots,Futuristic,Choices Matter,Multiple Endings,Sci-fi,Detective,Story Rich,Artificial Intelligence,Emotional
^deus ex|Cyberpunk,Dystopian,FPS,RPG,Stealth,Hacking,Futuristic,Sci-fi,Choices Matter
^watch_dogs|Hacking,Open World,Crime,Third-Person Shooter,Shooter,Driving,Stealth
^watch_dogs.*legion|Dystopian,Futuristic
^(papers, please|we happy few|beholder|orwell|not for broadcast|little nightmares|inside$|mirror's edge|frostpunk|death stranding|horizon zero|horizon forbidden|wolfenstein|remember me|the outer worlds|ghostrunner|stray$|citizen sleeper|disco elysium|this war of mine|cloudpunk|ruiner|observer|signalis|system shock|dishonored|helldivers|warhammer 40,000|borderlands|rage 2|mad max|bulletstorm|lethal company|r\.e\.p\.o\.|satisfactory|atomic heart|scorn|soma$|homefront)|Dystopian
^helldivers|Aliens,Robots,Sci-fi,Space,Third-Person Shooter,Shooter,Co-op,Futuristic,Funny,War,Military
^frostpunk|Snow,City Builder,Post-apocalyptic,Survival,Steampunk,Management,Choices Matter
^death stranding|Post-apocalyptic,Open World,Sci-fi,Walking Simulator,Surreal
^horizon (zero|forbidden)|Robots,Post-apocalyptic,Open World,RPG,Female Protagonist,Dinosaurs,Archery,Action RPG,Sci-fi,Hunting,Futuristic
^wolfenstein|World War II,FPS,Shooter,Robots,Alternate History,War,Historical
^(borderlands|tiny tina)|Looter Shooter,Loot,FPS,Shooter,Co-op,Funny,RPG,Sci-fi,Split Screen,Open World,Cartoony
^mad max|Post-apocalyptic,Open World,Driving,Vehicular Combat
^dying light|Zombies,Parkour,Open World,Survival,Horror,Co-op,Crafting,Post-apocalyptic
^dead island|Zombies,Open World,Horror,Co-op,Survival,Crafting
^left 4 dead|Zombies,Co-op,FPS,Shooter,Horror,Survival,Post-apocalyptic,Moddable
^(project zomboid|7 days to die)|Zombies,Survival,Open World,Crafting,Base Building,Post-apocalyptic,Co-op,Sandbox
^dayz|Zombies,Survival,Open World,Post-apocalyptic,PvP,Shooter
^unturned|Zombies,Survival,Free,Open World,Sandbox,Crafting,Shooter,Voxel
^(call of duty|call of duty®)|FPS,Shooter,War,Military,PvP,Competitive,Sniper
^call of duty.*(black ops|world at war|infinite warfare|advanced warfare|ghosts|vanguard|wwii|zombies|cold war)|Zombies
^call of duty.*(world at war|wwii|vanguard)|World War II,Historical
^call of duty.*cold war|Cold War,Historical
^battlefield|FPS,Shooter,War,Military,PvP,Tanks,Destruction,Competitive,Sniper
^battlefield™? ?1$|World War I,Historical
^battlefield™? ?v|World War II,Historical
^(hell let loose|post scriptum|day of infamy|enlisted|company of heroes|hearts of iron|sniper elite|men of war|medal of honor|day of defeat|heroes & generals|red orchestra|rising storm 2?|steel division|panzer corps|unity of command)|World War II,War,Historical,Military
^(sniper elite|sniper ghost|sniper: ghost)|Sniper,Shooter,Stealth
^hearts of iron|Grand Strategy,Alternate History,Political Sim
^(europa universalis|crusader kings|victoria (ii|3)|imperator|stellaris)|Grand Strategy,Political Sim
^crusader kings|Medieval,Historical,RPG
^stellaris|Space,Sci-fi,Aliens,Robots,Futuristic,Spaceships
^sid meier.s civ|Turn-Based Strategy,Historical,War,City Builder,Alternate History,Turn-Based
^total war|War,RTS,Turn-Based Strategy,Historical
^total war: rome|Rome
^total war: warhammer|Fantasy,Magic,Dragons,Vampires,Demons
^(age of empires|age of mythology)|RTS,Historical,War,Medieval,Base Building
^age of mythology|Mythology,Fantasy
^(kingdom come|mount & blade|chivalry|mordhau|for honor|stronghold|manor lords|medieval dynasty|going medieval|bellwright)|Medieval,Swordplay,Historical
^(mount & blade|mordhau|chivalry)|Horses,PvP,Archery,War
^kingdom come|Horses,Archery,RPG,Open World,Stealth
^for honor|Vikings,Samurai,Fighting,PvP
^(assassin's creed)|Assassins,Parkour,Stealth,Historical,Open World,Action-Adventure
^assassin's creed.*(valhalla)|Vikings,Medieval,Mythology,RPG
^assassin's creed.*(black flag|rogue)|Pirates,Sailing,Naval Combat
^assassin's creed.*(odyssey|origins)|Mythology,Sailing,Horses,Archery,RPG,Naval Combat
^assassin's creed.*(shadows)|Samurai,Ninja,RPG
^assassin's creed.*unity|Co-op
^(ghost of tsushima)|Samurai,Open World,Swordplay,Historical,Horses,Stealth,Archery,Foxes,Ninja,Snow
^sekiro|Samurai,Ninja,Souls-like,Swordplay,Difficult,Stealth,Dark Fantasy,Mythology
^(nioh|rise of the ronin|like a dragon: ishin|katana zero|trek to yomi|shadow tactics)|Samurai,Swordplay
^(nioh|shadow tactics|mark of the ninja|cyber shadow|the messenger|ninja gaiden|naruto|aragami|shinobi)|Ninja
^(elden ring|dark souls)|Souls-like,Dragons,Magic,Dark Fantasy,Medieval,Swordplay,Difficult,Action RPG,RPG,Fantasy,Gothic,Co-op
^elden ring|Open World,Horses,Crafting
^(lies of p)|Robots,Souls-like,Dark Fantasy,Gothic,Difficult,Steampunk
^black myth|Mythology,Souls-like,Difficult,Action RPG,RPG,Fantasy,Animals
^monster hunter|Hunting,Dragons,Co-op,Dinosaurs,Action RPG,RPG,Fantasy,Loot,Crafting,Cats
^the elder scrolls|Open World,RPG,Fantasy,Magic,Dragons,Medieval,Character Customization,Action RPG
^the elder scrolls v|Archery,Horses,Moddable,Vampires,Werewolves,Snow,Stealth,Assassins,Hunting,Swordplay,Vikings,Choices Matter
^the witcher|RPG,Fantasy,Magic,Vampires,Werewolves,Based On A Novel,Choices Matter,Medieval,Story Rich,Swordplay,Action RPG,Dragons,Mythology,Dark Fantasy,Multiple Endings
^the witcher 3|Open World,Horses,Hunting,Trading Card Game,Detective
^baldur's gate|RPG,Fantasy,Magic,Dragons,Vampires,Choices Matter,CRPG
^baldur's gate 3|Turn-Based,Character Customization,Romance,Story Rich,Co-op,Turn-Based Strategy,Open World,Medieval,Split Screen,Demons,Multiple Endings,Dice
^divinity|RPG,Fantasy,Magic,Turn-Based,Co-op,Dragons,CRPG
^dragon's dogma|Dragons,Magic,RPG,Fantasy,Open World,Archery,Medieval,Hunting
^dragon age|Dragons,Magic,RPG,Fantasy,Choices Matter,Medieval
^(final fantasy|chrono trigger|persona|octopath|tales of|ni no kuni|metaphor|clair obscur|ys|dragon quest|shin megami|trails|the legend of heroes)|RPG,JRPG,Fantasy,Magic,Story Rich
^chrono trigger|Time Travel,Pixel Graphics
^(persona)|Anime,Turn-Based,Demons
^clair obscur|Turn-Based,Emotional,Great Soundtrack
^(god of war)|Mythology,Hack and Slash,Vikings,Action-Adventure,Story Rich,Snow,Dragons
^(hades)|Mythology,Roguelike,Action RPG,Hack and Slash,Demons,Dogs,God Game,Great Soundtrack
^valheim|Vikings,Survival,Co-op,Mythology,Open World,Building,Crafting,Sailing,Base Building,Dragons,Fishing,Hunting
^(northgard|bad north|the banner saga|expeditions: viking|hellblade|jotun|tribes of midgard)|Vikings,Mythology
^terraria|Sandbox,Mining,Crafting,Survival,Building,Pixel Graphics,Zombies,Vampires,Co-op,Fishing,Magic,Dragons,Exploration,Adventure,Demons,Aliens,Pirates,Side Scroller,Archery
^stardew valley|Farming Sim,Fishing,Mining,Life Sim,Relaxing,Cute,Animals,Pixel Graphics,Cooking,Co-op,Crafting,Romance,Horses,Cats,Dogs,Shop Keeper
^core keeper|Mining,Survival,Crafting,Co-op,Pixel Graphics,Farming Sim,Fishing,Cooking,Sandbox
^deep rock galactic|Mining,Dwarves,Co-op,FPS,Space,Aliens,Shooter,Funny,Loot
^(satisfactory|factorio|dyson sphere|shapez|mindustry|astroneer|planet crafter|captain of industry)|Automation,Base Building,Building,Mining,Sandbox
^(satisfactory|factorio|dyson|astroneer|the planet crafter)|Aliens,Space,Sci-fi,Crafting,Co-op,Robots
^(factorio|satisfactory|transport fever|railway empire|train sim|derail valley|railroads|mashinky|openttd|voxel tycoon|rolling line|sid meier's railroads|railgrade|train valley|tracks -|choo-choo)|Trains
^astroneer|Exploration,Cute
^no man's sky|Space,Spaceships,Exploration,Survival,Open World,Aliens,Robots,Base Building,Mining,Crafting,Co-op,Sci-fi,Sandbox,Animals
^(starfield|elite dangerous|everspace|star wars|mass effect|outer wilds|kerbal|x4|eve online|space engineers|rebel galaxy|chorus|star citizen|starsector|ftl|hardspace|among us|dead space|lethal company|observation|breathedge|deliver us|alien: isolation|aliens|star trek|sins of a solar|homeworld|spore|the outer worlds|halo|destiny 2|warframe|space haven|oxygen not included|heat signature|tin can|objects in space|starbound|prey$)|Space,Sci-fi
^(starfield|elite dangerous|everspace|x4|eve online|space engineers|ftl|outer wilds|kerbal|no man|star wars.*squadrons|starbound|space haven|hardspace|among us)|Spaceships
^mass effect|RPG,Aliens,Choices Matter,Story Rich,Third-Person Shooter,Shooter,Futuristic,Robots,Romance
^star wars|Aliens,Robots
^star wars.*(jedi|force unleashed|knights of|academy|battlefront|outcast)|Swordplay
^star wars jedi|Souls-like,Action-Adventure
^halo|Aliens,FPS,Shooter,PvP,Co-op,Futuristic,Competitive
^destiny 2|Aliens,FPS,Shooter,Loot,Looter Shooter,Free,Co-op,Robots,Magic,MMORPG,Massively Multiplayer
^warframe|Robots,Ninja,Free,Loot,Looter Shooter,Third-Person Shooter,Shooter,Co-op,Aliens
^(titanfall|armored core|mechwarrior|into the breach|daemon x|mecha break|war robots)|Mechs,Robots,Sci-fi
^titanfall|FPS,Shooter,Parkour,Futuristic,PvP
^apex legends|Battle Royale,Hero Shooter,FPS,Shooter,Free,PvP,Competitive,eSports,Robots,Sci-fi,Dinosaurs
^pubg|Battle Royale,Shooter,FPS,Third-Person Shooter,Free,PvP,Competitive,eSports,Sniper,Survival,Military
^(fall guys)|Battle Royale,Party Game,Funny,Cute,Platformer,PvP,Free,Competitive
^(overwatch|marvel rivals|paladins|team fortress 2|deadlock|valorant)|Hero Shooter,Shooter,PvP,Competitive,eSports,Free
^team fortress 2|FPS,Funny,Cartoony,Robots,Memes,Sniper
^(marvel rivals|marvel's|batman|lego® (marvel|batman|dc)|injustice|dc|suicide squad|spider-man|x-men|gotham knights|midnight suns|my hero|invincible|ultimate marvel|marvel)|Superhero,Comic Book
^batman|Open World,Stealth,Detective,Crime,Fighting,Beat 'em up
^marvel's spider|Open World,Story Rich,Parkour,Action-Adventure
^(counter-strike)|FPS,Shooter,PvP,Competitive,eSports,Sniper,Military
^counter-strike 2|Free
^tom clancy|Shooter,Military,Stealth,PvP
^tom clancy.*(siege)|FPS,Competitive,eSports,Destruction,Hero Shooter
^tom clancy.*(splinter)|Espionage,Stealth
^tom clancy.*(division)|Open World,Loot,Looter Shooter,RPG,Post-apocalyptic,Snow,Co-op,Third-Person Shooter
^(grand theft auto)|Open World,Crime,Driving,Third-Person Shooter,Shooter,Heist,Sandbox,Dark Humor,Motorbike,Funny
^(mafia|saints row|sleeping dogs|yakuza|like a dragon|payday|scarface|the godfather|l\.a\. noire|max payne|hotline miami|schedule i|drug dealer|thief sim)|Crime
^(mafia|saints row|sleeping dogs|l\.a\. noire)|Open World,Driving,Third-Person Shooter
^(payday|grand theft auto v|monaco|thief|teardown|crime boss|gta)|Heist
^teardown|Destruction,Voxel,Physics,Sandbox
^red dead|Western,Horses,Open World,Hunting,Third-Person Shooter,Shooter,Story Rich,Trains,Animals,Crime,Fishing,Historical,Emotional,Poker,Snow
^(hunt: showdown|call of juarez|desperados|hard west|evil west|west of dead|weird west|gunslinger)|Western,Shooter
^hunt: showdown|Hunting,Extraction Shooter,PvP,Horses,Horror,FPS
^(escape from tarkov|arc raiders|dark and darker|gray zone|the cycle|marauders|dungeonborne|level zero)|Extraction Shooter,PvP,Loot
^arc raiders|Robots,Third-Person Shooter,Shooter,Post-apocalyptic,Sci-fi,Futuristic,Dystopian,Co-op
^(hogwarts legacy|harry potter)|Magic,Open World,RPG,Based On A Novel,Fantasy,Dragons,Action RPG,Animals
^(middle-earth|the lord of the rings|lego® the lord|lego® the hobbit)|Based On A Novel,Fantasy,Swordplay,Magic,Dwarves
^(ark: survival|ark: ultimate|jurassic world|path of titans|the isle|parkasaurus|primal carnage|second extinction|prehistoric kingdom|exoprimal|carnivores|beasts of bermuda|dino crisis|turok)|Dinosaurs,Animals
^ark: survival|Survival,Open World,Crafting,Dragons,Base Building,Creature Collector,PvP,Co-op,Sandbox
^palworld|Creature Collector,Survival,Open World,Crafting,Base Building,Co-op,Automation,Shooter,Dragons,Animals,Cute
^(temtem|cassette beasts|coromon|monster sanctuary|nexomon|slime rancher|digimon|monster train)|Creature Collector
^slime rancher|Farming Sim,Cute,FPS,Aliens,Animals,Relaxing,Open World
^monster train|Trains,Card Game,Roguelike
^(planet zoo|zoo tycoon|planet coaster|rollercoaster|jurassic world evolution|parkitect|let's build a zoo|two point)|Management,Building
^two point (hospital)|Medical Sim,Funny
^(surgeon simulator|theme hospital|project hospital|trauma|bio prototype)|Medical Sim
^(plague inc|bio inc)|Medical Sim
^(goat simulator|untitled goose|stray$|maneater|ape out|donut county|rain world|tokyo jungle|spirit of the north|okami|endling|bear and|little kitty|wobbledogs|cattails|okami)|Animals
^(goat simulator)|Funny,Physics,Open World,Sandbox,Destruction
^untitled goose|Funny,Stealth,Birds,Villain Protagonist
^stray$|Cats,Robots,Cyberpunk,Dystopian,Post-apocalyptic
^subnautica|Underwater,Survival,Open World,Submarine,Crafting,Base Building,Exploration,Aliens,Fishing
^(raft|abzu|abzû|barotrauma|dave the diver|maneater|soma$|bioshock|sunless sea|endless ocean|under the waves|aquanox|iron lung|stranded deep|megaquarium|feeding frenzy)|Underwater
^raft|Sailing,Survival,Crafting,Co-op,Building,Open World
^(sea of thieves|skull and bones|blackwake|sid meier's pirates|risen 2|king of seas|port royale|tortuga|atlas$|one piece|monkey island|return to monkey|the secret of monkey)|Pirates
^sea of thieves|Sailing,Naval Combat,Open World,Co-op,PvP,Fishing,Funny
^(sailwind|windbound|ship simulator|dredge|ultimate admiral|world of warships|naval action|wind waker|bluewater)|Sailing
^(world of warships|blackwake|ultimate admiral|war thunder|cold waters|uboat|naval action|silent hunter|sea power|from the depths)|Naval Combat
^dredge|Fishing,Horror,Lovecraftian
^(uboat|cold waters|silent hunter|barotrauma|iron lung|subnautica)|Submarine
^(world of tanks|war thunder|squad$|arma|gunner, heat|sprocket|tank)|Tanks,War,Military
^(microsoft flight|war thunder|ace combat|dcs world|x-plane|ultrawings|project wingman|vtol vr|flight sim|aerofly|the falconeer)|Flight
^(forza|need for speed|f1|assetto|dirt|wreckfest|the crew|project cars|burnout|trackmania|grid|nascar|motogp|hot wheels|crash team|sonic.*racing|carx|beamng|euro truck|american truck|snowrunner|mudrunner|my summer car|art of rally|wrc|ride|rocket league|distance|redout|the long drive|jalopy|expeditions: a mud|crazy taxi)|Driving
^(forza horizon|need for speed|the crew|burnout paradise|test drive)|Racing,Open World
^(euro truck|american truck|snowrunner|mudrunner|car mechanic|powerwash|house flipper|farming simulator|cooking simulator|gas station|supermarket sim|tcg card shop|papers, please|police simulator|bus simulator|firefighting|flashing lights|job simulator|viscera|planet coaster|lawn mowing|hardspace|contraband police|internet cafe|train sim|drug dealer|barber|waste|crime scene cleaner|overcooked|plateup|ready or not$|pc building|taxi|fast food|schedule i)|Job Simulator
^(snowrunner|mudrunner|expeditions: a mud|spintires|heading out|beamng)|Offroad
^snowrunner|Snow
^(powerwash|house flipper|viscera|crime scene cleaner|serial cleaner|unpacking|a little to the left|garbage|cash cleaner|leaf blower)|Cleaning
^(house flipper|the sims|unpacking|hometopia|animal shelter|my dream setup|tiny glade)|Decorating
^the sims|Life Sim,Building,Character Customization,Sandbox,Relaxing,Management,Cooking
^(bully|persona|hogwarts)|Life Sim
^rocket league|Football (Soccer),Sports,Racing,PvP,Competitive,eSports,Free,Physics
^(ea sports fc|fifa|ea sports™ fc|efootball|football manager|pro evolution|captain tsubasa|rematch)|Football (Soccer),Sports
^(ea sports fc|ea sports™ fc|efootball|fifa|nba|rematch|madden|wwe|ufc)|Competitive,PvP,Local Multiplayer
^nba|Basketball,Sports
^(madden|axis football|retro bowl|blood bowl)|Football (American),Sports
^wwe|Wrestling,Fighting,Sports
^(tekken|street fighter|mortal kombat|guilty gear|dragon ball|brawlhalla|multiversus|skullgirls|injustice|soulcalibur|the king of fighters|naruto|granblue fantasy versus|melty blood|blazblue|dead or alive|nickelodeon all|rivals of aether|sifu|for honor|undisputed)|Fighting,PvP,Competitive,Local Multiplayer,Martial Arts
^(sifu|yakuza|sleeping dogs|absolver|street fighter|tekken|mortal kombat|shaolin)|Martial Arts
^mortal kombat|Ninja,Dark Fantasy
^(dragon ball|naruto|one piece|jujutsu|demon slayer|attack on titan|a.o.t|my hero|sword art|bleach|genshin|persona|doki doki|nier|code vein|scarlet nexus|danganronpa|guilty gear|zenless|wuthering|tower of fantasy|honkai|nekopara|granblue|tales of|blue archive|umamusume)|Anime
^a\.o\.t|Based On A Novel
^nier|Robots,Post-apocalyptic,RPG,Action RPG,Hack and Slash,Great Soundtrack,Emotional,Multiple Endings,Female Protagonist,Futuristic,Dystopian,Artificial Intelligence
^nier replicant|Remake
^(devil may cry|bayonetta|metal gear rising|doom|diablo|ultrakill|dante|agony|metal: hellsinger|dusk$|devil daggers|cuphead|the binding of isaac|darksiders|succubus|helltaker|hell is us)|Demons
^doom|FPS,Shooter,Boomer Shooter,Fast-Paced,Great Soundtrack,Sci-fi
^doom eternal|Platformer
^(diablo|path of exile|torchlight|grim dawn|last epoch|titan quest)|Action RPG,RPG,Hack and Slash,Loot,Dungeon Crawler,Fantasy,Magic,Dark Fantasy
^(path of exile)|Free
^metal gear|Stealth,Military,Espionage
^metal gear rising|Robots,Swordplay,Hack and Slash,Ninja,Cyberpunk
^(hitman|dishonored|assassin|mark of the ninja|thief|styx|alekhin|death to spies|deathloop|no one lives)|Stealth,Assassins
^hitman|Villain Protagonist,Funny,Sandbox
^(dishonored)|Steampunk,Magic,FPS,Immersive Sim
^(resident evil)|Horror,Zombies,Survival Horror,Survival,Jump Scare
^resident evil (2|3|4)$|Remake
^resident evil village|Werewolves,Vampires,Gothic,FPS,Snow
^resident evil 7|FPS
^(silent hill 2|dead space|system shock|the last of us™ part i|crash bandicoot|spyro|final fantasy vii r|mafia: definitive|destroy all humans|resident evil 4|tony hawk's™ pro skater™ 1|black mesa|persona 3 reload|pathologic 2|yakuza kiwami|the stanley parable: ultra|like a dragon: kiwami|the elder scrolls iv: oblivion rem|metal gear solid δ|shadow of the colossus|demon's souls|ffvii|age of empires ii: def)|Remake
^(five nights at freddy|fnaf|bendy|poppy playtime|hello neighbor|outlast|amnesia|phasmophobia|lethal company|slender|granny|r\.e\.p\.o|choo-choo|mouthwashing|dark deception|garten of|the mortuary|fears to fathom|devour|dead by daylight|until dawn|alien: isolation|layers of fear|content warning|baldi|iron lung|visage|madison|cry of fear)|Horror,Jump Scare
^(five nights|freddy|jr's|poppy playtime|garten)|Robots,Point & Click
^poppy playtime|Puzzle
^(dead by daylight|friday the 13th|evil dead|propnight|texas chain|killer klowns|video horror)|Horror,PvP,Villain Protagonist,Survival
^phasmophobia|Co-op,Detective,VR
^(lethal company|r\.e\.p\.o|content warning)|Co-op,Funny,Loot,Memes,Physics
^peak$|Co-op,Funny,Physics,Survival,Snow
^among us|Social Deduction,Party Game,Funny,PvP,Memes,Detective,Villain Protagonist,Family Friendly
^(goose goose|project winter|deceit|town of salem|first class trouble|dread hunters|unfortunate spacemen|west hunt|secret neighbor|lockdown protocol|feign|liar's bar|mage arena)|Social Deduction
^hollow knight|Metroidvania,Platformer,2D Platformer,Difficult,Hand-drawn,Souls-like,Great Soundtrack,Side Scroller,Dark Fantasy,Cute
^hollow knight: silk|Female Protagonist
^(ori and)|Metroidvania,Platformer,Hand-drawn,Emotional,Great Soundtrack,Side Scroller,Cute
^(celeste|super meat boy|getting over it|jump king|only up|i wanna|the end is nigh|geometry dash|n\+\+|bloodstained|cuphead|pogostuck|a difficult game)|Difficult
^(celeste|super meat boy|jump king|geometry dash|the end is nigh|n\+\+)|Precision Platformer,Platformer
^celeste|Snow,Emotional,Great Soundtrack,Pixel Graphics,Female Protagonist
^geometry dash|Music,Rhythm,Level Editor,Great Soundtrack
^cuphead|Hand-drawn,Co-op,Cartoony,Boss Rush,Platformer,Retro,Shooter,Side Scroller,Great Soundtrack
^undertale|Pixel Graphics,RPG,Funny,Story Rich,Great Soundtrack,Multiple Endings,Choices Matter,Emotional,Retro,Bullet Hell,Dogs,Turn-Based
^deltarune|Pixel Graphics,RPG,Funny,Story Rich,Great Soundtrack,Emotional,Retro,Turn-Based,Bullet Hell
^(minecraft|vintage story|trove|creativerse|cube world|portal knights|hytale|dragon quest builders|lego® worlds|eco$|colony survival)|Voxel,Building,Sandbox,Crafting
^(lego)|Family Friendly,Co-op,Split Screen,Local Multiplayer,Funny,Action-Adventure
^(garry's mod)|Sandbox,Funny,Physics,Moddable,Memes,Building,Co-op
^(the elder scrolls v|garry's|rimworld|cities: skylines$|mount & blade|terraria|half-life|the binding|slay the spire|stellaris|crusader|hearts of iron|don't starve|factorio|project zomboid|left 4|assetto|beamng|euro truck|ravenfield|skyrim|arma|people playground|blade and sorcery|stardew valley)|Moddable
^(blade and sorcery|superhot vr|beat saber|boneworks|bonelab|half-life: alyx|job simulator|pavlov|gorilla tag|vrchat|hot dogs|arizona sunshine|the walking dead: saints|gorn|pistol whip|into the radius|skyrim vr|fallout 4 vr|walkabout|i expect you|moss|vtol|onward|zero caliber)|VR
^blade and sorcery|Swordplay,Medieval,Magic,Physics,Fighting,Sandbox,Archery
^beat saber|Music,Rhythm,Swordplay
^(superhot|max payne|katana zero|my friend pedro|f\.e\.a\.r|braid|quantum break|control$)|Bullet Time
^superhot|Time Manipulation,FPS,Shooter
^(life is strange)|Time Travel,Choices Matter,Story Rich,Emotional,Female Protagonist,Multiple Endings,Time Manipulation
^(braid|quantum break|the forgotten city|twelve minutes|outer wilds|deathloop|singularity|titanfall 2|the messenger|day of the tentacle|steins;gate|prince of persia|timesplitters|cyan|superliminal|dishonored 2|the sexy brutale|loop hero|minit|a hat in time)|Time Travel,Time Manipulation
^(rust$|the forest|sons of the forest|grounded|green hell|the long dark|don't starve|conan exiles|enshrouded|v rising|once human|stranded deep|abiotic|icarus|scum|nightingale|return to moria|soulmask|the infected|muck|voices of the void)|Survival,Crafting,Base Building
^(rust$)|PvP,Shooter,Open World,Horses,Robots,Post-apocalyptic
^(the forest|sons of the forest|grounded|green hell|conan|enshrouded|icarus|the long dark|scum|once human)|Open World
^(the forest|sons of the forest)|Horror,Co-op,Hunting,Snow,Caves
^(the long dark)|Snow,Hunting,Post-apocalyptic,Difficult
^grounded|Co-op,Animals,Building
^v rising|Vampires,Gothic,Co-op,PvP,Open World,Villain Protagonist
^(vampire survivors|vampyr|vampire: the|castlevania|bloodrayne|boneraiser|code vein|bloodstained|redfall|v rising)|Vampires,Gothic
^vampire survivors|Bullet Heaven,Bullet Hell,Roguelike,Pixel Graphics
^(cult of the lamb)|Villain Protagonist,Cute,Animals,Roguelike,Management,Base Building,Dark Humor,Demons,God Game
^(black & white|from dust|godus|the universim|populous|worldbox|spore|cult of|reus|doodle god|kingdom under|dungeon keeper|dungeons 3|dungeons 4|war for the overworld|evil genius|overlord|destroy all humans|plague inc|carrion|manhunt|postal|party hard)|Villain Protagonist
^(black & white|from dust|godus|the universim|populous|worldbox|reus|doodle god|universe sandbox|smite|spore)|God Game
^(smite|dota 2|league|heroes of|battlerite|predecessor|paragon|eternal return|pokemon unite|deadlock|awesomenauts)|MOBA
^(smite|dota 2)|Mythology,Free,Competitive,eSports,PvP,Magic
^(slay the spire|balatro|inscryption|hearthstone|magic: the|gwent|yu-gi-oh|monster train|griftlands|cobalt core|wildfrost|marvel snap|shadowverse|tcg card shop|legends of runeterra)|Card Game
^balatro|Poker,Roguelike,Deckbuilding,Relaxing
^inscryption|Horror,Roguelike,Deckbuilding,Mystery,Escape Room,Story Rich
^(slay the spire|monster train|griftlands|cobalt core|wildfrost)|Roguelike,Deckbuilding,Turn-Based
^(yu-gi-oh|magic: the|gwent|shadowverse|marvel snap|legends of rune)|Trading Card Game,PvP
^(plants vs|bloons td|kingdom rush|orcs must die|defense grid|they are billions|dungeon defenders|element td|gemcraft|sanctum|arknights|creeper world|tower defense sim|rogue tower|dungeon warfare|mindustry|emberward)|Tower Defense
^plants vs|Zombies,Funny,Cute,Family Friendly,Cartoony
^bloons td|Animals,Co-op,Funny,Cartoony
^they are billions|Zombies,RTS,Steampunk,Base Building,Survival
^(it takes two)|Co-op,Split Screen,Platformer,Family Friendly,Emotional,Story Rich,Puzzle
^(a way out|split fiction|overcooked|castle crashers|gang beasts|human: fall flat|stick fight|ultimate chicken|moving out|keep talking|unravel|cuphead|lovers in a dangerous|duck game|party animals|pico park|the jackbox|rounds$|spelunky|tricky towers|heave ho|boomerang fu|towerfall|worms|screencheat|crawl$|enter the gungeon|broforce|nidhogg|speedrunners|golf with|golf it)|Local Multiplayer,Co-op
^(a way out|split fiction|screencheat|rocket league|wreckfest|gears|halo|borderlands|resident evil 5|resident evil 6|divinity: original sin|portal 2|star wars.*battlefront|trials|baldur's gate 3|unrailed|lovers in)|Split Screen
^(gang beasts|human: fall flat|stick fight|party animals|pummel party|the jackbox|golf with|golf it|fall guys|ultimate chicken|rounds$|move or die|duck game|mount your friends|pico park|crab game|keep talking|goose goose|gartic|tricky towers|worms)|Party Game,Funny
^(human: fall flat|gang beasts|party animals|goat|besiege|poly bridge|people playground|beamng|totally accurate|besiege|heavenly bodies|octodad|i am bread|angry birds|kerbal|surgeon|crayon|world of goo|turbo dismount|noita|happy wheels|mount your|getting over)|Physics
^(totally accurate battle)|Funny,War,Sandbox,RTS,Medieval,Vikings,Pirates,Samurai,Ninja,Zombies,Western
^(overcooked|cooking|plateup|cook, serve|diner|good pizza|dave the diver|chef|cuisineer|galaxy burger|fast food|pizza|papa's|bakery|recipe|venba|hell's kitchen|kebab|ramen)|Cooking
^(dave the diver)|Fishing,Relaxing,Management,Underwater,Funny,Pixel Graphics
^(moonlighter|recettear|potion craft|potionomics|tcg card|supermarket|shop titans|gas station|winkeltje|dave the diver|old market|retail|trader life|grocery|the shopkeeper|coffee talk|travellers rest|traveller's rest)|Shop Keeper
^(the stanley parable)|Funny,Walking Simulator,Multiple Endings,Choices Matter,Dark Humor,Surreal
^(firewatch|what remains|gone home|dear esther|the vanishing of|everybody's gone|the beginner|edith|layers of fear|tacoma|virginia|still wakes|life is strange)|Walking Simulator,Story Rich
^firewatch|Mystery,Emotional
^what remains|Emotional,Mystery
^(to the moon|spiritfarer|gris|omori|brothers|that dragon|before your eyes|finding paradise|the walking dead|valiant hearts|ori and|rime|a plague tale|goodbye volcano|clannad|impostor factory|lost words|sea of solitude|hellblade)|Emotional
^valiant hearts|World War I,War,Historical,Dogs
^(the walking dead)|Zombies,Choices Matter,Story Rich,Horror,Post-apocalyptic,Comic Book
^(the wolf among)|Werewolves,Detective,Choices Matter,Story Rich,Crime
^a plague tale|Medieval,Stealth,Historical,Story Rich,Horror
^disco elysium|Detective,RPG,Choices Matter,Story Rich,Crime,Funny,Political Sim,CRPG,Mystery
^(return of the obra|the case of the golden|her story|l\.a\. noire|sherlock|ace attorney|phoenix wright|danganronpa|shadows of doubt|paradise killer|the wolf among|duck detective|the roottrees|contradiction|telling lies|immortality|frog detective|agatha|hercule|the vanishing|the forgotten city|strange horticulture|ai: the somnium|outer wilds|chants of|unheard)|Mystery,Detective
^(her story|telling lies|immortality|contradiction|not for broadcast|late shift|erica|the bunker|night trap|wing commander|phantasmagoria|five dates|at dead of night|dome-king|yarimono)|FMV
^return of the obra|Pirates,Sailing
^(frostpunk|cities: skylines|simcity|anno|banished|tropico|surviving mars|against the storm|timberborn|manor lords|islanders|dorfromantik|the settlers|caesar|pharaoh|farthest|workers & resources|foundation|kingdoms and castles|townscaper)|City Builder,Building
^surviving mars|Mars,Space,Sci-fi,Colony Sim
^(per aspera|the martian|occupy mars|deliver us mars|red faction|doom|terraforming mars|space engineers|memories of mars|farlanders|mars horizon)|Mars
^timberborn|Animals,Dystopian,Post-apocalyptic
^tropico|Political Sim,Funny,Dictator
^(democracy|suzerain|papers, please|the political|tropico|frostpunk 2|political|yes, your|this is the president|government simulator)|Political Sim
^(rimworld|oxygen not|dwarf fortress|going medieval|prison architect|frostpunk|against the|space haven|surviving|planetbase|amazing cultivation|clanfolk|songs of syx|kenshi|norland)|Colony Sim,Management
^rimworld|Sci-fi,Space,Base Building,Survival,Dark Humor,Sandbox,Animals
^dwarf fortress|Dwarves,Mining,Fantasy
^(return to moria|the lord of the rings: return|dwarf|the dwarves|gimli|hammerting|craft the world)|Dwarves,Mining
^(plague inc)|Villain Protagonist
^(football manager|motorsport manager|game dev tycoon|two point|prison arch|planet|rollercoaster|big ambitions|software inc|mad games|farm)|Management
^(hacknet|uplink|hackmud|grey hack|bitburner|midnight protocol|quadrilateral|nite team|watch_dogs|shenzhen|tis-100)|Hacking
^(human resource machine|7 billion|shenzhen|tis-100|exapunks|opus magnum|the farmer was|bitburner|while true|autonauts|screeps|turing complete|last call bbs|else heart|colobot)|Programming
^(the typing of|epistory|textorcist|nanotale|typing|zty|glyphica|cook, serve|outshine|keyboard)|Typing
^(slime rancher|animal crossing|spiritfarer|a short hike|unpacking|townscaper|dorfromantik|islanders|tiny glade|powerwash|euro truck|abzu|abzû|flower|journey$|mini metro|coffee talk|a little to the left|stardew|euro|webfishing|fishing planet|my time at)|Relaxing
^(webfishing|fishing planet|russian fishing|call of the wild: the angler|the angler|ultimate fishing|dredge|dave the diver|fishing sim|euro fishing|moonglow|luna's fishing|cat goes fishing)|Fishing
^(thehunter|hunting simulator|way of the hunter|cabela|hunter: call|deer hunter|carnivores)|Hunting,Animals,Sniper
^(tony hawk|skate|session|skater xl|olliolli|olli)|Skateboarding,Sports
^(steep|ssx|shredders|lonely mountains: snow|snow$|the ramp)|Snow
^riders republic|Snow,Sports,Open World
^(sid meier's pirates)|Open World
^(crypt of the|a dance of|osu|hi-fi rush|thumper|muse dash|djmax|rhythm doctor|metal: hell|bpm:|friday night|rocksmith|audiosurf|just shapes|beat hazard|fuser|trombone|clone hero|sayonara|spin rhythm|everhood|patapon)|Music,Rhythm
^hi-fi rush|Robots,Funny,Hack and Slash,Cartoony,Fast-Paced
^(journey$|gris|nier|hotline|katana zero|transistor|bastion|hades|celeste|persona|risk of rain|furi|cuphead|skyrim|sayonara|ultrakill|deltarune|undertale|cyberpunk)|Great Soundtrack
^(hotline miami)|Top-Down Shooter,Shooter,1980s,Pixel Graphics,Fast-Paced,Difficult
^(risk of rain)|Roguelike,Aliens,Co-op,Robots,Loot,Sci-fi,Shooter,Third-Person Shooter
^(enter the gungeon|nuclear throne|gunfire reborn|dead cells|spelunky|rogue legacy|noita|don't starve|darkest dungeon|ftl|crypt|the binding|returnal|deep rock galactic: surv|slay|balatro|roboquest|brotato|megabonk|halls of torment|20 minutes|curse of the dead|wizard of legend|skul|cult of|across the obelisk|dome keeper)|Roguelike
^(brotato|megabonk|halls of torment|20 minutes|deep rock galactic: surv|death must|soulstone surv|army of ruin|spirit hunters|yet another zombie)|Bullet Heaven
^darkest dungeon|Lovecraftian,Turn-Based,Dungeon Crawler,Gothic,Dark Fantasy,Difficult
^(call of cthulhu|the sinking city|sunless|sundered|amnesia|dredge|bloodborne|conarium|world of horror|sucker for love|stirring abyss|darkness rises|the shore|eldritch)|Lovecraftian
^(warhammer 40)|Sci-fi,War,Futuristic,Space,Demons,Robots
^warhammer.*vermintide|Fantasy,Co-op,Swordplay
^warhammer 40.*(darktide|space marine)|Co-op,Shooter
^(dune)|Based On A Novel,Sci-fi,Space
^(call of cthulhu|the lord of|metro|s\.t\.a|i have no mouth|parasite eve|the invincible|roadside|the pillars of|sherlock|tom clancy|agatha|alice|american mcgee|discworld|warhammer: h|game of thrones|a game of thrones|the expanse|starship troopers|enders|frankenstein|80 days|the great gats|war of the worlds)|Based On A Novel
^(vrchat|gorilla|roblox|second life|zenith|rec room|black desert|new world|final fantasy xiv|the elder scrolls online|guild wars|runescape|old school|lost ark|albion|eve online|star trek online|dc universe|phantasy|throne and|warframe|destiny|neverwinter|maplestory|once human|sea of th|foxhole|planetside|rust$)|Massively Multiplayer
^(vrchat)|Free,Funny,Memes,Character Customization,VR
^(black desert|new world|final fantasy xiv|the elder scrolls online|guild wars|runescape|old school runescape|lost ark|albion|star trek online|dc universe|phantasy star|throne and|neverwinter|maplestory|blade & soul|aion|lineage|the lord of the rings online|tera|eve online|star wars.*old republic|dungeons & dragons online)|MMORPG,RPG
^(chess|tabletop|catan|carcassonne|ticket to|terraforming|wingspan|root$|gloomhaven|risk: global|monopoly|dokapon|scythe|talisman|dice throne|uno|for the king|armello|100% orange|clue|scrabble|othello|pummel)|Board Game
^(scrabble|bookworm|letter quest|baba is|word|cryptmaster|bonnie's|wordle|typeshift|supertext)|Word Game
^(jeopardy|the jackbox|who wants to|trivia|you don't know|quiz|trivial pursuit|knowledge is|geoguessr|half-life trivia|wheel of)|Trivia
^(kerbal|universe sandbox|geoguessr|the farmer was|plague|turing|while true|human resource|assassin's creed.*discovery|duolingo|space engine|learn|rocksmith|poly bridge|valiant|euro truck|big pharma)|Education
^(bully|postal|south park|goat|the stanley|saints row|untitled goose|high on life|borderlands|trover|what the golf|thank goodness|jazzpunk|the escapists|surgeon|conker|worms|sam & max|the secret of monkey|grim fandango|deponia|rick and morty|psychonauts|accounting|octodad|i am fish|west of loathing|undertale|portal)|Funny
^(south park)|RPG,Dark Humor,Superhero,Comic Book,Turn-Based,Snow
^(high on life)|Aliens,FPS,Shooter,Sci-fi,Dark Humor,Space
^grim fandango|Noir,Detective,Point & Click,Remake
^(l\.a\. noire|max payne|the wolf among|blacksad|this is the police|disco|backbone|chicken police|hard west|genesis noir|mafia|sin city|tails noir|nobody wants|heavy rain|batman: the telltale|calvino)|Noir
^heavy rain|Detective,Mystery,Choices Matter,Multiple Endings,Crime,Emotional
^(escape simulator|the room|escape academy|we were here|escape first|escape room|rusty lake|cube escape|zero escape|999|palindrome|the escapists|mad experiments|house of da)|Escape Room,Puzzle
^we were here|Co-op
^(the escapists|prison)|Crime
^(besiege|scrap mechanic|trailmakers|stormworks|poly bridge|kerbal|space engineers|from the depths|main assembly|crossout|bad piggies|robocraft|instruments of)|Building,Physics
^(scrap mechanic|trailmakers|main assembly|robocraft|crossout)|Robots,Sandbox
^(crossout|twisted|gas guzzlers|wreckfest|rage|carmageddon|robocraft|war thunder|world of tanks|vigilante|flatout|fuel|gaslands|brutal legend|road redemption|mad max|sprocket|hot wheels|death rally|cryofall|foxhole|dark future)|Vehicular Combat
^(just cause|red faction|battlefield|teardown|besiege|goat|saints row|instruments|broforce|control$|noita|wreckfest|the finals|brick rigs|megaton|mercenaries|smash|house party|angry|disassembly|hulk|fuel|beamng|people play|totally acc|earth defense|abriss|paint the town)|Destruction
^just cause|Open World,Shooter,Third-Person Shooter,Driving,Flight,Parkour
^the finals|FPS,Shooter,Free,PvP,Competitive
^(mirror's edge|dying light|ghostrunner|assassin's|titanfall|karlson|neon white|prince of persia|severed steel|vector|hot lava|stride|sunset overdrive|brink|clustertruck|a story about|parkour|deadcore|bright memory|seum|rooftops|getting up|warframe|only up|infamous|cyberpunk|jet set|bomb rush)|Parkour
^mirror's edge|FPS,Female Protagonist,Dystopian,Futuristic
^(tomb raider|rise of the tomb|shadow of the tomb|control$|hellblade|mirror's|bayonetta|life is|portal|alien: isolation|a hat in time|horizon|a plague|gris|celeste|celeste|remember me|syberia|senua|beyond: two|the last of us|hellblade|transistor|child of light|kena|signalis|little nightmares|stellar blade|heavenly|lollipop|neon white|sable|night in|tchia|gravity|eastward|recore|never alone|beyond good|haven|indika|metroid|kill la|bloodstained|iconoclasts|atelier|nikke|okami|coraline|wednesday|hogwarts)|Female Protagonist
^(tomb raider|rise of the tomb|shadow of the tomb)|Archery,Exploration,Action-Adventure,Puzzle,Third-Person Shooter,Platformer
^(uncharted)|Pirates,Action-Adventure,Third-Person Shooter,Shooter,Exploration,Platformer,Puzzle
^(control$|alan wake|remedy|quantum)|Third-Person Shooter,Shooter,Surreal
^alan wake|Horror,Detective,Mystery
^(far cry)|FPS,Shooter,Open World,Stealth,Hunting,Archery,Animals,Co-op
^far cry new dawn|Post-apocalyptic
^far cry® ?primal|Animals,Historical
^(star wars battlefront|star wars™ battlefront)|Shooter,PvP,War,Space,Spaceships
^(xcom|phoenix point|aliens|alien|prey|natural selection|earth defense|duck season|the bureau|destroy all|greedfall|spore|oddworld|xeno|deep rock|dead space|gears|crysis|ufo|kerbal|back 4|stasis|terra invicta|generation zero|metro)|Sci-fi
^(xcom|aliens|alien|prey$|natural selection|earth defense|the bureau|destroy all|spore|oddworld|dead space|crysis|ufo|terra invicta|duke nukem|grabbed by|resistance|gears|killing floor|no man|abiotic)|Aliens
^xcom|Turn-Based Strategy,Turn-Based,Base Building,Difficult,Character Customization,Futuristic
^generation zero|Robots,Open World,1980s
^(crysis)|FPS,Shooter,Futuristic
^dead space|Horror,Survival Horror,Third-Person Shooter,Shooter,Space
^alien: isolation|Stealth,Survival Horror,Spaceships,Based on
^(killing floor)|Zombies,FPS,Co-op,Shooter,Horror
^(machinarium|robo recall|roboquest|the talos|portal|primordia|generation zero|stray|soma|haydee|9 years|autonauts|screamer|detroit|system shock|observation|event\[0\]|nine sols|mega man|megaman|binary dom|atomic heart|lego mind|tacoma|i, robot|ultrakill|overload|astro|sonic)|Robots
^(the talos|soma|system shock|observation|event\[0\]|detroit|portal|turing test|2064|nier|ai dungeon|the red strings|signalis|citizen sleeper|horizon zero)|Artificial Intelligence
^(mega man|megaman)|Platformer,Difficult,Retro,Shooter
^sonic|Platformer,Fast-Paced,Animals,Side Scroller,Family Friendly
^(crash bandicoot|spyro|a hat in time|yooka|psychonauts|rayman|super lucky|banjo|kao|ty the|penny's|demon turf|pseudoregalia|astro|sackboy|billy hatcher|spongebob)|Platformer,3D Platformer
^spyro|Dragons
^rayman|Hand-drawn,Co-op,Family Friendly,Cartoony
^(clash|the king of|double dragon|streets of rage|castle crashers|teenage mutant|scott pilgrim|river city|fight'n rage|batman: ark|sifu|party hard|final fight|yakuza|mother russia|battletoads|golden axe|dungeon fighter|shaolin|marvel cosmic|the ninja|capcom beat)|Beat 'em up
^teenage mutant|Ninja,Co-op,Animals,Comic Book,Superhero
^castle crashers|Medieval,Funny,Fantasy,Cartoony,Swordplay
^(age of wonders|heroes of might|king's bounty|humankind|old world|endless|xcom|advance|into the breach|wargroove|battle brothers|civ|worms|banner saga|fire emblem|triangle strategy|marvel's midnight|gears tactics|songs of conquest|polytopia|the battle of poly|jagged alliance|mewgenics|darkest)|Turn-Based Strategy,Turn-Based
^(starcraft|command & conquer|warcraft|company of heroes|supreme commander|dawn of war|warhammer.*dawn|age of|northgard|homeworld|beyond all|stronghold|halo wars|iron harvest|dune: spice|tempest rising|planetary|they are bill|northgard|empire earth|rise of nations|total annih|cossacks|spellforce|grey goo|ashes of the sing|battle realms|red alert)|RTS
^(killing|hotline|cry of fear|half-life|halo|quake|unreal|duke|serious sam|wolfen|turok|blood$|dusk$|ion fury|amid evil|prodeus|ultrakill|hedon|selaco|boltgun|warhammer.*boltgun|project warlock|cultic|heretic|hexen|shadow warrior|rise of the triad|forgive me)|Shooter
^(quake|duke|blood$|dusk$|ion fury|amid evil|prodeus|ultrakill|selaco|.*boltgun|project warlock|cultic|heretic|hexen|rise of the triad|forgive me|serious sam|turbo overkill|hrot|unreal gold)|Boomer Shooter,FPS,Fast-Paced
^ultrakill|Robots,Difficult
^serious sam|Aliens,Co-op,Funny
^(dirt|wrc|art of rally)|Racing,Offroad
^(ride|motogp|tt isle|moto|trials|lonely mountains|descenders|road red|road rash|supercross|mx|monster energy|rims racing)|Racing
^(ride [2-9]|ride$|motogp|tt isle|trials|road redem|supercross|mx|monster energy|rims racing|days gone|grand theft auto|biker|moto)|Motorbike
^days gone|Zombies,Open World,Survival,Horror,Post-apocalyptic,Crafting,Stealth,Animals
^(night of the dead|state of decay|zombie|world war z|back 4|the walking|deadrising|dead rising|resident|how to survive|last stand|into the dead|no more room|arizona|contagion|house of the dead|over the hill|deadlight|zombi|human:? ?fall|death road|organ trail|infection free|cataclysm|sker)|Survival
^(state of decay|world war z|back 4 blood|dead rising|no more room|arizona sunshine|contagion|deadlight|zombi$|death road|organ trail|infection free|into the dead|dead nation|telltale|sniper elite: nazi|zombie army|dead frontier)|Zombies
^dead rising|Funny,Open World,Sandbox
^(tetris|puyo|dr\. mario|lumines|tricky towers|triple town)|Puzzle
^tetris|Retro,Music,Relaxing,Family Friendly
^pac-man|Arcade,Retro,Family Friendly
^(peggle|bejeweled|candy|zuma|bookworm|mahjong|solitaire)|Relaxing,Arcade
^(bejeweled|candy crush|puzzle quest|10,000,000|you must build|huniepop)|Match 3
^(kingdom hearts)|Disney,RPG,JRPG,Magic,Action RPG,Hack and Slash
^(sekiro|elden|dark souls|lies of p|the surge|nioh|lords of the fallen|mortal shell|remnant|another crab|wo long|salt and|code vein|steelrising|blasphemous|thymesia|stellar blade|jedi)|Souls-like
^(remnant)|Shooter,Co-op,Post-apocalyptic
^(dwarf|kenshi|stoneshard|outward|gothic|risen|elex|sacred|two worlds|kingdoms of amalur)|RPG
^(kenshi)|Open World,Post-apocalyptic,Difficult,Sandbox,Base Building,Swordplay
^(we love katamari|katamari|donut|noita|the stanley|hypnospace|psychonauts|goat|superliminal|antichamber|yume|the beginner|cruelty|pony island|inscryption|there is no game|hylics|lsd|everything$|getting over|doki doki|the talos|control$|frog frac|jazzpunk|who's lila|death strand|sludge life)|Surreal
^doki doki|Horror,Psychological Horror,Visual Novel,Free,Cute,Memes
^(getting over it)|Physics,Funny
^(ready or not|swat|police|this is the police|zero hour|door kickers)|Crime
^ready or not|FPS,Shooter,Co-op
^(squad$|arma|insurgency|escape from|ready or not|ghost recon|six days|ground branch|men of|project reality|hell let|foxhole|broken arrow|warno|wargame|world in conflict|spec ops|delta force|operation flash|sniper|metal gear|america's)|Military,War,Shooter
^(the long drive|jalopy|my summer|pacific drive|road 96)|Driving
^pacific drive|Survival,Horror,Crafting
^(warno|world in conflict|regiments|wargame|operation: flash|twilight struggle|cold waters|phantom doctrine|papers, please|mudness|cold war|metal gear solid v|suzerain)|Cold War
^(phantom doctrine|sigma theory|spy|alpha protocol|invisible, inc|the ship|evil genius|operation tango|no one lives|death to spies|spyparty|counterspy|i expect you|goldeneye|007|xiii|tom clancy's splinter|hitman|clandestine|metal gear|alekhine)|Espionage
^(euro truck|american truck|farming simulator)|Relaxing,Open World
^farming simulator|Farming Sim,Driving,Animals
^(mortal|the forest|rdr)|Difficult'''
