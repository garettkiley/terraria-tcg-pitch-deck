(function(){
'use strict';
var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var targets = [].slice.call(document.querySelectorAll('.rv'));

function count(n){
  n._done = 1; return; // Static final KPI values rendered directly in HTML
  var to = parseFloat(n.getAttribute('data-count')), dec = +n.getAttribute('data-dec') || 0,
      pre = n.getAttribute('data-pre') || '', suf = n.getAttribute('data-suf') || '';
  var t0 = null, dur = 1100, finalTxt = n.textContent;
  function step(t){
    if(!t0) t0 = t;
    var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
    var val = to * e;
    n.textContent = pre + (dec ? val.toFixed(dec) : Math.round(val).toLocaleString()) + suf;
    if(p < 1) requestAnimationFrame(step); else n.textContent = finalTxt;
  }
  requestAnimationFrame(step);
}

function show(el){
  el.classList.add('in');
  [].forEach.call(el.querySelectorAll('[data-count]'), count);
}

if(reduce || !('IntersectionObserver' in window)){
  targets.forEach(show);
} else {
  var io = new IntersectionObserver(function(es){
    es.forEach(function(en){
      if(en.isIntersecting){ show(en.target); io.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px -5% 0px', threshold: 0.04 });
  targets.forEach(function(el){ io.observe(el); });
}

var CARDS = {"eye": {"img": "assets/cards_v9/tier-1-normal.png", "name": "Eye of Cthulhu", "tier": "Tier 01 \u00b7 Normal", "role": "Boss \u00b7 Night Terrarian", "rarity": "Rare \u00b7 BTW 014/120", "cost": "4 Ore", "atk": "5 ATK", "hp": "5 HP", "depth": "Depth 1", "trigTitle": "Nightfall", "trigText": "When this boss enters during Night, draw 1 card. At 2 HP or less, it gains +2 ATK and Swift.", "loreNote": "Standard crisp non-foil finish on 330 gsm black-core tournament stock.", "num": "014/120"}, "nights_edge": {"img": "assets/cards_v9/tier-2-foil.png", "name": "Night's Edge", "tier": "Tier 02 \u00b7 Foil", "role": "Forged Relic \u00b7 Blade", "rarity": "Prismatic Foil \u00b7 BTW 078/120", "cost": "3 Ore", "atk": "+3 ATK", "hp": "+1 HP", "depth": "Depth 2", "trigTitle": "Forge", "trigText": "Equip to a Terrarian Hero. Equipped Hero gains +3 ATK and deals 2 cleave damage to an adjacent foe.", "loreNote": "Smooth diagonal prismatic holofoil sheen guaranteed in every 12-card booster pack.", "num": "078/120"}, "eater": {"img": "assets/cards_v9/tier-3-blood-moon.png", "name": "Eater of Worlds", "tier": "Tier 03 \u00b7 Blood Moon", "role": "Boss \u00b7 Corruption Leviathan", "rarity": "Blood Moon \u00b7 BTW 042/120", "cost": "6 Ore", "atk": "7 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Enrage", "trigText": "Whenever Eater of Worlds takes non-lethal damage, create a 2/2 Segment token in your frontline.", "loreNote": "Terraria-native Blood Moon eclipse variant with crimson-and-obsidian duotone art, glowing scarlet moon halo, and blood-red foil frame.", "num": "042/120"}, "queen_bee": {"img": "assets/cards_v9/tier-4-gold.png", "name": "Queen Bee", "tier": "Tier 04 \u00b7 Gold", "role": "Boss \u00b7 Jungle Sovereign", "rarity": "24K Gold \u00b7 BTW 051/120", "cost": "5 Ore", "atk": "6 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Swift", "trigText": "On attack, summon two 1/1 Stinger tokens. Whenever a Jungle ally attacks, restore 1 HP to Queen Bee.", "loreNote": "True brushed 24K solid gold chase card inspired by Terraria Master Mode Gold Relics, with etched foil relief and beveled gold borders.", "num": "051/120"}, "wall_of_flesh": {"img": "assets/cards_v9/tier-5-serialized.png", "name": "Wall of Flesh", "tier": "Tier 05 \u00b7 Serialized", "role": "Boss \u00b7 Underworld Titan", "rarity": "Serialized 001/100 \u00b7 BTW 088/120", "cost": "7 Ore", "atk": "8 ATK", "hp": "9 HP", "depth": "Depth 4", "trigTitle": "Underworld Surge", "trigText": "Enters triggering Hardmode. All enemy units lose 1 HP at end of turn. Your Ore generation doubles.", "loreNote": "Numbered collector chase stamp (001/100 to 100/100) on deep crimson-gold metallic foil.", "num": "088/120"}, "skeletron": {"img": "assets/cards_v9/tier-6-vg-altart.png", "name": "Skeletron", "tier": "Tier 06 \u00b7 Video Game Alt-Art", "role": "Boss \u00b7 Pixel Heritage Alt-Art", "rarity": "Video Game Alt-Art \u00b7 BTW 120/120", "cost": "5 Ore", "atk": "6 ATK", "hp": "6 HP", "depth": "Depth 3", "trigTitle": "Nightfall", "trigText": "Guards the Dungeon Gate. Opponents cannot play Relics costing 4 or less while Skeletron is ready.", "loreNote": "Optional retro 16-bit pixel heritage chase tribute pending Re-Logic approval.", "num": "120/120"}};
var PHASES = [{"step": "01", "turn": "DEPTH 1 \u00b7 SURFACE (DAY)", "depthLevel": 1, "isNight": false, "orePips": 2, "oreLabel": "2 / 8 Ore \u00b7 Active Forest Biome", "heroLabel": "Solar Vanguard (20 HP) \u00b7 Day Buff Active", "zones": {"hero": {"cls": "active", "status": "Solar Vanguard (20 HP) \u00b7 Dig & Forge (+1 Ore)"}, "biome": {"cls": "active", "status": "Surface Forest (+1 Ore \u00b7 Day NPC Discount)"}, "boss": {"cls": "", "status": "Town NPC: The Guide tutoring early Weapon"}}, "cap": "Step 01 (Excavate & Establish): Zero dead land draws. Your Active Biome generates reliable Ore every turn while Day buffs Town NPCs like The Guide."}, {"step": "02", "turn": "DEPTH 2 \u00b7 UNDERGROUND (NIGHTFALL)", "depthLevel": 2, "isNight": true, "orePips": 4, "oreLabel": "4 / 8 Ore \u00b7 Glowing Mushroom Biome", "heroLabel": "Night's Edge Equipped (+4 ATK \u00b7 Dark Cleave)", "zones": {"hero": {"cls": "claimed", "status": "Solar Vanguard + Night's Edge (+4 ATK)"}, "biome": {"cls": "active", "status": "Glowing Mushroom (+2 Ore & Heal 1 HP)"}, "boss": {"cls": "contested", "status": "Eye of Cthulhu (5/9) \u00b7 Nightfall Ambush!"}}, "cap": "Step 02 (Descend & Forge): Advance your Depth Dial to Depth 2 Underground. Swap into Glowing Mushroom for +2 Ore, forge Night's Edge onto your Hero, and brace for Nightfall Bosses."}, {"step": "03", "turn": "DEPTH 3 \u00b7 CAVERN & DUNGEON (NIGHT)", "depthLevel": 3, "isNight": true, "orePips": 6, "oreLabel": "6 / 8 Ore \u00b7 High-Yield Cavern Veins", "heroLabel": "Skeletron & Queen Bee Arena Clash", "zones": {"hero": {"cls": "contested", "status": "Shadow Seeker (18 HP) \u00b7 Nightfall Surge (-1 Ore)"}, "biome": {"cls": "claimed", "status": "Jungle Hive \u00b7 Queen Bee Swarm Active"}, "boss": {"cls": "contested", "status": "Skeletron (7/10) exhausting opposing NPCs!"}}, "cap": "Step 03 (Biome Tug-of-War & Boss Combat): Control the Active Biome to fuel multi-card combos while Dungeon and Jungle Bosses shatter opposing defenses."}, {"step": "04", "turn": "DEPTH 4 \u00b7 UNDERWORLD CLIMAX", "depthLevel": 4, "isNight": true, "orePips": 8, "oreLabel": "8 / 8 Ore \u00b7 Underworld Peak", "heroLabel": "Wall of Flesh (8/12) \u00b7 Pre-Hardmode Finisher!", "zones": {"hero": {"cls": "claimed", "status": "Geared Terrarian Hero \u00b7 Lethal Push"}, "biome": {"cls": "contested", "status": "Surface Biomes Banished \u00b7 Underworld Locked"}, "boss": {"cls": "claimed", "status": "Wall of Flesh (8/12) \u00b7 Drop Enemy Hero to 0 HP!"}}, "cap": "Step 04 (Underworld Climax & Victory): Reach Depth 4 Underworld to unleash the Wall of Flesh, banish Surface Biomes, and reduce the opposing Terrarian Hero to 0 HP to win."}];

var rarFigs = [].slice.call(document.querySelectorAll('.rar figure'));
function selectCard(key){
  var d = CARDS[key]; if(!d) return;
  rarFigs.forEach(function(f){ f.classList.toggle('active', f.getAttribute('data-card') === key); });
  document.getElementById('ci-tier').textContent = d.tier;
  document.getElementById('ci-rarity').textContent = d.rarity;
  document.getElementById('ci-role').textContent = d.role;
  document.getElementById('ci-name').textContent = d.name;
  document.getElementById('ci-cost').textContent = d.cost;
  document.getElementById('ci-atk').textContent = d.atk;
  document.getElementById('ci-hp').textContent = d.hp;
  document.getElementById('ci-depth').textContent = d.depth;
  document.getElementById('ci-trig-t').textContent = d.trigTitle;
  document.getElementById('ci-trig-p').textContent = d.trigText;
  document.getElementById('ci-lore-p').textContent = d.loreNote;
}
rarFigs.forEach(function(fig){
  var c = fig.querySelector('.card');
  if(c){
    c.addEventListener('pointermove', function(e){
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left)/r.width - .5, y = (e.clientY - r.top)/r.height - .5;
      c.style.setProperty('--ry', (x * 16).toFixed(1) + 'deg');
      c.style.setProperty('--rx', (-y * 16).toFixed(1) + 'deg');
    });
    c.addEventListener('pointerleave', function(){
      c.style.setProperty('--ry', '0deg'); c.style.setProperty('--rx', '0deg');
    });
  }
  fig.addEventListener('click', function(){ selectCard(fig.getAttribute('data-card')); });
});
selectCard('queen_bee');

var boardShell = document.getElementById('board-shell');
var abTurn = document.getElementById('ab-turn');
var dNodes = [].slice.call(document.querySelectorAll('.d-node'));
var orePips = [].slice.call(document.querySelectorAll('.ore-pip'));
var oreLabel = document.getElementById('ab-ore-txt');
var heroLabel = document.getElementById('ab-hero-txt');
var abCap = document.getElementById('ab-cap');
var steps = [].slice.call(document.querySelectorAll('.step'));
var cycleBtn = document.getElementById('cycle-btn');
var zones = {
  hero: document.getElementById('zone-hero'),
  biome: document.getElementById('zone-biome'),
  boss: document.getElementById('zone-boss')
};

function applyNight(isNight){
  if(!boardShell) return;
  boardShell.classList.toggle('night', isNight);
  if(abTurn) abTurn.classList.toggle('night', isNight);
  if(cycleBtn){
    cycleBtn.classList.toggle('on', isNight);
    cycleBtn.textContent = isNight ? 'Cycle: NIGHTFALL (Bosses Awaken)' : 'Cycle: DAYLIGHT (Town NPC Buff)';
  }
}

function setPhase(idx){
  var ph = PHASES[idx]; if(!ph) return;
  steps.forEach(function(s, i){ s.classList.toggle('on', i === idx); });
  if(abTurn) abTurn.textContent = ph.turn;
  dNodes.forEach(function(n, i){ n.classList.toggle('lit', i < ph.depthLevel); });
  orePips.forEach(function(p, i){ p.classList.toggle('on', i < ph.orePips); });
  if(oreLabel) oreLabel.textContent = ph.oreLabel;
  if(heroLabel) heroLabel.textContent = ph.heroLabel;
  if(abCap) abCap.textContent = ph.cap;
  ['hero','biome','boss'].forEach(function(k){
    var el = zones[k], cfg = ph.zones[k];
    if(!el || !cfg) return;
    el.classList.remove('active','contested','claimed');
    if(cfg.cls) el.classList.add(cfg.cls);
    var st = el.querySelector('.z-status');
    if(st) st.textContent = cfg.status;
  });
  applyNight(!!ph.isNight);
}

steps.forEach(function(s, i){ s.addEventListener('click', function(){ setPhase(i); }); });
if(cycleBtn){
  cycleBtn.addEventListener('click', function(){
    applyNight(!boardShell.classList.contains('night'));
  });
}
setPhase(0);

var navToggle = document.getElementById('nav-toggle');
var mobileNav = document.getElementById('mobile-nav');
if (navToggle && mobileNav) {
  var closeNav = function () {
    mobileNav.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
  };
  navToggle.addEventListener('click', function () {
    var isOpen = mobileNav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  });
  mobileNav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', closeNav); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });
}

var prog = document.getElementById('progress');
window.addEventListener('scroll', function(){
  var y = window.scrollY || window.pageYOffset;
  var h = document.documentElement.scrollHeight - window.innerHeight;
  if(prog) prog.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
}, { passive: true });
})();
