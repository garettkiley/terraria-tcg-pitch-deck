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

var CARDS = {"guide_fa": {"img": "assets/cards_v98/fullart-the-guide.jpg?v=104", "name": "The Guide", "tier": "Full Art \u00b7 Print-Ready Concept", "role": "Forest Biome \u00b7 Town NPC", "rarity": "Full Art \u00b7 BTW 001/120", "cost": "2 Ore", "atk": "3 ATK", "hp": "5 HP", "depth": "Depth 1", "trigTitle": "Guiding Light & Flaming Arrow", "trigText": "Guiding Light: Day: Look at the top 3 cards of your deck and add 1 Weapon or Biome to your hand. Flaming Arrow: Exhaust: Deal 2 damage to an opposing unit or Boss.", "loreNote": "Terraria's iconic first Town NPC rendered in full-bleed 2027 comic illustration with bold action lettering and metallic stat emblems."}, "eye_fa": {"img": "assets/cards_v98/fullart-eye-of-cthulhu.jpg?v=104", "name": "Eye of Cthulhu", "tier": "Full Art \u00b7 Print-Ready Concept", "role": "Nightfall \u00b7 Pre-Hardmode Boss", "rarity": "Full Art \u00b7 BTW 014/120", "cost": "5 Ore", "atk": "5 ATK", "hp": "9 HP", "depth": "Depth 2", "trigTitle": "Swarm Attack & Rapid Dash", "trigText": "Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", "loreNote": "Terraria's signature first night-time boss encounter, showcasing Phase 2 jaws and Servants of Cthulhu in full-bleed print-ready art."}, "dryad_fa": {"img": "assets/cards_v98/fullart-the-dryad.jpg?v=104", "name": "The Dryad", "tier": "Full Art \u00b7 Print-Ready Concept", "role": "Forest & Hallow \u00b7 Town NPC", "rarity": "Full Art \u00b7 BTW 022/120", "cost": "3 Ore", "atk": "4 ATK", "hp": "6 HP", "depth": "Depth 1", "trigTitle": "Dryad's Blessing & Purifying Roots", "trigText": "Dryad's Blessing: Your Town NPCs and Hero gain +1 HP at the start of each Day. Purifying Roots: Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.", "loreNote": "Guardian of world purity who moves in after defeating a Pre-Hardmode boss, buffing allies with her signature Dryad's Blessing aura."}, "skeletron_fa": {"img": "assets/cards_v98/fullart-skeletron.jpg?v=104", "name": "Skeletron", "tier": "Full Art \u00b7 Print-Ready Concept", "role": "Dungeon \u00b7 Cursed Dungeon Boss", "rarity": "Full Art \u00b7 BTW 068/120", "cost": "6 Ore", "atk": "7 ATK", "hp": "10 HP", "depth": "Depth 3", "trigTitle": "Hand Sweep & Spinning Skull", "trigText": "Hand Sweep: Attack: Deal 3 damage to up to two opposing Town NPCs or units. Spinning Skull: Nightfall: Exhaust 1 opposing blocker and deal 2 damage to the opposing Hero.", "loreNote": "Cursed boss summoned at the Dungeon entrance by freeing the Old Man at night, unlocking access to Dungeon loot upon defeat."}, "truffle_fa": {"img": "assets/cards_v98/fullart-the-truffle.jpg?v=104", "name": "The Truffle", "tier": "Tier 03 \u00b7 Borderless Full Art", "role": "Glowing Mushroom \u00b7 Hardmode Preview", "rarity": "Full Art \u00b7 BTW 095/120", "cost": "4 Ore", "atk": "3 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Shroomite Spores & Fungi Shield", "trigText": "Shroomite Spores: Glowing Mushroom Biome: Generate +1 Ore at the start of your turn. Fungi Shield: Intercept: Prevent 2 combat damage and restore 1 HP to an ally.", "loreNote": "Fan-favorite Hardmode Town NPC who inhabits surface Glowing Mushroom biomes, showcased here as a collector preview of Terraria's iconic cast."}, "dryad_pixel": {"img": "assets/cards_v98/pixel-the-dryad.jpg?v=104", "name": "The Dryad (Pixel Variant)", "tier": "Tier 06 \u00b7 Pixel Variant", "role": "Forest & Hallow \u00b7 Town NPC", "rarity": "Pixel Variant \u00b7 BTW 022/120", "cost": "3 Ore", "atk": "4 ATK", "hp": "6 HP", "depth": "Depth 1", "trigTitle": "Dryad's Blessing & Purifying Roots", "trigText": "Dryad's Blessing: Your Town NPCs and Hero gain +1 HP at the start of each Day. Purifying Roots: Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.", "loreNote": "Crisp hi-bit pixel art collector chase honoring Terraria's 16-bit heritage inside a framed metallic-gold collector border."}, "guide_ink": {"img": "assets/cards_v98/ink-the-guide.jpg?v=104", "name": "The Guide (Ink Variant)", "tier": "Ink Variant \u00b7 Manga-Style Chase", "role": "Forest Biome \u00b7 Town NPC", "rarity": "Ink Variant \u00b7 BTW 001/120", "cost": "2 Ore", "atk": "3 ATK", "hp": "5 HP", "depth": "Depth 1", "trigTitle": "Guiding Light & Flaming Arrow", "trigText": "Guiding Light: Day: Look at the top 3 cards of your deck and add 1 Weapon or Biome to your hand. Flaming Arrow: Exhaust: Deal 2 damage to an opposing unit or Boss.", "loreNote": "High-contrast comic ink & spot-color collector variant printed on textured stock with spot-gloss biome accents."}, "eye_ink": {"img": "assets/cards_v98/ink-eye-of-cthulhu.jpg?v=104", "name": "Eye of Cthulhu (Ink Variant)", "tier": "Ink Variant \u00b7 Manga-Style Chase", "role": "Nightfall \u00b7 Pre-Hardmode Boss", "rarity": "Ink Variant \u00b7 BTW 014/120", "cost": "5 Ore", "atk": "5 ATK", "hp": "9 HP", "depth": "Depth 2", "trigTitle": "Swarm Attack & Rapid Dash", "trigText": "Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", "loreNote": "Dramatic black-and-crimson ink illustration with halftone shading and metallic crimson foil border."}, "dryad_ink": {"img": "assets/cards_v98/ink-the-dryad.jpg?v=104", "name": "The Dryad (Ink Variant)", "tier": "Ink Variant \u00b7 Manga-Style Chase", "role": "Forest & Hallow \u00b7 Town NPC", "rarity": "Ink Variant \u00b7 BTW 022/120", "cost": "3 Ore", "atk": "4 ATK", "hp": "6 HP", "depth": "Depth 1", "trigTitle": "Dryad's Blessing & Purifying Roots", "trigText": "Dryad's Blessing: Your Town NPCs and Hero gain +1 HP at the start of each Day. Purifying Roots: Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.", "loreNote": "Graphic ink-and-gold chase variant highlighting glowing nature energy ribbons over monochrome comic linework."}, "skeletron_ink": {"img": "assets/cards_v98/ink-skeletron.jpg?v=104", "name": "Skeletron (Ink Variant)", "tier": "Tier 05 \u00b7 Ink Variant", "role": "Dungeon \u00b7 Cursed Dungeon Boss", "rarity": "Ink Variant \u00b7 BTW 068/120", "cost": "6 Ore", "atk": "7 ATK", "hp": "10 HP", "depth": "Depth 3", "trigTitle": "Hand Sweep & Spinning Skull", "trigText": "Hand Sweep: Attack: Deal 3 damage to up to two opposing Town NPCs or units. Spinning Skull: Nightfall: Exhaust 1 opposing blocker and deal 2 damage to the opposing Hero.", "loreNote": "Cursed Dungeon Boss reimagined in stark comic ink with glowing violet accents and textured parchment frame."}, "truffle_ink": {"img": "assets/cards_v98/ink-the-truffle.jpg?v=104", "name": "The Truffle (Ink Variant)", "tier": "Ink Variant \u00b7 Manga-Style Chase", "role": "Glowing Mushroom \u00b7 Hardmode Preview", "rarity": "Ink Variant \u00b7 BTW 095/120", "cost": "4 Ore", "atk": "3 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Shroomite Spores & Fungi Shield", "trigText": "Shroomite Spores: Glowing Mushroom Biome: Generate +1 Ore at the start of your turn. Fungi Shield: Intercept: Prevent 2 combat damage and restore 1 HP to an ally.", "loreNote": "Glowing Mushroom Hardmode Preview NPC rendered in crisp comic ink with luminous cyan spot-color highlights."}, "eater": {"img": "assets/cards_v9/tier-3-blood-moon.png?v=104", "name": "Eater of Worlds", "tier": "Tier 03 \u00b7 Blood Moon", "role": "Boss \u00b7 Corruption Leviathan", "rarity": "Blood Moon \u00b7 BTW 042/120", "cost": "6 Ore", "atk": "7 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Enrage", "trigText": "Whenever Eater of Worlds takes non-lethal damage, create a 2/2 Segment token in your frontline.", "loreNote": "Terraria-native Blood Moon eclipse variant with crimson-and-obsidian duotone art, glowing scarlet moon halo, and blood-red foil frame."}, "queen_bee": {"img": "assets/cards_v9/tier-4-gold.png?v=104", "name": "Queen Bee", "tier": "Tier 06 \u00b7 24K Gold / Serialized", "role": "Boss \u00b7 Jungle Sovereign", "rarity": "24K Gold \u00b7 BTW 051/120", "cost": "5 Ore", "atk": "6 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Swift", "trigText": "On attack, summon two 1/1 Stinger tokens. Whenever a Jungle ally attacks, restore 1 HP to Queen Bee.", "loreNote": "True brushed 24K solid gold chase card inspired by Terraria Master Mode Gold Relics, with etched foil relief and beveled gold borders."}, "wall_of_flesh": {"img": "assets/cards_v9/tier-5-serialized.png?v=104", "name": "Wall of Flesh", "tier": "Tier 05 \u00b7 Serialized /100", "role": "Boss \u00b7 Underworld Titan", "rarity": "Serialized 001/100 \u00b7 BTW 088/120", "cost": "7 Ore", "atk": "8 ATK", "hp": "9 HP", "depth": "Depth 4", "trigTitle": "Underworld Surge", "trigText": "Enters triggering Hardmode. All enemy units lose 1 HP at end of turn. Your Ore generation doubles.", "loreNote": "Numbered collector chase stamp (001/100 to 100/100) on deep crimson-gold metallic foil."}, "guide_norm": {"img": "assets/cards_v98/framed-the-guide.jpg?v=104", "name": "The Guide (Framed Base)", "tier": "Tier 01 \u00b7 Normal", "role": "Forest Biome \u00b7 Town NPC", "rarity": "Normal \u00b7 BTW 001/120", "cost": "2 Ore", "atk": "3 ATK", "hp": "5 HP", "depth": "Depth 1", "trigTitle": "Guiding Light & Flaming Arrow", "trigText": "Guiding Light: Day: Look at the top 3 cards of your deck and add 1 Weapon or Biome to your hand. Flaming Arrow: Exhaust: Deal 2 damage to an opposing unit or Boss.", "loreNote": "Tournament-grade Framed Base card with biome-colored border, bold readability, and crisp comic framing for everyday deckbuilding."}, "eye_norm": {"img": "assets/cards_v98/framed-eye-of-cthulhu.jpg?v=104", "name": "Eye of Cthulhu (Framed Base)", "tier": "Tier 01 \u00b7 Normal", "role": "Nightfall \u00b7 Pre-Hardmode Boss", "rarity": "Normal \u00b7 BTW 014/120", "cost": "5 Ore", "atk": "5 ATK", "hp": "9 HP", "depth": "Depth 2", "trigTitle": "Swarm Attack & Rapid Dash", "trigText": "Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", "loreNote": "Standard Framed Base printing of Terraria's iconic first night-time boss, featuring bold crimson borders and clear combat callouts."}, "eye_foil": {"img": "assets/cards_v98/foil-eye-of-cthulhu.jpg?v=104", "name": "Eye of Cthulhu (Holographic Foil)", "tier": "Tier 02 \u00b7 Foil", "role": "Nightfall \u00b7 Pre-Hardmode Boss", "rarity": "Foil \u00b7 BTW 014/120", "cost": "5 Ore", "atk": "5 ATK", "hp": "9 HP", "depth": "Depth 2", "trigTitle": "Swarm Attack & Rapid Dash", "trigText": "Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", "loreNote": "Framed Base card elevated with full-surface prismatic holographic foil refraction, diagonal rainbow specular streaks, and etched micro-starlight highlights."}, "dryad_norm": {"img": "assets/cards_v98/framed-the-dryad.jpg?v=104", "name": "The Dryad (Framed Base)", "tier": "Tier 01 \u00b7 Normal", "role": "Forest & Hallow \u00b7 Town NPC", "rarity": "Normal \u00b7 BTW 022/120", "cost": "3 Ore", "atk": "4 ATK", "hp": "6 HP", "depth": "Depth 1", "trigTitle": "Dryad's Blessing & Purifying Roots", "trigText": "Dryad's Blessing: Your Town NPCs and Hero gain +1 HP at the start of each Day. Purifying Roots: Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.", "loreNote": "Standard Framed Base printing of Terraria's Forest & Hallow purity guardian in warm metallic-ochre framing."}, "skeletron_norm": {"img": "assets/cards_v98/framed-skeletron.jpg?v=104", "name": "Skeletron (Framed Base)", "tier": "Tier 01 \u00b7 Normal", "role": "Dungeon \u00b7 Cursed Dungeon Boss", "rarity": "Normal \u00b7 BTW 068/120", "cost": "6 Ore", "atk": "7 ATK", "hp": "10 HP", "depth": "Depth 3", "trigTitle": "Hand Sweep & Spinning Skull", "trigText": "Hand Sweep: Attack: Deal 3 damage to up to two opposing Town NPCs or units. Spinning Skull: Nightfall: Exhaust 1 opposing blocker and deal 2 damage to the opposing Hero.", "loreNote": "Standard Framed Base printing of the Cursed Dungeon Boss, summoned at night to unlock the Dungeon."}, "truffle_norm": {"img": "assets/cards_v98/framed-the-truffle.jpg?v=104", "name": "The Truffle (Framed Base)", "tier": "Tier 01 \u00b7 Normal", "role": "Glowing Mushroom \u00b7 Hardmode Preview", "rarity": "Normal \u00b7 BTW 095/120", "cost": "4 Ore", "atk": "3 ATK", "hp": "6 HP", "depth": "Depth 2", "trigTitle": "Shroomite Spores & Fungi Shield", "trigText": "Shroomite Spores: Glowing Mushroom Biome: Generate +1 Ore at the start of your turn. Fungi Shield: Intercept: Prevent 2 combat damage and restore 1 HP to an ally.", "loreNote": "Standard Framed Base printing of Terraria's beloved Hardmode Glowing Mushroom biome NPC."}, "eye_bloodmoon": {"img": "assets/cards_v98/bloodmoon-eye-of-cthulhu.jpg?v=104", "name": "Eye of Cthulhu (Blood Moon Chase)", "tier": "Tier 04 \u00b7 Blood Moon Chase", "role": "Blood Moon \u00b7 Pre-Hardmode Boss", "rarity": "Blood Moon \u00b7 BTW 014/120", "cost": "5 Ore", "atk": "5 ATK", "hp": "9 HP", "depth": "Depth 2", "trigTitle": "Swarm Attack & Rapid Dash", "trigText": "Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", "loreNote": "Terraria-native Blood Moon eclipse chase featuring crimson-and-obsidian rim lighting, ruby holo borders, and a Blood Moon Chase subtitle ribbon. Future expansions (Set 2+) build on this lore-event chase lineup with Shimmered and Hallowed variants."}};
var PHASES = [{"step": "01", "turn": "DEPTH 1 \u00b7 SURFACE (DAY)", "depthLevel": 1, "isNight": false, "orePips": 2, "oreLabel": "2 / 8 Ore \u00b7 Active Forest Biome", "heroLabel": "Melee Terrarian (20 HP) \u00b7 Day Buff Active", "zones": {"hero": {"cls": "active", "status": "Melee Terrarian (20 HP) \u00b7 Dig & Forge (+1 Ore)"}, "biome": {"cls": "active", "status": "Surface Forest (+1 Ore \u00b7 Day NPC Discount)"}, "boss": {"cls": "", "status": "Town NPC: The Guide tutoring early Weapon"}}, "cap": "Step 01 (Excavate & Establish): Zero dead land draws. Your Active Biome generates reliable Ore every turn while Day buffs Town NPCs like The Guide."}, {"step": "02", "turn": "DEPTH 2 \u00b7 UNDERGROUND (NIGHTFALL)", "depthLevel": 2, "isNight": true, "orePips": 4, "oreLabel": "4 / 8 Ore \u00b7 Glowing Mushroom Biome", "heroLabel": "Night's Edge Equipped (+4 ATK \u00b7 Dark Cleave)", "zones": {"hero": {"cls": "claimed", "status": "Melee Terrarian + Night's Edge (+4 ATK)"}, "biome": {"cls": "active", "status": "Glowing Mushroom (+2 Ore & Heal 1 HP)"}, "boss": {"cls": "contested", "status": "Eye of Cthulhu (5 ATK / 9 HP) \u00b7 Nightfall Ambush!"}}, "cap": "Step 02 (Descend & Forge): Advance your Depth Dial to Depth 2 Underground. Swap into Glowing Mushroom for +2 Ore, forge Night's Edge onto your Hero, and brace for Nightfall Bosses."}, {"step": "03", "turn": "DEPTH 3 \u00b7 CAVERN & DUNGEON (NIGHT)", "depthLevel": 3, "isNight": true, "orePips": 6, "oreLabel": "6 / 8 Ore \u00b7 High-Yield Cavern Veins", "heroLabel": "Skeletron & Queen Bee Arena Clash", "zones": {"hero": {"cls": "contested", "status": "Ranged Terrarian (18 HP) \u00b7 Minishark Volley (-1 Ore)"}, "biome": {"cls": "claimed", "status": "Jungle Hive \u00b7 Queen Bee Swarm Active"}, "boss": {"cls": "contested", "status": "Skeletron (7 ATK / 10 HP) exhausting opposing NPCs."}}, "cap": "Step 03 (Biome Tug-of-War & Boss Combat): Control the Active Biome to fuel multi-card combos while Dungeon and Jungle Bosses shatter opposing defenses."}, {"step": "04", "turn": "DEPTH 4 \u00b7 UNDERWORLD CLIMAX", "depthLevel": 4, "isNight": true, "orePips": 8, "oreLabel": "8 / 8 Ore \u00b7 Underworld Peak", "heroLabel": "Wall of Flesh (8 ATK / 9 HP) \u00b7 Pre-Hardmode Finisher", "zones": {"hero": {"cls": "claimed", "status": "Geared Terrarian Hero \u00b7 Lethal Push"}, "biome": {"cls": "contested", "status": "Surface Biomes Banished \u00b7 Underworld Locked"}, "boss": {"cls": "claimed", "status": "Wall of Flesh (8 ATK / 9 HP) \u00b7 Drop Enemy Hero to 0 HP."}}, "cap": "Step 04 (Underworld Climax & Victory): Reach Depth 4 Underworld to unleash the Wall of Flesh, banish Surface Biomes, and reduce the opposing Terrarian Hero to 0 HP to win."}];

var VARIANT_MODES = {
  ladder: [
    {key:'guide_norm', title:'The Guide', sub:'Tier 01 · Normal'},
    {key:'eye_foil', title:'Eye of Cthulhu', sub:'Tier 02 · Holo Foil'},
    {key:'truffle_fa', title:'The Truffle', sub:'Tier 03 · Full Art'},
    {key:'eye_bloodmoon', title:'Eye of Cthulhu', sub:'Tier 04 · Blood Moon'},
    {key:'skeletron_ink', title:'Skeletron', sub:'Tier 05 · Ink Variant'},
    {key:'dryad_pixel', title:'The Dryad', sub:'Tier 06 · Pixel Variant'}
  ],
  chases: [
    {key:'eye_foil', title:'Eye of Cthulhu', sub:'Holographic Foil · 014/120'},
    {key:'eye_bloodmoon', title:'Eye of Cthulhu', sub:'Blood Moon Chase · 014/120'},
    {key:'dryad_pixel', title:'The Dryad', sub:'Pixel Variant · 022/120'},
    {key:'queen_bee', title:'Queen Bee', sub:'24K Gold · 051/120'},
    {key:'wall_of_flesh', title:'Wall of Flesh', sub:'Serialized /100 · 088/120'}
  ],
  framed: [
    {key:'guide_norm', title:'The Guide', sub:'Framed Base · 001/120'},
    {key:'eye_norm', title:'Eye of Cthulhu', sub:'Framed Base · 014/120'},
    {key:'dryad_norm', title:'The Dryad', sub:'Framed Base · 022/120'},
    {key:'skeletron_norm', title:'Skeletron', sub:'Framed Base · 068/120'},
    {key:'truffle_norm', title:'The Truffle', sub:'Framed Base · 095/120'}
  ],
  fullart: [
    {key:'guide_fa', title:'The Guide', sub:'Full Art · 001/120'},
    {key:'eye_fa', title:'Eye of Cthulhu', sub:'Full Art · 014/120'},
    {key:'dryad_fa', title:'The Dryad', sub:'Full Art · 022/120'},
    {key:'skeletron_fa', title:'Skeletron', sub:'Full Art · 068/120'},
    {key:'truffle_fa', title:'The Truffle', sub:'Full Art · 095/120'}
  ],
  ink: [
    {key:'guide_ink', title:'The Guide', sub:'Ink Variant · 001/120'},
    {key:'eye_ink', title:'Eye of Cthulhu', sub:'Ink Variant · 014/120'},
    {key:'dryad_ink', title:'The Dryad', sub:'Ink Variant · 022/120'},
    {key:'skeletron_ink', title:'Skeletron', sub:'Ink Variant · 068/120'},
    {key:'truffle_ink', title:'The Truffle', sub:'Ink Variant · 095/120'}
  ]
};

var rarFigs = [].slice.call(document.querySelectorAll('#rar-grid figure'));
function selectCard(key){
  var d = CARDS[key]; if(!d) return;
  rarFigs.forEach(function(f){ f.classList.toggle('active', f.getAttribute('data-card') === key); });
  var isClassic = (key === 'eater' || key === 'queen_bee' || key === 'wall_of_flesh');
  document.getElementById('ci-lbl-cost').textContent = 'Cost:';
  document.getElementById('ci-lbl-atk').textContent = 'ATK:';
  document.getElementById('ci-lbl-hp').textContent = 'HP:';
  document.getElementById('ci-lbl-depth').textContent = 'Depth:';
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
function setVariantMode(mode){
  var list = VARIANT_MODES[mode]; if(!list) return;
  [].slice.call(document.querySelectorAll('.vtab')).forEach(function(b){
    var on = b.getAttribute('data-vmode') === mode;
    b.classList.toggle('active', on);
    b.setAttribute('aria-selected', on ? 'true' : 'false');
  });
  var grid = document.getElementById('rar-grid');
  if(grid) grid.classList.toggle('five', list.length === 5);
  rarFigs.forEach(function(fig, idx){
    var item = list[idx];
    if(!item){ fig.style.display = 'none'; return; }
    fig.style.display = '';
    var d = CARDS[item.key];
    fig.setAttribute('data-card', item.key); fig.classList.toggle('is-foil', item.key === 'eye_foil');
    var img = fig.querySelector('img');
    if(img && d){ img.src = d.img; img.alt = d.name + ' Terraria TCG card'; }
    var cap = fig.querySelector('figcaption');
    if(cap){ cap.innerHTML = '<b>' + item.title + '</b><i>' + item.sub + '</i>'; }
  });
  selectCard(mode === 'ladder' ? 'eye_bloodmoon' : (list[1] ? list[1].key : list[0].key));
}
[].slice.call(document.querySelectorAll('.vtab')).forEach(function(btn){
  btn.addEventListener('click', function(){ setVariantMode(btn.getAttribute('data-vmode')); });
});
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
selectCard('eye_bloodmoon');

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

/* Terraria TCG Vol. 1 treatment showcase (added on vol1-main-deck-update) */
(function(){
  var CHARS = {
    guide: {slug:"01-the-guide", name:"The Guide", faction:"Forest Biome", role:"Town NPC", cost:"2 Ore", atk:"3 ATK", hp:"5 HP", depth:"Depth 1", a1:"Guiding Light", t1:"Day: Look at the top 3 cards of your deck and add 1 Weapon or Biome to your hand.", a2:"Flaming Arrow", t2:"Exhaust: Deal 2 damage to an opposing unit or Boss.", num:"001/120"},
    eye: {slug:"02-eye-of-cthulhu", name:"Eye of Cthulhu", faction:"Nightfall", role:"Boss", cost:"5 Ore", atk:"5 ATK", hp:"9 HP", depth:"Depth 2", a1:"Swarm Attack", t1:"Nightfall: Summon two 1/1 Servant tokens with Intercept.", a2:"Rapid Dash", t2:"Attack: Deal +3 ATK burst damage if your opponent controls no Biome.", num:"014/120"},
    dryad: {slug:"03-the-dryad", name:"The Dryad", faction:"Forest & Hallow", role:"NPC", cost:"3 Ore", atk:"4 ATK", hp:"6 HP", depth:"Depth 1", a1:"Dryad's Blessing", t1:"Your Town NPCs and Hero gain +1 HP at the start of each Day.", a2:"Purifying Roots", t2:"Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.", num:"022/120"},
    skeletron: {slug:"04-skeletron", name:"Skeletron", faction:"Dungeon", role:"Cursed Boss", cost:"6 Ore", atk:"7 ATK", hp:"10 HP", depth:"Depth 3", a1:"Hand Sweep", t1:"Attack: Deal 3 damage to up to two opposing Town NPCs or units.", a2:"Spinning Skull", t2:"Nightfall: Exhaust 1 opposing blocker and deal 2 damage to the opposing Hero.", num:"068/120"},
    truffle: {slug:"05-the-truffle", name:"The Truffle", faction:"Mushroom", role:"Hardmode", cost:"4 Ore", atk:"3 ATK", hp:"6 HP", depth:"Depth 2", a1:"Shroomite Spores", t1:"Glowing Mushroom Biome: Generate +1 Ore at the start of your turn.", a2:"Fungi Shield", t2:"Intercept: Prevent 2 combat damage and restore 1 HP to an ally.", num:"095/120"}
  };
  var TREATS = {
    'full-art':  {label:'Full Art',      desc:'Full Art: edge to edge painted scenes with the card frame carried by the art itself.'},
    'half-art':  {label:'Half Art',      desc:'Half Art: illustrated art window above a clear rules panel, framed in each faction color.'},
    'comic-alt': {label:'Comic Alt Art', desc:'Comic Alt Art: black and white comic book inks with bold outlines, halftone shading and panel energy.'},
    'pixel-alt': {label:'Pixel Alt Art', desc:"Pixel Alt Art: a tribute to Terraria's pixel roots, with the same scenes redrawn in chunky pixel art."}
  };
  var ORDER = ['full-art','half-art','comic-alt','pixel-alt'];
  var grid = document.getElementById('v1-grid');
  if(!grid) return;
  var desc = document.getElementById('v1-desc');
  var tabs = [].slice.call(document.querySelectorAll('.v1tab'));
  var figs = [].slice.call(grid.querySelectorAll('.v1-card'));
  var current = 'full-art';

  function set(id, txt){ var el = document.getElementById(id); if(el) el.textContent = txt; }

  function buildAll(){
    if(grid.getAttribute('data-built-all')) return;
    ORDER.forEach(function(t){
      figs.forEach(function(f){
        var key = f.getAttribute('data-v1'), c = CHARS[key];
        var n = f.cloneNode(true);
        n.setAttribute('data-treat', t);
        var img = n.querySelector('img');
        img.src = 'assets/vol1/' + t + '-' + c.slug + '.jpg?v=104';
        img.alt = c.name + ' ' + TREATS[t].label + ', Terraria TCG Vol. 1';
        img.loading = 'lazy';
        n.querySelector('figcaption i').textContent = c.faction + ' \u00b7 ' + TREATS[t].label;
        grid.appendChild(n);
        bindCard(n);
      });
    });
    grid.setAttribute('data-built-all', '1');
  }

  function setTreat(t){
    current = t;
    tabs.forEach(function(b){
      var on = b.getAttribute('data-treat') === t;
      b.classList.toggle('active', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    if(t === 'all'){
      buildAll();
      grid.classList.add('all');
      grid.setAttribute('data-treat', 'all');
      figs.forEach(function(f){ f.style.display = 'none'; });
      if(desc) desc.textContent = 'All 20 Vol. 1 cards, grouped by treatment: Full Art, Half Art, Comic Alt Art and Pixel Alt Art.';
      return;
    }
    grid.classList.remove('all');
    grid.setAttribute('data-treat', t);
    figs.forEach(function(f){
      f.style.display = '';
      var c = CHARS[f.getAttribute('data-v1')];
      var img = f.querySelector('img');
      img.src = 'assets/vol1/' + t + '-' + c.slug + '.jpg?v=104';
      img.alt = c.name + ' ' + TREATS[t].label + ', Terraria TCG Vol. 1';
      f.querySelector('figcaption i').textContent = c.faction + ' \u00b7 ' + TREATS[t].label;
      f.setAttribute('data-treat', t);
    });
    if(desc) desc.textContent = TREATS[t].desc;
  }
  tabs.forEach(function(b){ b.addEventListener('click', function(){ setTreat(b.getAttribute('data-treat')); }); });

  function inspect(key, t){
    var c = CHARS[key]; if(!c) return;
    var tl = TREATS[t].label;
    [].slice.call(document.querySelectorAll('#rar-grid figure')).forEach(function(f){ f.classList.remove('active'); });
    [].slice.call(document.querySelectorAll('[data-v1]')).forEach(function(f){
      var ft = f.getAttribute('data-treat') || (f.closest('.v1-grid') ? f.closest('.v1-grid').getAttribute('data-treat') : null);
      f.classList.toggle('active', f.getAttribute('data-v1') === key && ft === t);
    });
    set('ci-lbl-cost', 'Cost:'); set('ci-lbl-atk', 'ATK:'); set('ci-lbl-hp', 'HP:'); set('ci-lbl-depth', 'Depth:');
    set('ci-tier', 'Vol. 1 \u00b7 ' + tl);
    set('ci-rarity', tl + ' \u00b7 Vol. 1 ' + c.num);
    set('ci-role', c.faction + ' \u00b7 ' + c.role);
    set('ci-name', c.name);
    set('ci-cost', c.cost);
    set('ci-atk', c.atk); set('ci-hp', c.hp); set('ci-depth', c.depth);
    set('ci-trig-t', c.a1 + ' & ' + c.a2);
    set('ci-trig-p', c.a1 + ': ' + c.t1 + ' ' + c.a2 + ': ' + c.t2);
    set('ci-lore-p', c.name + ' in the Vol. 1 ' + tl + ' treatment, printed as Terraria TCG ' + c.num + ' (' + c.faction + ' \u00b7 ' + c.depth + ').');
  }
  function bindCard(el){
    function go(){
      var t = el.getAttribute('data-treat');
      if(!t){ var g = el.closest('.v1-grid'); t = g ? g.getAttribute('data-treat') : 'full-art'; }
      if(t === 'all') t = 'full-art';
      inspect(el.getAttribute('data-v1'), t);
    }
    el.addEventListener('click', go);
    el.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); go(); } });
  }
  figs.forEach(bindCard);
  [].slice.call(document.querySelectorAll('.v1c-cell')).forEach(bindCard);
  [].slice.call(document.querySelectorAll('#rar-grid figure')).forEach(function(f){
    f.addEventListener('click', function(){
      [].slice.call(document.querySelectorAll('[data-v1]')).forEach(function(v){ v.classList.remove('active'); });
    });
  });
  setTreat('full-art');
})();
