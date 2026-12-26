#!/usr/bin/env python3
"""Terraria TCG v9.4 — 2027 Flagship TCG Card Frame & Typography Renderer (750x1050 Retina PNGs)."""
import http.server, socketserver, threading, shutil, os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path("/workspace/terraria-tcg-pitch-deck")
OUT = ROOT / "assets/cards_v9"
OUT.mkdir(parents=True, exist_ok=True)

CARDS = [
    {
        "file": "tier-1-normal.png",
        "tier": "normal",
        "name": "Eye of Cthulhu",
        "type_line": "BOSS · NIGHT TERRARIAN",
        "badge": "NIGHT BOSS",
        "accent": "#e11d48",
        "accent2": "#fb7185",
        "cost": "4",
        "atk": "5",
        "hp": "5",
        "keyword": "NIGHTFALL",
        "kw_color": "#be123c",
        "rules": "When this boss enters during Night, draw 1 card. At 2 HP or less, it gains <b>+2 ATK</b> and <b>Swift</b>.",
        "art": "assets/art-eye-of-cthulhu.jpg",
        "num": "014/120 · RARE",
        "pip": "#cbd5e1",
    },
    {
        "file": "tier-2-foil.png",
        "tier": "foil",
        "name": "Night's Edge",
        "type_line": "FORGED RELIC · BLADE",
        "badge": "FORGED RELIC",
        "accent": "#a855f7",
        "accent2": "#38bdf8",
        "cost": "3",
        "atk": "+3",
        "hp": "+1",
        "keyword": "FORGE",
        "kw_color": "#7e22ce",
        "rules": "Equip to a Terrarian Hero. Equipped Hero gains <b>+3 ATK</b> and deals <b>2 cleave damage</b> to an adjacent foe.",
        "art": "assets/art-nights-edge.jpg",
        "num": "078/120 · PRISMATIC FOIL",
        "pip": "#c084fc",
    },
    {
        "file": "tier-3-fullart.png",
        "tier": "fullart",
        "name": "Eater of Worlds",
        "type_line": "BOSS · CORRUPTION LEVIATHAN",
        "badge": "CORRUPTION",
        "accent": "#9333ea",
        "accent2": "#22d3ee",
        "cost": "6",
        "atk": "7",
        "hp": "6",
        "keyword": "ENRAGE",
        "kw_color": "#6b21a8",
        "rules": "Whenever Eater of Worlds takes non-lethal damage, create a <b>2/2 Segment</b> token in your frontline.",
        "art": "assets/art-eater-of-worlds.jpg",
        "num": "126/120 · FULL ART",
        "pip": "#2dd4bf",
    },
    {
        "file": "tier-4-gold.png",
        "tier": "gold",
        "name": "Queen Bee",
        "type_line": "BOSS · JUNGLE SOVEREIGN",
        "badge": "JUNGLE BOSS",
        "accent": "#f59e0b",
        "accent2": "#fde047",
        "cost": "5",
        "atk": "6",
        "hp": "6",
        "keyword": "SWIFT",
        "kw_color": "#b45309",
        "rules": "On attack, summon two <b>1/1 Stinger</b> tokens. Whenever a Jungle ally attacks, restore <b>1 HP</b> to Queen Bee.",
        "art": "assets/art-queen-bee.jpg",
        "num": "134/120 · GOLD ETCHED",
        "pip": "#facc15",
    },
    {
        "file": "tier-5-serialized.png",
        "tier": "serialized",
        "name": "Wall of Flesh",
        "type_line": "BOSS · UNDERWORLD TITAN",
        "badge": "UNDERWORLD",
        "accent": "#ea580c",
        "accent2": "#fbbf24",
        "cost": "7",
        "atk": "8",
        "hp": "9",
        "keyword": "UNDERWORLD SURGE",
        "kw_color": "#c2410c",
        "rules": "Enters triggering <b>Hardmode</b>. All enemy units lose 1 HP at end of turn. Your Ore generation doubles.",
        "art": "assets/art-wall-of-flesh.jpg",
        "num": "140/120 · SERIALIZED CHASE",
        "serial": "001 / 100",
        "pip": "#fbbf24",
    },
    {
        "file": "tier-6-vg-altart.png",
        "tier": "vg_altart",
        "name": "Skeletron",
        "type_line": "BOSS · PIXEL HERITAGE ALT-ART",
        "badge": "VG ALT-ART",
        "accent": "#10b981",
        "accent2": "#a78bfa",
        "cost": "5",
        "atk": "6",
        "hp": "6",
        "keyword": "NIGHTFALL",
        "kw_color": "#059669",
        "rules": "Guards the Dungeon Gate. Opponents cannot play Relics costing 4 or less while Skeletron is ready.",
        "art": "assets/art-journeys-night.jpg",
        "sprite": "assets/sprites/sprite-skeletron.png",
        "num": "148/120 · VIDEO GAME ALT-ART",
        "pip": "#34d399",
    },
    {
        "file": "card-solar-vanguard.png",
        "tier": "foil",
        "name": "Solar Vanguard",
        "type_line": "TERRARIAN HERO · SOLAR CLASS",
        "badge": "SOLAR CLASS",
        "accent": "#f97316",
        "accent2": "#fde047",
        "cost": "5",
        "atk": "6",
        "hp": "6",
        "keyword": "SOLAR FLARE",
        "kw_color": "#ea580c",
        "rules": "Enters with <b>Shield 2</b>. When Solar Vanguard blocks or attacks, deal <b>2 Solar damage</b> to the opposing lane.",
        "art": "assets/art-hero-solar.jpg",
        "num": "004/120 · SUPER RARE",
        "pip": "#fb923c",
    },
    {
        "file": "card-shadow-seeker.png",
        "tier": "normal",
        "name": "Shadow Seeker",
        "type_line": "TERRARIAN HERO · RANGER",
        "badge": "SHADOW CLASS",
        "accent": "#8b5cf6",
        "accent2": "#c4b5fd",
        "cost": "4",
        "atk": "5",
        "hp": "4",
        "keyword": "SWIFT",
        "kw_color": "#6d28d9",
        "rules": "May attack the turn it enters. When Shadow Seeker defeats a Boss or Hero, mine <b>+1 Ore</b>.",
        "art": "assets/art-hero-seeker.jpg",
        "num": "019/120 · RARE",
        "pip": "#a78bfa",
    },
    {
        "file": "card-the-guide.png",
        "tier": "normal",
        "name": "The Guide",
        "type_line": "TOWN NPC · FOREST MENTOR",
        "badge": "TOWN NPC",
        "accent": "#22c55e",
        "accent2": "#86efac",
        "cost": "2",
        "atk": "2",
        "hp": "4",
        "keyword": "MENTOR",
        "kw_color": "#15803d",
        "rules": "Once per turn, look at the top 3 cards of your deck. Reveal a <b>Relic</b> or <b>Biome</b> and add it to your hand.",
        "art": "assets/art-the-guide.jpg",
        "num": "001/120 · UNCOMMON",
        "pip": "#4ade80",
    },
    {
        "file": "card-glowing-mushroom.png",
        "tier": "fullart",
        "name": "Glowing Mushroom",
        "type_line": "BIOME · UNDERGROUND CAVERN",
        "badge": "BIOME",
        "accent": "#0ea5e9",
        "accent2": "#38bdf8",
        "cost": "0",
        "atk": "",
        "hp": "",
        "biome_yield": "+2 ORE",
        "keyword": "BIOME",
        "kw_color": "#0369a1",
        "rules": "Exhaust: Add <b>2 Blue Ore</b> to your reserve. Underground Heroes you control gain <b>+1 HP</b>.",
        "art": "assets/art-glowing-mushrooms.jpg",
        "num": "109/120 · BIOME",
        "pip": "#38bdf8",
    },
]

def card_html(c, port):
    tier = c["tier"]
    art_url = f"http://127.0.0.1:{port}/{c['art']}"
    sprite_html = ""
    if c.get("sprite"):
        sp_url = f"http://127.0.0.1:{port}/{c['sprite']}"
        sprite_html = f'''
        <div class="vg-stage">
          <div class="vg-grid"></div>
          <div class="vg-aura"></div>
          <img class="vg-sprite" src="{sp_url}" alt="">
          <div class="vg-tag">PIXEL HERITAGE EDITION</div>
        </div>'''

    serial_html = ""
    if c.get("serial"):
        serial_html = f'''
        <div class="serial-plate">
          <span class="ser-lbl">SERIALIZED</span>
          <span class="ser-val">{c["serial"]}</span>
        </div>'''

    stats_html = ""
    if c.get("atk") and c.get("hp"):
        stats_html = f'''
        <div class="stats-cluster">
          <div class="stat-badge stat-atk">
            <span class="st-lbl">ATK</span>
            <span class="st-val">{c["atk"]}</span>
          </div>
          <div class="stat-badge stat-hp">
            <span class="st-lbl">HP</span>
            <span class="st-val">{c["hp"]}</span>
          </div>
        </div>'''
    elif c.get("biome_yield"):
        stats_html = f'''
        <div class="stats-cluster">
          <div class="stat-badge stat-ore">
            <span class="st-lbl">YIELD</span>
            <span class="st-val">{c["biome_yield"]}</span>
          </div>
        </div>'''

    return f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800;900&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 750px; height: 1050px; background: transparent; overflow: hidden; font-family: 'Space Grotesk', system-ui, sans-serif; }}
  .card {{
    position: relative; width: 750px; height: 1050px; border-radius: 36px; overflow: hidden;
    background: #060a14;
    --acc: {c["accent"]};
    --acc2: {c["accent2"]};
    --kw: {c["kw_color"]};
  }}
  /* Full-bleed edge-to-edge art */
  .art {{
    position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;
    object-position: center 22%;
    transform: scale(1.03);
    filter: contrast(1.06) saturate(1.12);
  }}
  .tier-vg_altart .art {{ filter: brightness(0.65) saturate(1.25) contrast(1.1); }}

  /* Subtle top + bottom atmospheric readability gradients (no opaque 90s boxes!) */
  .vignette {{
    position: absolute; inset: 0;
    background:
      linear-gradient(180deg, rgba(4,8,18,0.62) 0%, rgba(4,8,18,0.08) 18%, rgba(4,8,18,0) 48%, rgba(4,8,18,0.38) 68%, rgba(4,8,18,0.92) 100%);
  }}
  .tier-fullart .vignette {{
    background:
      linear-gradient(180deg, rgba(4,8,18,0.48) 0%, rgba(4,8,18,0) 16%, rgba(4,8,18,0) 56%, rgba(4,8,18,0.30) 74%, rgba(4,8,18,0.84) 100%);
  }}

  /* Tier-specific holographic & gold-etched foil overlays */
  .holo {{ position: absolute; inset: 0; pointer-events: none; }}
  .tier-foil .holo {{
    background:
      linear-gradient(125deg,
        rgba(56,189,248,0) 12%,
        rgba(56,189,248,0.22) 26%,
        rgba(192,132,252,0.28) 38%,
        rgba(253,224,71,0.22) 50%,
        rgba(52,211,153,0.22) 62%,
        rgba(56,189,248,0) 78%);
    mix-blend-mode: screen;
  }}
  .tier-gold .holo {{
    background:
      linear-gradient(132deg,
        rgba(253,224,71,0) 10%,
        rgba(253,224,71,0.24) 30%,
        rgba(245,158,11,0.14) 48%,
        rgba(254,240,138,0.28) 64%,
        rgba(245,158,11,0) 82%);
    mix-blend-mode: screen;
  }}
  .tier-serialized .holo {{
    background:
      linear-gradient(120deg,
        rgba(251,191,36,0) 8%,
        rgba(251,146,60,0.28) 25%,
        rgba(253,224,71,0.32) 40%,
        rgba(244,63,94,0.24) 56%,
        rgba(251,191,36,0.26) 72%,
        rgba(251,191,36,0) 88%);
    mix-blend-mode: screen;
  }}
  .tier-vg_altart .holo {{
    background:
      linear-gradient(135deg, rgba(16,185,129,0.22) 0%, rgba(167,139,250,0.16) 50%, rgba(56,189,248,0.22) 100%);
    mix-blend-mode: screen;
  }}

  /* 2027 Ultra-Thin Chamfered Metallic Hairline Frame (NO thick 90s boxes!) */
  .frame-svg {{ position: absolute; inset: 0; width: 750px; height: 1050px; pointer-events: none; z-index: 6; }}

  /* VG Alt-Art center stage */
  .vg-stage {{
    position: absolute; inset: 95px 36px 350px 36px; z-index: 4;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
  }}
  .vg-grid {{
    position: absolute; inset: 0; border-radius: 22px;
    background-image:
      linear-gradient(rgba(52,211,153,0.12) 1px, transparent 1px),
      linear-gradient(90deg, rgba(52,211,153,0.12) 1px, transparent 1px);
    background-size: 28px 28px;
    mask-image: radial-gradient(circle at 50% 48%, black 30%, transparent 78%);
  }}
  .vg-aura {{
    position: absolute; width: 420px; height: 420px; border-radius: 50%;
    background: radial-gradient(circle, rgba(167,139,250,0.42) 0%, rgba(16,185,129,0.22) 45%, transparent 72%);
    filter: blur(18px);
  }}
  .vg-sprite {{
    position: relative; width: 410px; height: 410px; object-fit: contain;
    image-rendering: pixelated;
    filter: drop-shadow(0 18px 28px rgba(0,0,0,0.75)) drop-shadow(0 0 24px rgba(167,139,250,0.55));
  }}
  .vg-tag {{
    position: relative; margin-top: 8px; padding: 6px 16px; border-radius: 999px;
    background: rgba(6,16,28,0.82); border: 1.5px solid rgba(52,211,153,0.75);
    color: #6ee7b7; font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 14px; letter-spacing: 0.18em;
  }}

  /* Top Asymmetric HUD */
  .top-hud {{
    position: absolute; top: 28px; left: 28px; right: 28px; z-index: 8;
    display: flex; align-items: flex-start; justify-content: space-between;
  }}
  .cost-hex {{
    position: relative; width: 88px; height: 96px;
    display: flex; align-items: center; justify-content: center;
    filter: drop-shadow(0 10px 20px rgba(0,0,0,0.65));
  }}
  .cost-hex svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .cost-num {{
    position: relative; z-index: 2;
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 46px; line-height: 1;
    color: #ffffff; text-shadow: 0 3px 10px rgba(0,0,0,0.65);
  }}
  .tier-gold .cost-num, .tier-serialized .cost-num {{
    background: linear-gradient(180deg, #fffbeb 0%, #fde047 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }}

  .top-right {{ display: flex; flex-direction: column; align-items: flex-end; gap: 10px; }}
  .biome-pill {{
    display: inline-flex; align-items: center; gap: 10px;
    padding: 10px 20px; border-radius: 999px;
    background: rgba(8, 13, 24, 0.76);
    backdrop-filter: blur(14px);
    border: 1.5px solid rgba(255,255,255,0.22);
    box-shadow: 0 8px 24px rgba(0,0,0,0.45);
  }}
  .tier-gold .biome-pill, .tier-serialized .biome-pill {{
    border-color: rgba(253,224,71,0.65);
    background: rgba(24, 16, 6, 0.78);
  }}
  .biome-dot {{
    width: 11px; height: 11px; border-radius: 50%;
    background: var(--acc2); box-shadow: 0 0 12px var(--acc2);
  }}
  .biome-txt {{
    font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 16px;
    letter-spacing: 0.16em; color: #f8fafc; text-transform: uppercase;
  }}

  /* Metallic Stamped Serial Plate (Tier 5 Serialized) */
  .serial-plate {{
    display: inline-flex; flex-direction: column; align-items: center;
    padding: 8px 18px 9px; border-radius: 10px;
    background: linear-gradient(145deg, #fef08a 0%, #eab308 42%, #a16207 78%, #fde047 100%);
    border: 1.5px solid #fffbeb;
    box-shadow: 0 10px 24px rgba(0,0,0,0.65), inset 0 1px 1px rgba(255,255,255,0.85);
  }}
  .ser-lbl {{
    font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 11px;
    letter-spacing: 0.22em; color: #451a03;
  }}
  .ser-val {{
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 26px; line-height: 1.05;
    letter-spacing: 0.06em; color: #1c0a00;
  }}

  /* Lower-Third Floating Frosted Translucent Glass Panel (2027 Flagship Core) */
  .glass-panel {{
    position: absolute; left: 26px; right: 26px; bottom: 56px; z-index: 8;
    padding: 22px 26px 26px;
    border-radius: 22px;
    background: linear-gradient(180deg, rgba(10, 16, 30, 0.72) 0%, rgba(6, 10, 20, 0.88) 100%);
    backdrop-filter: blur(18px) saturate(1.35);
    border: 1.5px solid rgba(255, 255, 255, 0.16);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.22);
  }}
  .tier-fullart .glass-panel {{
    background: linear-gradient(180deg, rgba(8, 14, 26, 0.54) 0%, rgba(5, 9, 18, 0.76) 100%);
    border-color: rgba(45, 212, 191, 0.34);
  }}
  .tier-gold .glass-panel {{
    background: linear-gradient(180deg, rgba(22, 16, 8, 0.74) 0%, rgba(12, 9, 4, 0.90) 100%);
    border: 1.5px solid rgba(253, 224, 71, 0.55);
    box-shadow: 0 16px 40px rgba(0,0,0,0.62), inset 0 1px 0 rgba(254, 240, 138, 0.45);
  }}
  .tier-serialized .glass-panel {{
    background: linear-gradient(180deg, rgba(26, 10, 10, 0.74) 0%, rgba(12, 6, 8, 0.90) 100%);
    border: 1.5px solid rgba(251, 191, 36, 0.65);
    box-shadow: 0 16px 40px rgba(0,0,0,0.65), inset 0 1px 0 rgba(253, 224, 71, 0.48);
  }}
  .tier-foil .glass-panel {{
    border-color: rgba(192, 132, 252, 0.45);
  }}

  /* Accent hairline bar on top edge of glass panel */
  .glass-panel::before {{
    content: ""; position: absolute; top: -1px; left: 26px; right: 26px; height: 2.5px;
    background: linear-gradient(90deg, transparent, var(--acc2), var(--acc), transparent);
    border-radius: 2px;
  }}

  .title-row {{ display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }}
  .card-name {{
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 40px; line-height: 1.05;
    letter-spacing: -0.015em; color: #ffffff;
    text-shadow: 0 2px 12px rgba(0,0,0,0.55);
  }}
  .tier-gold .card-name, .tier-serialized .card-name {{
    background: linear-gradient(180deg, #fffbeb 0%, #fde047 65%, #f59e0b 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }}
  .type-line {{
    margin-top: 4px;
    font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 14px;
    letter-spacing: 0.18em; color: rgba(226, 232, 240, 0.72); text-transform: uppercase;
  }}
  .tier-gold .type-line, .tier-serialized .type-line {{ color: rgba(253, 224, 71, 0.85); }}

  .kw-row {{ margin-top: 14px; display: flex; align-items: center; gap: 10px; }}
  .kw-pill {{
    display: inline-flex; align-items: center;
    padding: 5px 14px;
    background: linear-gradient(135deg, var(--kw), var(--acc));
    clip-path: polygon(8px 0, 100% 0, calc(100% - 8px) 100%, 0 100%);
    font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 14px;
    letter-spacing: 0.14em; color: #ffffff; text-transform: uppercase;
    box-shadow: 0 4px 12px rgba(0,0,0,0.35);
  }}

  .rules {{
    margin-top: 12px; padding-right: 12px; padding-bottom: 18px;
    font-family: 'Space Grotesk', sans-serif; font-weight: 500; font-size: 22px; line-height: 1.38;
    color: #f1f5f9;
  }}
  .rules b {{ color: #ffffff; font-weight: 700; }}

  /* Sculpted Modern Stat Emblems (Bottom-Right floating metallic shields) */
  .stats-cluster {{
    position: absolute; right: 34px; bottom: 28px; z-index: 10;
    display: flex; align-items: center; gap: 12px;
  }}
  .stat-badge {{
    position: relative; min-width: 96px; height: 64px; padding: 0 18px;
    display: flex; align-items: center; justify-content: center; gap: 8px;
    clip-path: polygon(12px 0, calc(100% - 12px) 0, 100% 50%, calc(100% - 12px) 100%, 12px 100%, 0 50%);
    box-shadow: 0 10px 24px rgba(0,0,0,0.65);
  }}
  .stat-atk {{
    background: linear-gradient(145deg, #fb923c 0%, #dc2626 55%, #7f1d1d 100%);
    border-top: 2px solid rgba(254,215,170,0.85);
  }}
  .stat-hp {{
    background: linear-gradient(145deg, #34d399 0%, #059669 55%, #064e3b 100%);
    border-top: 2px solid rgba(167,243,208,0.85);
  }}
  .stat-ore {{
    min-width: 146px;
    background: linear-gradient(145deg, #38bdf8 0%, #0284c7 55%, #0c4a6e 100%);
    border-top: 2px solid rgba(186,230,253,0.9);
  }}
  .tier-gold .stat-atk, .tier-serialized .stat-atk {{
    background: linear-gradient(145deg, #fde047 0%, #d97706 55%, #78350f 100%);
  }}
  .tier-gold .stat-hp, .tier-serialized .stat-hp {{
    background: linear-gradient(145deg, #fef08a 0%, #ca8a04 55%, #713f12 100%);
  }}
  .st-lbl {{
    font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 13px;
    letter-spacing: 0.12em; color: rgba(255,255,255,0.85);
  }}
  .st-val {{
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 32px; line-height: 1;
    color: #ffffff; text-shadow: 0 2px 6px rgba(0,0,0,0.45);
  }}
  .stat-ore .st-val {{ font-size: 24px; }}

  /* Refined Bottom Collector Strip */
  .collector-bar {{
    position: absolute; left: 32px; right: 260px; bottom: 18px; z-index: 9;
    display: flex; align-items: center; gap: 10px;
    font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 12px;
    letter-spacing: 0.14em; color: rgba(226, 232, 240, 0.72); text-transform: uppercase;
  }}
  .rarity-pip {{
    width: 10px; height: 10px; transform: rotate(45deg);
    background: {c["pip"]}; box-shadow: 0 0 10px {c["pip"]};
    flex-shrink: 0;
  }}
</style>
</head>
<body>
  <div class="card tier-{tier}">
    <img class="art" src="{art_url}" alt="">
    <div class="vignette"></div>
    <div class="holo"></div>
    {sprite_html}

    <!-- Sculpted 2027 Ultra-Thin Hairline Chamfered SVG Frame -->
    <svg class="frame-svg" viewBox="0 0 750 1050" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="fg" x1="0" y1="0" x2="750" y2="1050" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="{"#fef08a" if tier in ("gold","serialized") else ("#67e8f9" if tier=="foil" else ("#6ee7b7" if tier=="vg_altart" else "#e2e8f0"))}" stop-opacity="0.92"/>
          <stop offset="48%" stop-color="{"#f59e0b" if tier in ("gold","serialized") else ("#c084fc" if tier=="foil" else ("#a78bfa" if tier=="vg_altart" else "#64748b"))}" stop-opacity="0.55"/>
          <stop offset="100%" stop-color="{"#fde047" if tier in ("gold","serialized") else ("#38bdf8" if tier=="foil" else ("#34d399" if tier=="vg_altart" else "#cbd5e1"))}" stop-opacity="0.92"/>
        </linearGradient>
      </defs>
      {"" if tier == "fullart" else '''
      <path d="M 42 14 L 708 14 L 736 42 L 736 1008 L 708 1036 L 42 1036 L 14 1008 L 14 42 Z"
            stroke="url(#fg)" stroke-width="''' + ("3" if tier in ("gold","serialized") else "1.8") + '''" stroke-opacity="0.9"/>
      '''}
      {'''
      <path d="M 20 82 L 20 38 L 38 20 L 82 20 M 668 20 L 712 20 L 730 38 L 730 82 M 20 968 L 20 1012 L 38 1030 L 82 1030 M 668 1030 L 712 1030 L 730 1012 L 730 968"
            stroke="url(#fg)" stroke-width="2.6" stroke-linecap="round"/>
      ''' if tier == "fullart" else ('''
      <path d="M 48 22 L 702 22 L 728 48 L 728 1002 L 702 1028 L 48 1028 L 22 1002 L 22 48 Z"
            stroke="url(#fg)" stroke-width="1" stroke-opacity="0.45"/>
      <path d="M 14 90 L 14 42 L 42 14 L 90 14 M 660 14 L 708 14 L 736 42 L 736 90 M 14 960 L 14 1008 L 42 1036 L 90 1036 M 660 1036 L 708 1036 L 736 1008 L 736 960"
            stroke="#fef08a" stroke-width="4" stroke-linecap="square"/>
      ''' if tier in ("gold","serialized") else "")}
    </svg>

    <div class="top-hud">
      <div class="cost-hex">
        <svg viewBox="0 0 88 96" fill="none" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="hg" x1="0" y1="0" x2="88" y2="96" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="{"#fef08a" if tier in ("gold","serialized") else c["accent2"]}"/>
              <stop offset="100%" stop-color="{"#b45309" if tier in ("gold","serialized") else c["accent"]}"/>
            </linearGradient>
          </defs>
          <polygon points="44,3 83,25 83,71 44,93 5,71 5,25" fill="rgba(8,14,28,0.88)" stroke="url(#hg)" stroke-width="4"/>
          <polygon points="44,11 76,29 76,67 44,85 12,67 12,29" fill="url(#hg)" fill-opacity="0.26" stroke="rgba(255,255,255,0.28)" stroke-width="1"/>
        </svg>
        <span class="cost-num">{c["cost"]}</span>
      </div>
      <div class="top-right">
        <div class="biome-pill">
          <span class="biome-dot"></span>
          <span class="biome-txt">{c["badge"]}</span>
        </div>
        {serial_html}
      </div>
    </div>

    <div class="glass-panel">
      <div class="title-row">
        <div class="card-name">{c["name"]}</div>
      </div>
      <div class="type-line">{c["type_line"]}</div>
      <div class="kw-row">
        <span class="kw-pill">{c["keyword"]}</span>
      </div>
      <div class="rules">{c["rules"]}</div>
    </div>

    {stats_html}

    <div class="collector-bar">
      <span class="rarity-pip"></span>
      <span>{c["num"]} · TERRARIA TCG</span>
    </div>
  </div>
</body>
</html>'''

def digital_voucher_html(port):
    logo_url = f"http://127.0.0.1:{port}/assets/terraria-logo.png"
    bg_url = f"http://127.0.0.1:{port}/assets/art-crystal-caverns.jpg"
    return f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800;900&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 750px; height: 1050px; background: transparent; overflow: hidden; font-family: 'Space Grotesk', sans-serif; }}
  .card {{
    position: relative; width: 750px; height: 1050px; border-radius: 36px; overflow: hidden;
    background: #050a14;
  }}
  .bg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.34; filter: saturate(1.3); }}
  .grad {{
    position: absolute; inset: 0;
    background: radial-gradient(circle at 50% 28%, rgba(16,185,129,0.22), transparent 55%),
                linear-gradient(180deg, rgba(6,12,24,0.65) 0%, rgba(4,8,16,0.94) 100%);
  }}
  .frame {{
    position: absolute; inset: 16px; border-radius: 26px;
    border: 2px solid rgba(52,211,153,0.55);
    box-shadow: inset 0 0 40px rgba(16,185,129,0.14);
  }}
  .inner {{
    position: relative; z-index: 3; height: 100%; padding: 64px 54px;
    display: flex; flex-direction: column; align-items: center; justify-content: space-between; text-align: center;
  }}
  .eyebrow {{
    padding: 8px 20px; border-radius: 999px;
    background: rgba(16,185,129,0.14); border: 1.5px solid rgba(52,211,153,0.55);
    color: #6ee7b7; font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 15px; letter-spacing: 0.2em;
  }}
  .logo {{ width: 420px; filter: drop-shadow(0 12px 26px rgba(0,0,0,0.7)); margin-top: 14px; }}
  h1 {{
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 46px; line-height: 1.05;
    color: #ffffff; letter-spacing: -0.01em; margin-top: 10px;
  }}
  h1 span {{ color: #fde047; }}
  p {{ font-size: 22px; line-height: 1.45; color: #cbd5e1; max-width: 560px; }}
  .code-box {{
    width: 100%; padding: 28px 32px; border-radius: 20px;
    background: rgba(10, 18, 34, 0.82); backdrop-filter: blur(16px);
    border: 1.5px solid rgba(253, 224, 71, 0.55);
    box-shadow: 0 18px 40px rgba(0,0,0,0.55);
  }}
  .c-lbl {{
    font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 13px;
    letter-spacing: 0.22em; color: #fde047; margin-bottom: 10px;
  }}
  .c-val {{
    font-family: 'Outfit', sans-serif; font-weight: 900; font-size: 38px;
    letter-spacing: 0.16em; color: #ffffff;
  }}
  .foot {{
    font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 13px;
    letter-spacing: 0.16em; color: rgba(148,163,184,0.8);
  }}
</style>
</head>
<body>
  <div class="card">
    <img class="bg" src="{bg_url}" alt="">
    <div class="grad"></div>
    <div class="frame"></div>
    <div class="inner">
      <div class="eyebrow">PHYSICAL PACK INSERT · DIGITAL UNLOCK</div>
      <img class="logo" src="{logo_url}" alt="">
      <div>
        <h1>COSMETIC <span>VOUCHER</span></h1>
        <p style="margin-top:14px">Redeem in the Terraria TCG companion portal to unlock exclusive alternate card backs, sleeves, and Set 1 collector badges.</p>
      </div>
      <div class="code-box">
        <div class="c-lbl">SAMPLE REDEMPTION CODE</div>
        <div class="c-val">TRIA-2027-GOLD</div>
      </div>
      <div class="foot">1 CODE CARD PER BOOSTER PACK · SET 1 CONCEPT · TERRARIA TCG</div>
    </div>
  </div>
</body>
</html>'''

def main():
    os.chdir(ROOT)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chrome)
        ctx = browser.new_context(viewport={"width": 750, "height": 1050}, device_scale_factor=1)
        pg = ctx.new_page()
        for c in CARDS:
            pg.set_content(card_html(c, port), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(120)
            pg.screenshot(path=str(OUT / c["file"]), omit_background=True)
            print("Rendered:", c["file"])
        pg.set_content(digital_voucher_html(port), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(120)
        pg.screenshot(path=str(OUT / "card-digital-code.png"), omit_background=True)
        print("Rendered: card-digital-code.png")
        browser.close()
    httpd.shutdown()

    # Build a 6-tier close-up contact sheet (3x2) on deep slate background for visual inspection & Creative Studio audit
    tiers = ["tier-1-normal.png","tier-2-foil.png","tier-3-fullart.png","tier-4-gold.png","tier-5-serialized.png","tier-6-vg-altart.png"]
    CW, CH, PAD = 420, 588, 36
    sheet = Image.new("RGB", (CW*3 + PAD*4, CH*2 + PAD*3), (10, 15, 26))
    for i, fn in enumerate(tiers):
        im = Image.open(OUT / fn).convert("RGBA").resize((CW, CH), Image.LANCZOS)
        x = PAD + (i % 3) * (CW + PAD)
        y = PAD + (i // 3) * (CH + PAD)
        sheet.paste(im, (x, y), im)
    sheet.save(ROOT / "qa_renders/v94-cards-6tier-closeup.png")
    print("Saved qa_renders/v94-cards-6tier-closeup.png")

if __name__ == "__main__":
    main()
