# Dec 26 client changes (applied once to index.html): nickname table from alias.py, "all the words are in one title" search, more games that are not on Steam.
import json,re
F='/home/user/gemillion-the-game/index.html';s=open('/tmp/build/index.v9.html').read()
A=json.load(open('/tmp/build/alias.json'))
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b,n)
i=s.index('const MANUAL={');j=s.index('const ROM={')
old={}
for m in re.finditer(r'(?:MANUAL=|MANUAL,)(\{.*?\})\)?;',s[i:j]): old.update(json.loads(m.group(1)))
names=set(json.load(open('/tmp/build/names.json')))
print('old aliases whose game name is gone:',{k:v for k,v in old.items() if v not in names})
new={**{k:v for k,v in old.items() if v in names},**A}
by={}
for k,v in new.items(): by.setdefault(v,[]).append(k)
s=s[:i]+'// Short names and nicknames players type (built by tools/v9/alias.py): Steam title -> what people type.\nconst NICK='+json.dumps({v:'|'.join(k) for v,k in by.items()},ensure_ascii=False,separators=(',',':'))+';\n'+s[j:]
rep("for(const[k,v]of Object.entries(MANUAL)){const i=BYN.get(v);if(i!=null)addAlias(k,i,4)}","for(const[v,ks]of Object.entries(NICK)){const i=BYN.get(v);if(i!=null)for(const k of ks.split('|'))addAlias(k,i,4)}")
rep("replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ')","replace(/&/g,' and ').replace(/\\+\\+/g,'plusplus').replace(/(\\d),(\\d)/g,'$1$2').replace(/\\b40 ?k\\b/g,'40000').replace(/[^a-z0-9]+/g,' ')")
# names without the company in front: "fifa 23", "rainbow six siege", "spider-man 2"
rep("const nb=nn.match(","const pf=nn.match(/^(?:ea sport|tom clancy|sid meier|marvel|disney|american mcgee|dreamwork|warhammer 40000|total war saga) (.{4,})$/);if(pf){addAliasN(pf[1],i,1);const b2=pf[1].replace(ED,' ').replace(/  +/g,' ').trim();if(b2.length>3)addAliasN(b2,i,1)}\n  const nb=nn.match(")
rep("function find(text,tag){","""// Games people think of that were never on Steam (checked only when no Steam title matches).
const NOT_STEAM2={"advance wars": "Advance Wars", "astral chain": "Astral Chain", "crash team racing": "Crash Team Racing", "littlebigplanet": "LittleBigPlanet", "little big planet": "LittleBigPlanet", "retro bowl": "Retro Bowl", "jetpack joyride": "Jetpack Joyride", "shadow fight 2": "Shadow Fight 2", "gartic phone": "Gartic Phone", "friday night funkin": "Friday Night Funkin'", "fnf": "Friday Night Funkin'", "yandere simulator": "Yandere Simulator", "pokemon tcg": "Pokémon TCG", "yo-kai watch": "Yo-kai Watch", "tokyo jungle": "Tokyo Jungle", "tenchu": "Tenchu", "mario rabbids": "Mario + Rabbids", "merge dragons": "Merge Dragons!", "junes journey": "June's Journey", "p.t.": "P.T.", "snipperclips": "Snipperclips", "theatrhythm": "Theatrhythm Final Bar Line", "vintage story": "Vintage Story", "voices of the void": "Voices of the Void", "crackdown 3": "Crackdown 3", "hyper scape": "Hyper Scape", "echo vr": "Echo VR", "echo arena": "Echo VR", "lone echo": "Lone Echo", "stormland": "Stormland", "asgards wrath": "Asgard's Wrath", "star stable": "Star Stable", "surviv.io": "surviv.io", "zombsroyale": "ZombsRoyale", "rumbleverse": "Rumbleverse", "monster hunter now": "Monster Hunter Now","hearthstone":"Hearthstone","starcraft":"StarCraft","starcraft 2":"StarCraft II","world of warcraft":"World of Warcraft","wow":"World of Warcraft","diablo 3":"Diablo III","warcraft":"Warcraft","warcraft 3":"Warcraft III","heroes of the storm":"Heroes of the Storm","bloodborne":"Bloodborne","candy crush":"Candy Crush Saga","candy crush saga":"Candy Crush Saga","animal crossing":"Animal Crossing","animal crossing new horizon":"Animal Crossing","splatoon":"Splatoon","splatoon 3":"Splatoon 3","smash bros":"Super Smash Bros.","super smash bros":"Super Smash Bros.","super smash bros ultimate":"Super Smash Bros. Ultimate","smash":"Super Smash Bros.","mario kart":"Mario Kart","mario kart 8":"Mario Kart 8","mario kart world":"Mario Kart World","super mario":"Super Mario","super mario bros":"Super Mario Bros.","super mario odyssey":"Super Mario Odyssey","mario party":"Mario Party","metroid":"Metroid","metroid prime":"Metroid Prime","kirby":"Kirby","pikmin":"Pikmin","luigi mansion":"Luigi's Mansion","donkey kong":"Donkey Kong","fire emblem":"Fire Emblem","gran turismo":"Gran Turismo","gran turismo 7":"Gran Turismo 7","wii sport":"Wii Sports","honkai star rail":"Honkai: Star Rail","star rail":"Honkai: Star Rail","zenless zone zero":"Zenless Zone Zero","zzz":"Zenless Zone Zero","teamfight tactic":"Teamfight Tactics","tft":"Teamfight Tactics","legend of runeterra":"Legends of Runeterra","wild rift":"League of Legends: Wild Rift","hytale":"Hytale","osu":"osu!","wordle":"Wordle","flappy bird":"Flappy Bird","temple run":"Temple Run","crossy road":"Crossy Road","clash mini":"Clash Mini","squad buster":"Squad Busters","hay day":"Hay Day","breath of the wild":"Zelda: Breath of the Wild","tear of the kingdom":"Zelda: Tears of the Kingdom","legend of zelda":"The Legend of Zelda","pokemon go":"Pokémon GO","pokemon scarlet":"Pokémon Scarlet","pokemon violet":"Pokémon Violet","alan wake 2":"Alan Wake 2","starsector":"Starsector","skate 3":"Skate 3","vainglory":"Vainglory","openra":"OpenRA","free fire":"Free Fire","mobile legend":"Mobile Legends","call of duty mobile":"Call of Duty: Mobile","cod mobile":"Call of Duty: Mobile","codm":"Call of Duty: Mobile","lego fortnite":"LEGO Fortnite","the simpson hit and run":"The Simpsons: Hit & Run","simpson hit and run":"The Simpsons: Hit & Run","killzone":"Killzone","infamou":"inFAMOUS","sly cooper":"Sly Cooper","xdefiant":"XDefiant","tower of fantasy mobile":"Tower of Fantasy","concord":"Concord"};
for(const k of Object.keys(NOT_STEAM2))NOT_STEAM2[norm(k)]=NOT_STEAM2[k];
// Every word typed is in one title, in any order: "naruto storm 4", "warhammer gladius". Only games with 500+ reviews;
// a single word must be long and belong to very few well-known titles, so "simulator" finds nothing.
let WB=null;
function byWords(n,tag,start){
 if(!WB){WB=[];for(let i=0;i<G.length;i++)if(G[i][1]>=500)WB.push([' '+norm(G[i][0])+' ',i])}
 const w=n.split(' '),one=w.length===1;if(one?n.length<3:n.replace(/ /g,'').length<6)return null;
 const min=one?1000:500;let hit=[];
 for(const[t,i]of WB){if(G[i][1]<min)continue;let p=0;for(const x of w){p=t.indexOf(' '+x+' ');if(p<0)break}if(p>=0&&(!start||t.startsWith(' '+n+' ')))hit.push(i)}
 if(!hit.length)return null;
 // one word: the start of a few related titles ("trine", "naruto"), or a long word that is rare in titles
 if(one){if(hit.length>14)return null;const s2=hit.filter(i=>norm(G[i][0]).startsWith(n+' '));if(s2.length>=hit.length*.5)hit=s2;else if(n.length<6||hit.length>4||hit.some(i=>G[i][1]<3000)&&hit.length>1)return null}
 hit.sort((a,b)=>G[b][1]-G[a][1]);const g=hit.find(i=>TS[tag].has(i));return{i:g??hit[0],ok:g!=null}}
const TAIL=/ (1|vr|game|the game|online|steam|remastered|remaster|remake|edition|pc|one|mobile|x|legacy|definitive|definitive edition|hd)$/;
function find(text,tag){""")
rep(" if(c){const r=rank(c,k,0);if(r.ok||!c.some(x=>TS[tag].has(x[0])))return{kind:r.ok?'ok':'wrongtag',i:r.i};return{kind:'unknown'}}\n",""" if(c){const r=rank(c,k,0);if(r.ok)return{kind:'ok',i:r.i};
  const b=byWords(n,tag,1);if(b&&b.ok)return{kind:'ok',i:b.i,fixed:1}; // another edition of the same series fits
  return c.some(x=>TS[tag].has(x[0]))?{kind:'unknown'}:{kind:'wrongtag',i:r.i}}
 if(NOT_STEAM2[n])return{kind:'nosteam',name:NOT_STEAM2[n]};
 const m=n.replace(TAIL,'');
 if(m!==n){const c2=IDX.get(m.replace(/ /g,''));if(c2){const r=rank(c2,m.replace(/ /g,''),0);if(r.ok&&(r.w>=3||G[r.i][1]>=500))return{kind:'ok',i:r.i,fixed:1}}}
 const bw=byWords(n,tag);if(bw&&bw.ok)return{kind:'ok',i:bw.i,fixed:1};
""")
rep("return{i:pool[0][0],ok:inT.length>0}}","return{i:pool[0][0],w:pool[0][1],ok:inT.length>0}}")
rep(" if(!best)return{kind:'unknown'};"," if((!best||!best.ok)&&bw)return{kind:'wrongtag',i:bw.i,fixed:1};\n if(!best)return{kind:'unknown'};\n // a guess at a typo is only used to say \"that game does not fit\" when it is a well-known game\n if(!best.ok&&(best.w<2||G[best.i][1]<3000))return{kind:'unknown'};")

rep("if(c[1]<=1&&a.length<8)return true;return!fixOK(c[1],a,d)","if(G[c[0]][1]>=(d?3000:500))return false;if(c[1]<=1&&a.length<8)return true;return!fixOK(c[1],a,d)")
rep("//  - a short one-word piece of a title","// Games with 500+ reviews (3,000+ when a typo is fixed) skip these guards: Bilgehan wants real answers never refused.\n//  - a short one-word piece of a title")
rep("const ED=/\\b(game of the year edition|game of the year|goty edition|goty|definitive edition|enhanced edition|special edition|complete edition|deluxe edition|directors cut|director s cut|remastered|legacy|enhanced|anniversary edition)\\b/g;","const ED=/\\b(game of the year edition|game of the year|goty edition|goty|(definitive|enhanced|special|complete|deluxe|premium|ultimate|gold|platinum|window|steam|extended|enchanted|classic|digital|legacy|vr|hd|directors|director s) (edition|collection|cut)|directors? cut|director s cut|remastered|remaster|hd remaster|legacy|enhanced|dx|hd|\\d+th anniversary( edition| remaster)?|anniversary edition|complete story|classic \\d{4})\\b/g;")
rep("const base=nn.replace(ED,' ')","const base=(n.includes('(')?norm(n.replace(/\\([^)]*\\)/g,' ')):nn).replace(ED,' ')")
rep("const n=norm(text);if(NOT_STEAM[n]","const n=norm(text);if(!n)return{kind:'empty'};if(NOT_STEAM[n]")
rep("for(const k of Object.keys(NOT_STEAM2))NOT_STEAM2[norm(k)]=NOT_STEAM2[k];","for(const M of[NOT_STEAM,NOT_STEAM2])for(const k of Object.keys(M))M[norm(k)]=M[k];")
rep("best={sc,i:r.i,ok:r.ok}","best={sc,i:r.i,w:r.w,ok:r.ok}")
rep("if(!l.some(x=>x[0]===i))l.push([i,w])}","const o=l.find(x=>x[0]===i);if(!o)l.push([i,w]);else if(w>o[1])o[1]=w}")
rep(">=(d?3000:500))return false",">=(d?3000:100))return false")
rep("Games with 500+ reviews (3,000+","Games with 100+ reviews (3,000+")
# common title words ("simulator", "witch", "castle") alone never count as a name for the rarer tiers
rep("let IDXIT=null,IDXREADY=false;","let IDXIT=null,IDXREADY=false;\nconst FREQ=new Map(); // in how many titles each word appears\nconst SERIES=new Set('faith fable commando touhou sakura sacred minesweeper runaway track battlefield sonic lego atelier emergency vampire hockey viking nancy pinball monopoly shadowrun shantae disgaea neptunia theseus blood robotic asterix suika'.split(' ')); // series people know by one word\nconst generic=n=>{const w=n.split(' ');return w.length===1?!SERIES.has(n)&&((FREQ.get(n)||0)>=30||n.length<3):w.length===2&&(w[1]==='game'||n==='world war')};")
rep("addAliasN(nn,i,3);const base","addAliasN(nn,i,3);for(const w of new Set(nn.split(' ')))FREQ.set(w,(FREQ.get(w)||0)+1);const base")
rep("const rank=(c,a,d)=>","const gen=generic(n);const rank=(c,a,d)=>")
rep("!risky(x,a,tag,d));","!risky(x,a,tag,d)&&!(gen&&(x[1]<2||x[1]<4&&G[x[0]][1]<100)&&pts(x[0],tag)>=DEEP));")
rep("if(one?n.length<3","if(generic(n))return null;if(one?n.length<3")
rep("const ka=key(a),pr=","if(/^[a-z]+$/.test(a)&&(FREQ.get(a)||0)>=30)continue;const ka=key(a),pr=")
open(F,'w').write(s);print(len(s))
