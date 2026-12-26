import json
from pathlib import Path

ROOT = Path("/workspace/terraria-tcg-pitch-deck")
data = json.loads((ROOT / "scripts/v8_gameplay_data.json").read_text())

CSS = r"""/* Terraria: The Trading Card Game — Interactive Licensor Proposal (v9)
   Vibrant biome-driven editorial microsite engineered for mobile & desktop */
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800;900&family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --bg: #07141C;
  --bg-deep: #050E15;
  --surface: rgba(11, 28, 41, 0.82);
  --line-soft: rgba(255, 255, 255, 0.12);
  --text: #F5FAFD;
  --mute: #BCD2E0;
  --y: #FFD048;
  --y2: #C28212;
  --g: #2EE88A;
  --t: #2FE6DA;
  --b: #4CB0FF;
  --ep: #C87BFF;
  --fire: #FF6259;
  --display: 'Cinzel', Georgia, serif;
  --sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  --mono: 'JetBrains Mono', monospace;
  --radius: 18px;
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; background: var(--bg); color: var(--text); }
body {
  margin: 0;
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.58;
  color: var(--text);
  background: var(--bg);
  overflow-x: hidden;
  -webkit-font-smoothing: antialiased;
}
img { max-width: 100%; display: block; }
a { color: var(--y); text-decoration: none; }
a:hover { text-decoration: underline; }

.wrap { width: min(1220px, calc(100% - 36px)); margin: 0 auto; position: relative; z-index: 2; }

/* Sticky Top Nav */
.bar {
  position: fixed; top: 0; left: 0; right: 0; z-index: 80;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
  padding: 9px 24px;
  background: rgba(6, 17, 25, 0.86);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--line-soft);
}
.bar .brand { display: flex; align-items: center; gap: 12px; min-width: 0; }
.bar .brand img { height: 38px; width: auto; object-fit: contain; flex: none; }
.bar .brand .brand-full {
  font-size: 12px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase;
  color: #DCEBF5; white-space: nowrap;
}
.bar .brand .brand-short {
  display: none; font-size: 13px; font-weight: 900; letter-spacing: .11em; text-transform: uppercase;
  color: #FFFFFF; white-space: nowrap;
}
.bar nav.desktop-nav { display: flex; align-items: center; gap: 16px; }
.bar nav.desktop-nav a {
  font-size: 12px; font-weight: 800; letter-spacing: .09em; text-transform: uppercase;
  color: #DCEBF5; white-space: nowrap; transition: color .18s;
}
.bar nav.desktop-nav a:hover { color: var(--y); text-decoration: none; }
.nav-toggle {
  display: none; align-items: center; gap: 8px;
  padding: 8px 13px; border-radius: 10px;
  background: rgba(255,208,72,.14); border: 1px solid rgba(255,208,72,.42);
  color: #FFF4CC; font-family: var(--mono); font-size: 11px; font-weight: 800;
  letter-spacing: .11em; text-transform: uppercase; cursor: pointer; flex: none;
}
.nav-toggle .burger { display: grid; gap: 3.5px; width: 14px; }
.nav-toggle .burger i { display: block; height: 2px; border-radius: 2px; background: var(--y); transition: transform .2s, opacity .2s; }
.nav-toggle[aria-expanded="true"] .burger i:nth-child(1) { transform: translateY(5.5px) rotate(45deg); }
.nav-toggle[aria-expanded="true"] .burger i:nth-child(2) { opacity: 0; }
.nav-toggle[aria-expanded="true"] .burger i:nth-child(3) { transform: translateY(-5.5px) rotate(-45deg); }
.mobile-nav {
  position: fixed; top: 53px; left: 0; right: 0; z-index: 79;
  display: none; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px;
  padding: 14px 16px 18px;
  background: rgba(6, 17, 27, 0.96);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border-bottom: 1px solid rgba(255,208,72,.28);
  box-shadow: 0 22px 48px rgba(0,0,0,.62);
}
.mobile-nav.open { display: grid; }
.mobile-nav a {
  display: flex; align-items: center; justify-content: space-between;
  padding: 11px 13px; border-radius: 10px;
  background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.11);
  color: #EAF5FC; font-family: var(--mono); font-size: 11.5px; font-weight: 800;
  letter-spacing: .09em; text-transform: uppercase; text-decoration: none;
}
.mobile-nav a:hover, .mobile-nav a:active { background: rgba(255,208,72,.16); border-color: rgba(255,208,72,.45); color: var(--y); }
.mobile-nav a::after { content: "→"; color: var(--y); opacity: .75; }
.progress {
  position: absolute; left: 0; right: 0; bottom: -1px; height: 3px;
  background: linear-gradient(90deg, var(--g), var(--y), var(--ep), var(--t));
  transform-origin: left center; transform: scaleX(0);
}

/* Scroll Reveal */
.js .rv { opacity: 0; transform: translateY(24px); transition: opacity .6s cubic-bezier(.22,1,.36,1), transform .6s cubic-bezier(.22,1,.36,1); transition-delay: calc(var(--d, 0) * 80ms); }
.js .rv.in { opacity: 1; transform: none; }

/* Vibrant Biome Atmospheric Sections */
.s {
  padding: 96px 0; position: relative; overflow: hidden;
  border-top: 1px solid rgba(255,255,255,.08);
}
.s::before {
  content: ""; position: absolute; inset: 0; z-index: 0;
  background-size: cover; background-position: center;
  opacity: .22; pointer-events: none;
}
.s::after {
  content: ""; position: absolute; inset: 0; z-index: 1;
  pointer-events: none;
}

.s-forest { background: #071C19; }
.s-forest::before { background-image: url('assets/art-forest-painted.jpg'); }
.s-forest::after { background: radial-gradient(95% 70% at 80% 15%, rgba(46,232,138,.22), transparent 60%), linear-gradient(180deg, rgba(6,22,20,.80), rgba(7,20,28,.94)); }

.s-mushroom { background: #071828; }
.s-mushroom::before { background-image: url('assets/art-glowing-mushrooms.jpg'); }
.s-mushroom::after { background: radial-gradient(90% 65% at 15% 20%, rgba(47,230,218,.24), transparent 58%), linear-gradient(180deg, rgba(7,20,34,.78), rgba(7,19,29,.94)); }

.s-corruption { background: #130E26; }
.s-corruption::before { background-image: url('assets/art-corruption-painted.jpg'); }
.s-corruption::after { background: radial-gradient(85% 65% at 50% 10%, rgba(200,123,255,.24), transparent 56%), linear-gradient(180deg, rgba(16,11,33,.78), rgba(9,13,26,.94)); }

.s-underworld { background: #1C0D12; }
.s-underworld::before { background-image: url('assets/art-underworld-painted.jpg'); }
.s-underworld::after { background: radial-gradient(85% 65% at 85% 18%, rgba(255,98,89,.24), transparent 58%), radial-gradient(75% 60% at 12% 85%, rgba(255,208,72,.16), transparent 55%), linear-gradient(180deg, rgba(24,11,16,.80), rgba(10,14,24,.94)); }

.s-cavern { background: #081A2A; }
.s-cavern::before { background-image: url('assets/art-crystal-caverns.jpg'); }
.s-cavern::after { background: radial-gradient(85% 65% at 50% 30%, rgba(76,176,255,.24), transparent 58%), linear-gradient(180deg, rgba(7,22,36,.78), rgba(6,16,26,.94)); }

.s-night { background: #0B122A; }
.s-night::before { background-image: url('assets/art-journeys-night.jpg'); }
.s-night::after { background: radial-gradient(90% 70% at 25% 15%, rgba(46,232,138,.20), transparent 55%), radial-gradient(80% 60% at 80% 80%, rgba(200,123,255,.20), transparent 55%), linear-gradient(180deg, rgba(10,16,38,.78), rgba(7,16,27,.94)); }

.s-jungle { background: #091E16; }
.s-jungle::before { background-image: url('assets/art-jungle-painted.jpg'); }
.s-jungle::after { background: radial-gradient(90% 65% at 82% 18%, rgba(255,208,72,.22), transparent 58%), linear-gradient(180deg, rgba(8,26,18,.78), rgba(7,19,24,.94)); }

.s-royal { background: linear-gradient(180deg, #09182C 0%, #06101D 100%); }
.s-royal::before { background-image: url('assets/art-10th-anniversary.jpg'); opacity: .12; }
.s-royal::after { background: radial-gradient(85% 60% at 50% 0%, rgba(255,208,72,.18), transparent 58%), linear-gradient(180deg, rgba(8,21,39,.84), rgba(5,14,24,.96)); }

/* Typography & Punchy Accents */
.k {
  display: inline-flex; align-items: center; gap: 10px;
  font-family: var(--mono); font-size: 12px; font-weight: 700;
  letter-spacing: .16em; text-transform: uppercase; color: var(--y); margin-bottom: 14px;
}
.k .marker {
  display: inline-grid; place-items: center; width: 28px; height: 28px; border-radius: 8px;
  background: var(--y); color: #191100; font-family: var(--display); font-size: 14px; font-weight: 900;
  transform: rotate(-5deg); box-shadow: 0 3px 0 var(--y2);
}
h1, h2, h3 { font-family: var(--display); margin: 0; letter-spacing: .01em; }
h2 { font-size: clamp(32px, 4.6vw, 56px); line-height: 1.05; font-weight: 900; color: #fff; text-shadow: 0 4px 20px rgba(0,0,0,.38); }
.y { color: var(--y); }
.g { color: var(--g); }
.em { color: var(--t); }
.tape {
  width: 132px; height: 5px; border-radius: 99px; margin: 18px 0 24px;
  background: linear-gradient(90deg, var(--y), var(--g), var(--t), var(--ep));
}
.lead { max-width: 780px; font-size: 17.5px; color: #E2F0F8; margin: 0 0 34px; line-height: 1.6; }

/* Vibrant Full-Bleed Hero */
.hero {
  position: relative; min-height: 100svh; padding: 88px 0 0;
  display: flex; flex-direction: column; justify-content: space-between;
  overflow: hidden; background: #06181A;
}
.hero-bg-photo {
  position: absolute; inset: 0; z-index: 0;
  background:
    radial-gradient(105% 78% at 74% 28%, rgba(46, 232, 138, 0.34) 0%, rgba(16, 82, 92, 0.25) 42%, transparent 72%),
    radial-gradient(85% 65% at 18% 20%, rgba(255, 208, 72, 0.22), transparent 55%),
    linear-gradient(180deg, rgba(6, 22, 26, 0.56) 0%, rgba(7, 24, 30, 0.44) 44%, rgba(7, 20, 28, 0.94) 100%),
    url('assets/relogic-world-hero.jpg') center/cover no-repeat;
}
.aura {
  position: absolute; right: -6%; top: 2%; width: min(820px, 78vw); height: auto;
  opacity: .62; pointer-events: none; z-index: 1;
}
.aura .ring { fill: none; stroke: url(#aurag); stroke-width: 1.8; stroke-dasharray: 10 14; opacity: .55; }
.aura .ring2 { fill: none; stroke: rgba(255, 208, 72, 0.42); stroke-width: 1.2; stroke-dasharray: 4 10; }

.hero-grid {
  display: grid; grid-template-columns: minmax(0, 1.06fr) minmax(0, .94fr);
  gap: 36px; align-items: center; padding: 18px 0 36px;
}
.hero-logo { width: min(330px, 74%); height: auto; margin: 0 0 12px; filter: drop-shadow(0 12px 26px rgba(0,0,0,.62)); }
.ttag {
  display: inline-block; background: var(--y); color: #191100;
  font-family: var(--mono); font-size: 12px; font-weight: 800; letter-spacing: .12em; text-transform: uppercase;
  padding: 6px 13px; border-radius: 8px; transform: rotate(-1.5deg); box-shadow: 0 4px 0 var(--y2);
  margin-bottom: 14px;
}
.hero h1 { font-size: clamp(36px, 5.2vw, 68px); line-height: 1.02; font-weight: 900; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,.35); }
.hero .tag { font-size: clamp(15.5px, 1.55vw, 19px); color: #EAF5FA; margin: 14px 0 20px; max-width: 560px; }
.meta { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 22px; }
.pill {
  padding: 7px 13px; border-radius: 999px; font-size: 12px; font-weight: 800; letter-spacing: .04em;
  background: rgba(8, 25, 36, 0.78); border: 1.5px solid rgba(255,255,255,.24); color: #fff;
}
.pill.hot { background: rgba(255, 208, 72, 0.2); border-color: var(--y); color: var(--y); }
.pill.elx { background: rgba(46, 232, 138, 0.18); border-color: var(--g); color: #B4FFDA; }
.hero-cta-row { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; }
.btn-primary {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 13px 22px; border-radius: 12px; font-weight: 900; font-size: 13.5px; letter-spacing: .07em; text-transform: uppercase;
  background: var(--y); color: #191100; box-shadow: 0 5px 0 var(--y2); transition: transform .16s, filter .16s;
}
.btn-primary:hover { transform: translateY(-2px); filter: brightness(1.06); text-decoration: none; }
.btn-ghost {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 12px 20px; border-radius: 12px; font-weight: 800; font-size: 13.5px; letter-spacing: .06em; text-transform: uppercase;
  border: 1.5px solid rgba(255,255,255,.35); color: #fff; background: rgba(7, 20, 28, 0.56);
}
.btn-ghost:hover { border-color: var(--y); color: var(--y); text-decoration: none; }

/* Animated 3-Card Hero Fan with Foil Sheen */
.hfan { position: relative; height: 455px; display: flex; align-items: center; justify-content: center; }
.hfan .hc {
  position: absolute; margin: 0; width: 242px; border-radius: 14px; overflow: hidden;
  transform: translate(var(--x, 0), var(--yy, 0)) rotate(var(--rot, 0));
  transition: transform .5s cubic-bezier(.22,1,.36,1);
  box-shadow: 0 26px 46px rgba(0,0,0,.68);
}
.hfan .hc.mid { z-index: 3; width: 268px; }
.hfan .hc.mid::after, .rar .card::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(115deg, transparent 28%, rgba(255,255,255,.34) 45%, transparent 62%);
  background-size: 260% 100%; mix-blend-mode: overlay; animation: sheen 4.8s ease-in-out infinite;
}
@keyframes sheen { 0% { background-position: 160% 0; } 60%, 100% { background-position: -70% 0; } }
.hfan .hc:hover { z-index: 5; transform: translate(var(--x, 0), calc(var(--yy, 0) - 16px)) rotate(0deg) scale(1.06); }
.hfan .hc img { width: 100%; height: auto; }

/* Animated Terraria Hero Chase Track (cleanly below hero grid, never overlaps text/cards) */
.chase-track {
  position: relative; z-index: 3; width: 100%; height: 78px;
  margin-top: -6px; margin-bottom: 0; overflow: hidden; pointer-events: none;
}
.chase-group {
  position: absolute; left: 0; bottom: 4px;
  display: flex; align-items: flex-end; gap: 28px;
  will-change: transform; animation: chaseRun 16s linear infinite;
}
.chase-group img {
  image-rendering: pixelated; image-rendering: crisp-edges;
  display: block; width: auto;
  filter: drop-shadow(0 8px 12px rgba(0,0,0,.55));
}
.chase-eye { height: 64px; margin-bottom: 10px; animation: eyeSwoop 1.15s ease-in-out infinite; }
.chase-slime { height: 28px; animation: slimeHop .55s ease-in-out infinite; }
.chase-hero { height: 62px; animation: sprintBob .42s ease-in-out infinite; }
.chase-bunny { height: 30px; animation: scamperBob .36s ease-in-out infinite; }
.chase-fairy { height: 22px; margin-bottom: 34px; animation: fairyFloat 1.4s ease-in-out infinite; filter: drop-shadow(0 0 10px rgba(84,216,255,.85)); }

@keyframes chaseRun { 0% { transform: translateX(-340px); } 100% { transform: translateX(calc(100vw + 120px)); } }
@keyframes eyeSwoop { 0%, 100% { transform: translateY(0) rotate(-82deg); } 50% { transform: translateY(-10px) rotate(-76deg); } }
@keyframes slimeHop { 0%, 100% { transform: translateY(0) scaleY(1); } 45% { transform: translateY(-14px) scaleY(1.08); } 85% { transform: translateY(0) scaleY(.92); } }
@keyframes sprintBob { 0%, 100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-6px) rotate(2deg); } }
@keyframes scamperBob { 0%, 100% { transform: scaleX(-1) translateY(0) rotate(2deg); } 50% { transform: scaleX(-1) translateY(-9px) rotate(-4deg); } }
@keyframes fairyFloat { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }

/* Gameplay Demo Living Terraria Sprite Stage */
.sprite-stage {
  display: flex; align-items: flex-end; justify-content: space-between;
  gap: 16px; margin: 14px 0 18px; padding: 10px 18px 8px;
  border-radius: 14px;
  background: linear-gradient(90deg, rgba(61,214,140,.10), rgba(8,18,30,.55) 48%, rgba(255,98,89,.12));
  border: 1px solid rgba(255,255,255,.10);
  overflow: hidden;
}
.sprite-side { display: flex; align-items: flex-end; gap: 16px; }
.sprite-side img {
  image-rendering: pixelated; image-rendering: crisp-edges;
  display: block; width: auto;
  filter: drop-shadow(0 6px 10px rgba(0,0,0,.5));
}
.sprite-hero { height: 48px; animation: sprintBob .52s ease-in-out infinite; }
.sprite-fairy { height: 20px; margin-bottom: 24px; animation: fairyFloat 1.5s ease-in-out infinite; }
.sprite-bee { height: 52px; animation: beeHover 1.3s ease-in-out infinite; }
.sprite-kingslime { height: 44px; animation: slimeHop .85s ease-in-out infinite; }
.sprite-greenslime { height: 24px; animation: slimeHop .6s ease-in-out infinite .2s; }
.sprite-vs {
  font-family: var(--mono); font-size: 11px; font-weight: 700;
  letter-spacing: .16em; text-transform: uppercase;
  color: var(--y); opacity: .88; padding-bottom: 12px; text-align: center;
}
@keyframes beeHover { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-9px); } }

@media (max-width: 720px) {
  .sku-grid { grid-template-columns: 1fr; gap: 18px; }
  .chase-track { height: 60px; margin-top: 2px; }
  .chase-group { gap: 18px; }
  .chase-eye { height: 48px; margin-bottom: 6px; }
  .chase-hero { height: 46px; }
  .chase-slime { height: 22px; }
  .chase-bunny { height: 22px; }
  .chase-fairy { height: 18px; margin-bottom: 24px; }
  .sprite-stage { padding: 8px 12px 6px; gap: 6px; }
  .sprite-side { gap: 8px; }
  .sprite-hero { height: 36px; }
  .sprite-fairy { height: 16px; margin-bottom: 18px; }
  .sprite-bee { height: 38px; }
  .sprite-kingslime { height: 32px; }
  .sprite-side .sprite-greenslime { display: none; }
  .sprite-vs { font-size: 9px; letter-spacing: .08em; padding-bottom: 8px; max-width: 112px; line-height: 1.25; }
}
@media (prefers-reduced-motion: reduce) {
  .chase-group, .chase-group img, .sprite-side img { animation: none !important; }
  .chase-group { left: 50%; transform: translateX(-50%); }
}

/* Hero Marquee Strip */
.marquee {
  position: relative; z-index: 2; width: 100%; overflow: hidden;
  border-top: 1px solid rgba(255, 208, 72, 0.25);
  background: rgba(5, 14, 20, 0.72); padding: 12px 0;
  -webkit-mask: linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent);
  mask: linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent);
}
.mtrack { display: flex; gap: 12px; width: max-content; animation: marq 40s linear infinite; }
.mtrack img { height: 76px; width: 138px; object-fit: cover; border-radius: 10px; border: 1px solid rgba(255,255,255,.18); }
@keyframes marq { from { transform: translateX(0); } to { transform: translateX(-50%); } }

/* Stats Grid (#opportunity) */
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; margin: 28px 0 34px; }
.stat {
  padding: 24px 22px; border-radius: var(--radius);
  background: linear-gradient(155deg, rgba(20, 62, 58, 0.78), rgba(8, 22, 32, 0.90));
  border: 1px solid rgba(255,255,255,.16); border-top: 4px solid var(--c1, var(--y));
  box-shadow: 0 16px 36px rgba(0,0,0,.32);
}
.stat .n { font-family: var(--display); font-size: clamp(32px, 3.4vw, 46px); font-weight: 900; color: var(--c1, var(--y)); line-height: 1.05; }
.stat .l { font-size: 13.5px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: #fff; margin: 10px 0 6px; }
.stat p { margin: 0; font-size: 14px; color: var(--mute); }
.bigline {
  font-size: clamp(19px, 2.2vw, 26px); line-height: 1.46; font-weight: 600;
  color: #F2FAFD; max-width: 1020px; margin: 0;
  padding-left: 20px; border-left: 4px solid var(--y);
}

/* Proposal Grid & 5-Card Fan */
.intro-grid { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: 42px; align-items: center; }
.pillar {
  padding: 18px 20px; border-radius: 14px; margin-bottom: 14px;
  background: rgba(7, 22, 36, 0.68); border: 1px solid rgba(47, 230, 218, 0.24); border-left: 4px solid var(--t);
}
.pillar h3 { font-size: 19px; color: var(--y); margin-bottom: 6px; }
.pillar p { margin: 0; color: #DCEBF5; font-size: 15px; }
.fan { display: flex; justify-content: center; align-items: flex-end; padding: 20px 0 8px; min-height: 340px; }
.tcard { width: 150px; margin: 0 -22px; transition: transform .32s cubic-bezier(.22,1,.36,1); filter: drop-shadow(0 18px 28px rgba(0,0,0,.68)); }
.tcard:nth-child(1) { transform: translateY(20px) rotate(-14deg); z-index: 1; }
.tcard:nth-child(2) { transform: translateY(8px) rotate(-7deg); z-index: 2; }
.tcard:nth-child(3) { transform: translateY(-10px) rotate(0deg) scale(1.08); z-index: 4; }
.tcard:nth-child(4) { transform: translateY(8px) rotate(7deg); z-index: 2; }
.tcard:nth-child(5) { transform: translateY(20px) rotate(14deg); z-index: 1; }
.tcard:hover { transform: translateY(-24px) scale(1.15) rotate(0deg) !important; z-index: 10 !important; }
.tcard img { width: 100%; border-radius: 12px; }

/* Interactive 6-Tier Card Showcase (#cards) */


@keyframes holoSweep {
  0% { background-position: -180% 0%; }
  100% { background-position: 220% 0%; }
}
.rar figure.is-foil .card { position: relative; overflow: hidden; }
.rar figure.is-foil .card::after {
  content: ""; position: absolute; inset: 0; pointer-events: none; border-radius: inherit;
  background: linear-gradient(
    118deg,
    transparent 24%,
    rgba(255, 255, 255, 0.34) 38%,
    rgba(120, 235, 255, 0.30) 46%,
    rgba(255, 130, 240, 0.28) 54%,
    rgba(255, 240, 140, 0.26) 60%,
    transparent 74%
  );
  background-size: 260% 100%;
  mix-blend-mode: screen;
  animation: holoSweep 4.2s ease-in-out infinite;
}

.vtabs {
  display: inline-flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 22px;
  padding: 6px; border-radius: 999px;
  background: rgba(15, 23, 42, .72); border: 1px solid rgba(255, 255, 255, .14);
  backdrop-filter: blur(10px);
}
.vtab {
  appearance: none; border: 1px solid transparent; background: transparent;
  color: rgba(236, 244, 251, .78); font: 800 12px/1 var(--ui);
  letter-spacing: .09em; text-transform: uppercase;
  padding: 10px 18px; border-radius: 999px; cursor: pointer;
  transition: background .2s ease, color .2s ease, border-color .2s ease, transform .15s ease;
}
.vtab:hover { color: #fff; background: rgba(255, 255, 255, .08); }
.vtab.active {
  background: linear-gradient(135deg, #facc15, #f59e0b);
  color: #0b111c; border-color: rgba(255, 255, 255, .45);
  box-shadow: 0 6px 18px rgba(250, 204, 21, .28);
}
@media (max-width: 640px) {
  .vtabs { display: flex; flex-wrap: wrap; justify-content: center; width: 100%; border-radius: 14px; gap: 5px; padding: 5px; }
  .vtab { flex: 1 1 30%; padding: 9px 8px; font-size: 10px; letter-spacing: .04em; text-align: center; border-radius: 10px; }
}

.tiers { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }
.tiers span {
  padding: 6px 12px; border-radius: 999px; font-size: 12px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase;
  background: rgba(18, 12, 36, 0.8); border: 1.5px solid color-mix(in srgb, var(--t, var(--y)) 58%, transparent);
  color: var(--t, var(--y));
}
.rar.five { grid-template-columns: repeat(5, 1fr); }
@media (max-width: 980px) { .rar.five { grid-template-columns: repeat(3, 1fr); } }
@media (max-width: 640px) { .rar.five { grid-template-columns: repeat(2, 1fr); } }
.rar { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 14px; margin-bottom: 24px; }
.rar figure {
  margin: 0; cursor: pointer; text-align: center; padding: 10px 8px 12px; border-radius: 16px;
  background: rgba(16, 14, 34, 0.72); border: 1.5px solid rgba(255,255,255,.12);
  transition: transform .22s, border-color .22s, background .22s, box-shadow .22s;
}
.rar figure:hover { transform: translateY(-6px); border-color: rgba(255, 208, 72, 0.55); }
.rar figure.active { border-color: var(--y); background: rgba(255, 208, 72, 0.14); box-shadow: 0 12px 30px rgba(255, 208, 72, 0.22); }
.rar .card { position: relative; border-radius: 10px; overflow: hidden; perspective: 900px; transform: rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); transition: transform .12s ease-out; }
.rar .card img { width: 100%; border-radius: 10px; }
.rar figcaption { margin-top: 9px; }
.rar figcaption b { display: block; font-size: 13px; color: #fff; }
.rar figcaption i { display: block; font-style: normal; font-size: 12px; color: var(--y); margin-top: 2px; }

.card-inspector {
  display: grid; grid-template-columns: minmax(0, .95fr) minmax(0, 1.05fr); gap: 24px; align-items: center;
  padding: 24px 28px; border-radius: 20px;
  background: linear-gradient(135deg, rgba(28, 18, 54, 0.92), rgba(11, 16, 34, 0.96));
  border: 1.5px solid rgba(255, 208, 72, 0.42);
}
.ci-head { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.ci-badge { padding: 4px 10px; border-radius: 999px; font-family: var(--mono); font-size: 12px; font-weight: 700; background: rgba(255,208,72,.18); border: 1px solid rgba(255,208,72,.45); color: var(--y); }
.ci-badge.sub { background: rgba(200,123,255,.16); border-color: rgba(200,123,255,.45); color: #E8C5FF; }
.ci-stats { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
.ci-stat { padding: 8px 12px; border-radius: 10px; background: rgba(7, 13, 26, 0.85); border: 1px solid var(--line-soft); font-size: 13px; }
.ci-stat b { color: var(--mute); font-weight: 600; margin-right: 4px; }
.ci-stat span { color: #fff; font-weight: 800; }
.ci-abilities { display: grid; gap: 12px; }
.ci-box { padding: 14px 16px; border-radius: 14px; background: rgba(7, 13, 26, 0.78); border-left: 3.5px solid var(--t); }
.ci-box.ult { border-left-color: var(--y); background: rgba(255, 208, 72, 0.1); }
.ci-box small { display: block; font-family: var(--mono); font-size: 12px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--y); margin-bottom: 4px; }
.ci-box p { margin: 0; font-size: 14px; color: #E6F2F8; }

/* Interactive Terraria Tabletop Demo (#gameplay) */
.board-shell {
  border-radius: 22px; padding: 24px;
  background: radial-gradient(circle at 80% 10%, rgba(255, 208, 72, 0.16), transparent 45%), linear-gradient(180deg, rgba(22, 30, 46, 0.94), rgba(10, 14, 24, 0.96));
  border: 1.5px solid rgba(255, 208, 72, 0.42);
  box-shadow: 0 24px 56px rgba(0,0,0,.48);
  transition: background .35s, border-color .35s;
}
.board-shell.night {
  background: radial-gradient(circle at 80% 10%, rgba(200, 123, 255, 0.25), transparent 45%), radial-gradient(circle at 18% 90%, rgba(255, 98, 89, 0.20), transparent 45%), linear-gradient(180deg, #1A1236 0%, #0A0C1D 100%);
  border-color: rgba(200, 123, 255, 0.58);
}
.board-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding-bottom: 16px; border-bottom: 1px solid var(--line-soft); }
.ab-turn { font-family: var(--mono); font-size: 12.5px; font-weight: 700; letter-spacing: .1em; padding: 6px 13px; border-radius: 999px; background: rgba(46,232,138,.18); border: 1px solid var(--g); color: #B6FFDB; }
.ab-turn.night { background: rgba(200,123,255,.22); border-color: var(--ep); color: #ECD0FF; }
.depth-rail { display: flex; flex-wrap: wrap; gap: 6px; }
.d-node { padding: 6px 11px; border-radius: 8px; font-family: var(--mono); font-size: 12px; font-weight: 700; background: rgba(255,255,255,.07); color: var(--mute); border: 1px solid var(--line-soft); }
.d-node.lit { background: rgba(255,208,72,.22); color: var(--y); border-color: var(--y); }
.cycle-btn { padding: 8px 13px; border-radius: 10px; border: 1.5px solid var(--y); background: rgba(255,208,72,.18); color: var(--y); font-family: var(--mono); font-size: 12px; font-weight: 700; cursor: pointer; }
.cycle-btn.on { background: rgba(200,123,255,.28); border-color: var(--ep); color: #F2DBFF; }
.ore-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin: 16px 0; padding: 11px 14px; border-radius: 12px; background: rgba(5, 11, 18, 0.72); }
.ore-pips { display: flex; gap: 6px; }
.ore-pip { width: 22px; height: 11px; border-radius: 4px; background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.18); transition: all .2s; }
.ore-pip.on { background: linear-gradient(90deg, var(--t), var(--g)); border-color: #B9FFF9; box-shadow: 0 0 12px rgba(47,230,218,.55); }
.ore-meta { font-family: var(--mono); font-size: 12px; color: #E8F4FA; }
.zones { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 16px; }
.zone { padding: 16px; border-radius: 14px; background: rgba(7, 13, 24, 0.8); border: 1.5px dashed rgba(255,255,255,.22); transition: all .25s; }
.zone.active { border-style: solid; border-color: var(--t); background: rgba(47, 230, 218, 0.10); }
.zone.contested { border-style: solid; border-color: var(--fire); background: rgba(255, 98, 89, 0.13); }
.zone.claimed { border-style: solid; border-color: var(--y); background: rgba(255, 208, 72, 0.12); }
.zone small { display: block; font-family: var(--mono); font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: var(--mute); margin-bottom: 5px; }
.zone b { display: block; font-size: 15px; color: #fff; margin-bottom: 5px; }
.zone .z-status { font-size: 13.5px; color: #D8E9F4; }
.ab-cap { margin: 0 0 18px; padding: 13px 15px; border-radius: 12px; background: rgba(255,208,72,.10); border-left: 3.5px solid var(--y); font-size: 14px; color: #F2F9FD; }
.steps { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.step { text-align: left; cursor: pointer; padding: 13px 14px; border-radius: 12px; background: rgba(7, 14, 24, 0.78); border: 1px solid var(--line-soft); color: var(--mute); transition: all .18s; }
.step:hover { border-color: rgba(255,208,72,.5); color: #fff; }
.step.on { background: rgba(255,208,72,.18); border-color: var(--y); color: #fff; }
.step small { display: block; font-family: var(--mono); font-size: 12px; color: var(--y); margin-bottom: 3px; }
.step b { display: block; font-size: 13.5px; }

/* Products (#products) — 4 Studio-Lit 3D SKU Hero Cards (v9.5) */
.sku-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
.sku-card {
  display: flex; flex-direction: column; overflow: hidden;
  border-radius: 22px;
  background: linear-gradient(180deg, rgba(11, 27, 42, 0.92), rgba(6, 15, 25, 0.96));
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow: 0 22px 48px rgba(0, 0, 0, 0.44);
  transition: transform .25s ease, border-color .25s ease, box-shadow .25s ease;
}
.sku-card:hover {
  transform: translateY(-4px);
  border-color: rgba(255, 208, 72, 0.50);
  box-shadow: 0 28px 58px rgba(0, 0, 0, 0.55);
}
.sku-media {
  position: relative; aspect-ratio: 4 / 3; overflow: hidden;
  background: #060e17;
  border-bottom: 1px solid rgba(255, 255, 255, 0.10);
}
.sku-media img {
  width: 100%; height: 100%; object-fit: cover; display: block;
  transition: transform .4s cubic-bezier(.2,.8,.2,1);
}
.sku-card:hover .sku-media img { transform: scale(1.03); }
.sku-body { padding: 22px 24px 24px; }
.sku-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 8px; }
.sku-card small { display: block; font-family: var(--mono); font-size: 12px; letter-spacing: .1em; text-transform: uppercase; color: var(--t); margin: 0; }
.sku-tag {
  font-family: var(--mono); font-size: 11.5px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase;
  padding: 4px 10px; border-radius: 999px;
  background: rgba(255, 208, 72, 0.14); border: 1px solid rgba(255, 208, 72, 0.42); color: var(--y);
}
.sku-card h3 { font-size: 20px; color: #fff; margin-bottom: 8px; }
.sku-card p { margin: 0; font-size: 14.2px; line-height: 1.55; color: var(--mute); }

/* Physical + Digital Synergy (#synergy) */
.unlock-grid { display: grid; grid-template-columns: minmax(0, .86fr) minmax(0, 1.14fr); gap: 28px; align-items: start; }
.insert {
  padding: 24px; border-radius: 20px;
  background: linear-gradient(155deg, rgba(18, 42, 66, 0.92), rgba(8, 17, 32, 0.96));
  border: 1.5px solid rgba(255, 208, 72, 0.42);
}
.insert h3 { font-size: 23px; color: #fff; margin-bottom: 14px; }
.insert .ib { display: flex; justify-content: center; margin-bottom: 14px; }
.insert .ib img { max-height: 280px; width: auto; border-radius: 12px; box-shadow: 0 18px 32px rgba(0,0,0,.6); }
.code { margin-top: 12px; padding: 9px 12px; border-radius: 10px; text-align: center; font-family: var(--mono); font-size: 12.5px; font-weight: 700; background: rgba(47,230,218,.14); border: 1px dashed rgba(47,230,218,.55); color: var(--t); }
.unl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-bottom: 16px; }
.unl figure { margin: 0; padding: 16px; border-radius: 14px; background: rgba(8, 18, 36, 0.8); border: 1px solid rgba(255,255,255,.12); }
.unl figure b { display: block; font-size: 14.5px; color: var(--y); margin-bottom: 5px; }
.unl figure span { font-size: 13.5px; color: #D8E9F4; }
.flow { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.flow div { padding: 13px; border-radius: 12px; background: rgba(14, 34, 58, 0.78); border-top: 3px solid var(--g); }
.flow small { display: block; font-family: var(--mono); font-size: 12px; color: var(--g); font-weight: 700; }
.flow b { display: block; font-size: 13.5px; color: #fff; margin: 3px 0 2px; }
.flow span { font-size: 12px; color: var(--mute); }
.wheel { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin-top: 18px; }
.wheel > div { padding: 18px; border-radius: 16px; background: rgba(8, 18, 36, 0.8); border: 1px solid rgba(255,255,255,.12); }
.wheel h3 { font-size: 16.5px; color: var(--y); margin-bottom: 7px; }
.wheel p { margin: 0; font-size: 13.5px; color: var(--mute); }

/* Go-To-Market & Kickstarter Validation (#gtm) */
.gtm-band { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 42px; }
.gtm-col { padding: 22px; border-radius: 18px; background: rgba(8, 28, 22, 0.84); border: 1px solid rgba(255,255,255,.14); border-top: 4px solid var(--g); }
.gtm-col small { display: block; font-family: var(--mono); font-size: 12px; font-weight: 700; letter-spacing: .12em; color: var(--y); margin-bottom: 7px; }
.gtm-col h3 { font-size: 19px; color: #fff; margin-bottom: 9px; }
.gtm-col p { margin: 0; font-size: 14px; color: #DCEEE6; }

.ks-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-top: 18px; }
.ks-card {
  padding: 20px; border-radius: 16px;
  background: linear-gradient(160deg, rgba(16, 48, 36, 0.88), rgba(7, 22, 20, 0.94));
  border: 1px solid rgba(255, 208, 72, 0.30);
}
.ks-card.hl { border-color: var(--y); box-shadow: 0 12px 30px rgba(255, 208, 72, 0.18); }
.ks-badge { display: inline-block; margin-bottom: 10px; padding: 4px 9px; border-radius: 6px; font-family: var(--mono); font-size: 12px; font-weight: 800; letter-spacing: .1em; background: var(--y); color: #191100; }
.ks-card .ks-num { font-family: var(--display); font-size: 30px; font-weight: 900; color: var(--y); line-height: 1.1; }
.ks-card .ks-title { font-size: 15px; font-weight: 800; color: #fff; margin: 8px 0 3px; }
.ks-card .ks-sub { font-family: var(--mono); font-size: 12px; color: var(--g); margin-bottom: 8px; }
.ks-card p { margin: 0; font-size: 13.2px; color: var(--mute); }

/* Roadmap & Demand-Scaled OP (#roadmap) */
.road { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-bottom: 34px; }
.road > div { padding: 20px; border-radius: 16px; background: rgba(9, 24, 38, 0.82); border: 1px solid rgba(255,255,255,.12); border-top: 3.5px solid var(--t, var(--y)); }
.road small { display: block; font-family: var(--mono); font-size: 12px; font-weight: 700; letter-spacing: .12em; color: var(--t, var(--y)); margin-bottom: 7px; }
.road h3 { font-size: 17.5px; color: #fff; margin-bottom: 7px; }
.road p { margin: 0; font-size: 13.5px; color: var(--mute); }

.op-scale { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }
.op-box { padding: 22px; border-radius: 16px; background: rgba(255, 208, 72, 0.08); border: 1px solid rgba(255, 208, 72, 0.28); }
.op-box small { display: block; font-family: var(--mono); font-size: 12px; font-weight: 700; letter-spacing: .12em; color: var(--y); margin-bottom: 6px; }
.op-box h3 { font-size: 19px; color: #fff; margin-bottom: 8px; }
.op-box p { margin: 0; font-size: 14px; color: #E2F0F8; }
.op-cap { margin: 14px 0 0; font-size: 13px; color: var(--mute); }

/* strategic Terms (#terms) */
.terms-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; }
.term-list { border-top: 2px solid rgba(255, 208, 72, 0.45); }
.term-row { display: grid; grid-template-columns: 185px minmax(0, 1fr); gap: 14px; padding: 15px 0; border-bottom: 1px solid var(--line-soft); }
.term-row b { font-family: var(--mono); font-size: 12px; letter-spacing: .08em; text-transform: uppercase; color: var(--y); }
.term-row span { font-size: 14.5px; color: #E6F2F8; }

/* Track Record & 3-Leader RAG Team (#track-record) */
.track-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; margin-bottom: 44px; }
.track { padding: 24px; border-radius: 20px; background: rgba(7, 19, 32, 0.88); border: 1px solid rgba(255,255,255,.14); border-top: 4px solid var(--y); }
.track.coo { border-top-color: var(--t); }
.track.cco { border-top-color: var(--g); }
.track-head { display: flex; align-items: center; gap: 14px; margin-bottom: 16px; }
.badge { width: 48px; height: 48px; border-radius: 12px; flex: none; display: flex; align-items: center; justify-content: center; font-family: var(--mono); font-size: 13px; font-weight: 800; color: #07131B; background: var(--y); }
.badge.coo { background: var(--t); }
.badge.cco { background: var(--g); }
.track h3 { font-size: 20px; color: #fff; }
.role-sub { font-size: 12.5px; color: var(--mute); margin-top: 2px; }
.tr-list { margin: 0; padding: 0; list-style: none; display: grid; gap: 11px; }
.tr-list li { font-size: 13.6px; color: #D5E6F2; padding-left: 13px; border-left: 2px solid rgba(255,255,255,.18); }
.tr-list li b { color: #fff; }

/* Licensors & Brands Logo Grid/Square (Point #6) */
.brands-wrap { scroll-margin-top: 88px;
  padding: 28px; border-radius: 22px;
  background: linear-gradient(155deg, rgba(16, 36, 62, 0.92), rgba(7, 18, 32, 0.96));
  border: 1.5px solid rgba(255, 208, 72, 0.36);
}
.brands-head { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 10px; margin-bottom: 20px; }
.brands-head h3 { font-size: clamp(20px, 2.4vw, 28px); color: #fff; }
.brands-head span { font-family: var(--mono); font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: var(--y); }
.logo-square { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
.logo-tile {
  background: rgba(255, 255, 255, 0.045);
  backdrop-filter: blur(8px);
  border-radius: 12px;
  padding: 16px 18px;
  height: 82px;
  display: flex; align-items: center; justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.06);
  transition: transform .22s ease, border-color .22s ease, background .22s ease;
}
.logo-tile:hover { transform: translateY(-3px); border-color: rgba(255,208,72,0.52); background: rgba(255,255,255,0.085); }
.logo-tile img { max-width: 146px; max-height: 36px; width: auto; height: auto; object-fit: contain; display: block; opacity: 0.94; }
.logo-tile.crest img { max-height: 48px; max-width: 118px; }

/* Contact & Single Understated Footer */
.contact { padding: 84px 0 72px; text-align: center; background: radial-gradient(circle at 50% 0%, rgba(255, 208, 72, 0.16), transparent 56%), #06111B; border-top: 1px solid var(--line-soft); }
.who {
  display: inline-flex; align-items: center; gap: 22px; text-align: left;
  margin-top: 24px; padding: 22px 30px; border-radius: 20px;
  background: rgba(11, 28, 44, 0.9); border: 1.5px solid rgba(255, 208, 72, 0.38);
}
.who img { height: 78px; width: auto; object-fit: contain; }
.who b { display: block; font-family: var(--display); font-size: 21px; color: #fff; }
.who i { display: block; font-style: normal; font-size: 13px; color: var(--t); margin-bottom: 7px; }
footer { padding: 22px 20px 34px; text-align: center; font-size: 12px; color: #8CA7B8; border-top: 1px solid var(--line-soft); background: #040B11; }

/* Responsive Mobile Polish (393x852) */
@media (max-width: 1080px) {
  .bar { padding: 8px 14px; }
  .bar .brand img { height: 32px; }
  .bar .brand .brand-full { display: none; }
  .bar .brand .brand-short { display: inline; }
  .bar nav.desktop-nav { display: none; }
  .nav-toggle { display: inline-flex; }
  .hero-grid, .intro-grid, .card-inspector, .unlock-grid, .terms-grid, .op-scale { grid-template-columns: 1fr; }
  .rar { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .stats, .sku-grid, .ks-grid, .road, .wheel, .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .track-grid, .gtm-band, .zones { grid-template-columns: 1fr; }
  .logo-square { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .hfan { height: 320px; margin-top: 4px; }
  .hfan .hc { width: 175px; }
  .hfan .hc.mid { width: 200px; }
}
@media (max-width: 600px) {
  .wrap { width: calc(100% - 26px); }
  .bar { padding: 8px 14px; }
  .bar .brand img { height: 32px; }
  .bar .brand span { font-size: 12px; }
  .s { padding: 62px 0; }
  .hero { padding-top: 66px; min-height: auto; }
  .hero-grid { gap: 18px; padding: 10px 0 22px; }
  .hero-logo { width: min(210px, 64%); margin-bottom: 8px; }
  .ttag { font-size: 12px; padding: 5px 10px; margin-bottom: 10px; }
  .hero h1 { font-size: 34px; }
  .hero .tag { font-size: 14.5px; margin: 10px 0 14px; }
  .meta { gap: 6px; margin-bottom: 14px; }
  .pill { font-size: 12px; padding: 5px 10px; }
  .btn-primary, .btn-ghost { padding: 11px 16px; font-size: 12px; }
  .hfan { height: 248px; margin-top: 2px; }
  .hfan .hc { width: 126px; }
  .hfan .hc.mid { width: 148px; }
  .mtrack img { height: 58px; width: 106px; }
  h2 { font-size: 30px; }
  .lead { font-size: 15.5px; margin-bottom: 24px; }
  .stats, .ks-grid, .sku-grid, .unl, .flow, .wheel, .road, .steps { grid-template-columns: 1fr; }
  .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
  .stat { padding: 16px 14px; }
  .stat .n { font-size: 28px; }
  .rar { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
  .logo-square { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
  .logo-tile {
  background: rgba(255, 255, 255, 0.045);
  backdrop-filter: blur(8px);
  border-radius: 12px;
  padding: 16px 18px;
  height: 82px;
  display: flex; align-items: center; justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.06);
  transition: transform .22s ease, border-color .22s ease, background .22s ease;
}
.logo-tile:hover { transform: translateY(-3px); border-color: rgba(255,208,72,0.52); background: rgba(255,255,255,0.085); }
.logo-tile img { max-width: 146px; max-height: 36px; width: auto; height: auto; object-fit: contain; display: block; opacity: 0.94; }
.logo-tile.crest img { max-height: 48px; max-width: 118px; }
  .tcard { width: 92px; margin: 0 -14px; }
  .fan { min-height: 190px; }
  .term-row { grid-template-columns: 1fr; gap: 4px; }
  .who { flex-direction: column; text-align: center; padding: 20px; }
}

/* v9.1 Creative Studio A+ Fixes */
.marquee { overflow: hidden; max-width: 100%; }
.hero { overflow: hidden; }
.ring { overflow: hidden; max-width: 100%; }
.s-night::before { opacity: 0.36 !important; }
.s-royal::before { opacity: 0.34 !important; }
.road-banner {
  margin: 0 0 26px;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid rgba(255,208,72,0.26);
  position: relative;
  height: 146px;
  background: url('assets/art-crystal-caverns.jpg') center/cover no-repeat;
  box-shadow: 0 14px 36px rgba(0,0,0,0.45);
}
.road-banner::after {
  content: "";
  position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(8,14,26,0.78) 0%, rgba(8,14,26,0.24) 50%, rgba(8,14,26,0.72) 100%);
}
.road-banner-lbl {
  position: relative; z-index: 2;
  height: 100%; display: flex; align-items: flex-end; justify-content: space-between;
  padding: 16px 22px; gap: 12px; flex-wrap: wrap;
}
.road-banner-lbl span {
  font-family: var(--mono); font-size: 12px; font-weight: 800; letter-spacing: .12em;
  color: var(--y); text-transform: uppercase;
  background: rgba(8,14,26,0.82); padding: 6px 12px; border-radius: 8px;
  border: 1px solid rgba(255,208,72,0.32);
}
.btn, .pill, .dtab, .cnav, .dn-btn, .pbtn, .step-btn, .cycle-btn, nav a {
  min-height: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
@media (max-width: 900px) {
  section.s { padding: 72px 18px; scroll-margin-top: 74px; }
  .brands-wrap { scroll-margin-top: 78px; padding: 20px; }
  .hero { padding: 64px 18px 22px !important; min-height: auto !important; }
  .hero-logo { height: 42px !important; margin-bottom: 8px !important; }
  .hero h1 { font-size: 31px !important; line-height: 1.06 !important; margin-bottom: 8px !important; }
  .hero-lead { font-size: 14px !important; line-height: 1.46 !important; margin: 0 auto 12px !important; }
  .cta { gap: 10px !important; margin-bottom: 12px !important; }
  .fan { height: 215px !important; margin-top: 6px !important; }
  .fan img { width: 128px !important; }
  .logo-tile { height: 70px; padding: 12px 14px; }
  .logo-tile img { max-height: 28px; max-width: 96px; }
  .logo-tile.crest img { max-height: 36px; }
  .road-banner { height: 108px; margin-bottom: 20px; }
}


/* v9.1 Final Creative Studio A-Grade Mobile Polish */
.logo-tile { overflow: hidden; }
.logo-tile.toei img { filter: drop-shadow(0 0 2px rgba(255,255,255,0.85)); }
@media (max-width: 640px) {
  .logo-square { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; gap: 10px !important; }
  .logo-tile { height: 74px !important; padding: 12px 14px !important; }
  .logo-tile img { max-width: 82% !important; max-height: 32px !important; width: auto; height: auto; object-fit: contain; }
  .logo-tile.crest img { max-height: 42px !important; max-width: 78% !important; }
  .road-banner { height: auto !important; min-height: 118px !important; }
  .road-banner-lbl { height: auto !important; min-height: 118px !important; padding: 16px !important; align-items: center !important; align-content: center !important; }
}


/* v9.2 Complete 15-Brand Full-Color Publisher Wall (RAG Company Deck Full-Color Standard) */
.brands-wrap {
  background: linear-gradient(155deg, rgba(16, 36, 62, 0.94), rgba(8, 18, 34, 0.98)) !important;
  border: 1.5px solid rgba(255, 208, 72, 0.42) !important;
  padding: 28px !important;
}
.logo-square {
  display: grid !important;
  grid-template-columns: repeat(6, minmax(0, 1fr)) !important;
  gap: 1px !important;
  background: rgba(15, 23, 42, 0.10) !important;
  border-radius: 14px !important;
  overflow: hidden !important;
  border: 1px solid rgba(255, 208, 72, 0.35) !important;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.38) !important;
}
.logo-tile {
  background: linear-gradient(180deg, #faf8f3 0%, #f1eee6 100%) !important;
  border: none !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  height: 84px !important;
  padding: 14px 14px !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  overflow: hidden !important;
  transition: background .2s ease !important;
}
.logo-tile:hover {
  background: #ffffff !important;
  transform: none !important;
}
.logo-tile img {
  max-width: 82% !important;
  max-height: 44px !important;
  width: auto !important;
  height: auto !important;
  object-fit: contain !important;
  opacity: 1 !important;
  filter: none !important;
}
.logo-tile.emblem img {
  max-height: 54px !important;
  max-width: 76% !important;
}
@media (max-width: 900px) {
  .brands-wrap { padding: 20px !important; }
  .logo-square { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; gap: 1px !important; }
  .logo-tile { height: 78px !important; padding: 12px 10px !important; }
  .logo-tile img { max-width: 84% !important; max-height: 36px !important; }
  .logo-tile.emblem img { max-height: 48px !important; max-width: 78% !important; }
}

"""

JS = f"""(function(){{
'use strict';
var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var targets = [].slice.call(document.querySelectorAll('.rv'));

function count(n){{
  n._done = 1; return; // Static final KPI values rendered directly in HTML
  var to = parseFloat(n.getAttribute('data-count')), dec = +n.getAttribute('data-dec') || 0,
      pre = n.getAttribute('data-pre') || '', suf = n.getAttribute('data-suf') || '';
  var t0 = null, dur = 1100, finalTxt = n.textContent;
  function step(t){{
    if(!t0) t0 = t;
    var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
    var val = to * e;
    n.textContent = pre + (dec ? val.toFixed(dec) : Math.round(val).toLocaleString()) + suf;
    if(p < 1) requestAnimationFrame(step); else n.textContent = finalTxt;
  }}
  requestAnimationFrame(step);
}}

function show(el){{
  el.classList.add('in');
  [].forEach.call(el.querySelectorAll('[data-count]'), count);
}}

if(reduce || !('IntersectionObserver' in window)){{
  targets.forEach(show);
}} else {{
  var io = new IntersectionObserver(function(es){{
    es.forEach(function(en){{
      if(en.isIntersecting){{ show(en.target); io.unobserve(en.target); }}
    }});
  }}, {{ rootMargin: '0px 0px -5% 0px', threshold: 0.04 }});
  targets.forEach(function(el){{ io.observe(el); }});
}}

var CARDS = {json.dumps(data['cards'])};
var PHASES = {json.dumps(data['phases'])};

var VARIANT_MODES = {{
  ladder: [
    {{key:'guide_norm', title:'The Guide', sub:'Tier 01 · Normal'}},
    {{key:'eye_foil', title:'Eye of Cthulhu', sub:'Tier 02 · Holo Foil'}},
    {{key:'truffle_fa', title:'The Truffle', sub:'Tier 03 · Full Art'}},
    {{key:'eye_bloodmoon', title:'Eye of Cthulhu', sub:'Tier 04 · Blood Moon'}},
    {{key:'skeletron_ink', title:'Skeletron', sub:'Tier 05 · Ink Variant'}},
    {{key:'dryad_pixel', title:'The Dryad', sub:'Tier 06 · Pixel Variant'}}
  ],
  chases: [
    {{key:'eye_foil', title:'Eye of Cthulhu', sub:'Holographic Foil · 014/120'}},
    {{key:'eye_bloodmoon', title:'Eye of Cthulhu', sub:'Blood Moon Chase · 014/120'}},
    {{key:'dryad_pixel', title:'The Dryad', sub:'Pixel Variant · 022/120'}},
    {{key:'queen_bee', title:'Queen Bee', sub:'24K Gold · 051/120'}},
    {{key:'wall_of_flesh', title:'Wall of Flesh', sub:'Serialized /100 · 088/120'}}
  ],
  framed: [
    {{key:'guide_norm', title:'The Guide', sub:'Framed Base · 001/120'}},
    {{key:'eye_norm', title:'Eye of Cthulhu', sub:'Framed Base · 014/120'}},
    {{key:'dryad_norm', title:'The Dryad', sub:'Framed Base · 022/120'}},
    {{key:'skeletron_norm', title:'Skeletron', sub:'Framed Base · 068/120'}},
    {{key:'truffle_norm', title:'The Truffle', sub:'Framed Base · 095/120'}}
  ],
  fullart: [
    {{key:'guide_fa', title:'The Guide', sub:'Full Art · 001/120'}},
    {{key:'eye_fa', title:'Eye of Cthulhu', sub:'Full Art · 014/120'}},
    {{key:'dryad_fa', title:'The Dryad', sub:'Full Art · 022/120'}},
    {{key:'skeletron_fa', title:'Skeletron', sub:'Full Art · 068/120'}},
    {{key:'truffle_fa', title:'The Truffle', sub:'Full Art · 095/120'}}
  ],
  ink: [
    {{key:'guide_ink', title:'The Guide', sub:'Ink Variant · 001/120'}},
    {{key:'eye_ink', title:'Eye of Cthulhu', sub:'Ink Variant · 014/120'}},
    {{key:'dryad_ink', title:'The Dryad', sub:'Ink Variant · 022/120'}},
    {{key:'skeletron_ink', title:'Skeletron', sub:'Ink Variant · 068/120'}},
    {{key:'truffle_ink', title:'The Truffle', sub:'Ink Variant · 095/120'}}
  ]
}};

var rarFigs = [].slice.call(document.querySelectorAll('#rar-grid figure'));
function selectCard(key){{
  var d = CARDS[key]; if(!d) return;
  rarFigs.forEach(function(f){{ f.classList.toggle('active', f.getAttribute('data-card') === key); }});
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
}}
function setVariantMode(mode){{
  var list = VARIANT_MODES[mode]; if(!list) return;
  [].slice.call(document.querySelectorAll('.vtab')).forEach(function(b){{
    var on = b.getAttribute('data-vmode') === mode;
    b.classList.toggle('active', on);
    b.setAttribute('aria-selected', on ? 'true' : 'false');
  }});
  var grid = document.getElementById('rar-grid');
  if(grid) grid.classList.toggle('five', list.length === 5);
  rarFigs.forEach(function(fig, idx){{
    var item = list[idx];
    if(!item){{ fig.style.display = 'none'; return; }}
    fig.style.display = '';
    var d = CARDS[item.key];
    fig.setAttribute('data-card', item.key); fig.classList.toggle('is-foil', item.key === 'eye_foil');
    var img = fig.querySelector('img');
    if(img && d){{ img.src = d.img; img.alt = d.name + ' Terraria TCG card'; }}
    var cap = fig.querySelector('figcaption');
    if(cap){{ cap.innerHTML = '<b>' + item.title + '</b><i>' + item.sub + '</i>'; }}
  }});
  selectCard(mode === 'ladder' ? 'eye_bloodmoon' : (list[1] ? list[1].key : list[0].key));
}}
[].slice.call(document.querySelectorAll('.vtab')).forEach(function(btn){{
  btn.addEventListener('click', function(){{ setVariantMode(btn.getAttribute('data-vmode')); }});
}});
rarFigs.forEach(function(fig){{
  var c = fig.querySelector('.card');
  if(c){{
    c.addEventListener('pointermove', function(e){{
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left)/r.width - .5, y = (e.clientY - r.top)/r.height - .5;
      c.style.setProperty('--ry', (x * 16).toFixed(1) + 'deg');
      c.style.setProperty('--rx', (-y * 16).toFixed(1) + 'deg');
    }});
    c.addEventListener('pointerleave', function(){{
      c.style.setProperty('--ry', '0deg'); c.style.setProperty('--rx', '0deg');
    }});
  }}
  fig.addEventListener('click', function(){{ selectCard(fig.getAttribute('data-card')); }});
}});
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
var zones = {{
  hero: document.getElementById('zone-hero'),
  biome: document.getElementById('zone-biome'),
  boss: document.getElementById('zone-boss')
}};

function applyNight(isNight){{
  if(!boardShell) return;
  boardShell.classList.toggle('night', isNight);
  if(abTurn) abTurn.classList.toggle('night', isNight);
  if(cycleBtn){{
    cycleBtn.classList.toggle('on', isNight);
    cycleBtn.textContent = isNight ? 'Cycle: NIGHTFALL (Bosses Awaken)' : 'Cycle: DAYLIGHT (Town NPC Buff)';
  }}
}}

function setPhase(idx){{
  var ph = PHASES[idx]; if(!ph) return;
  steps.forEach(function(s, i){{ s.classList.toggle('on', i === idx); }});
  if(abTurn) abTurn.textContent = ph.turn;
  dNodes.forEach(function(n, i){{ n.classList.toggle('lit', i < ph.depthLevel); }});
  orePips.forEach(function(p, i){{ p.classList.toggle('on', i < ph.orePips); }});
  if(oreLabel) oreLabel.textContent = ph.oreLabel;
  if(heroLabel) heroLabel.textContent = ph.heroLabel;
  if(abCap) abCap.textContent = ph.cap;
  ['hero','biome','boss'].forEach(function(k){{
    var el = zones[k], cfg = ph.zones[k];
    if(!el || !cfg) return;
    el.classList.remove('active','contested','claimed');
    if(cfg.cls) el.classList.add(cfg.cls);
    var st = el.querySelector('.z-status');
    if(st) st.textContent = cfg.status;
  }});
  applyNight(!!ph.isNight);
}}

steps.forEach(function(s, i){{ s.addEventListener('click', function(){{ setPhase(i); }}); }});
if(cycleBtn){{
  cycleBtn.addEventListener('click', function(){{
    applyNight(!boardShell.classList.contains('night'));
  }});
}}
setPhase(0);

var navToggle = document.getElementById('nav-toggle');
var mobileNav = document.getElementById('mobile-nav');
if (navToggle && mobileNav) {{
  var closeNav = function () {{
    mobileNav.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
  }};
  navToggle.addEventListener('click', function () {{
    var isOpen = mobileNav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  }});
  mobileNav.querySelectorAll('a').forEach(function (a) {{ a.addEventListener('click', closeNav); }});
  document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape') closeNav(); }});
}}

var prog = document.getElementById('progress');
window.addEventListener('scroll', function(){{
  var y = window.scrollY || window.pageYOffset;
  var h = document.documentElement.scrollHeight - window.innerHeight;
  if(prog) prog.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
}}, {{ passive: true }});
}})();
"""

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="theme-color" content="#07141C">
<link rel="icon" href="assets/rag/royal-authority-logo.png">
<title>Terraria: The Trading Card Game | Licensing Proposal for Re-Logic</title>
<script>document.documentElement.classList.add('js');</script>
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="bar">
  <a class="brand" href="#top" style="text-decoration:none">
    <img src="assets/rag/royal-authority-logo.png" alt="Royal Authority Games">
    <span class="brand-full">Royal Authority Games &middot; Terraria TCG Proposal</span>
    <span class="brand-short">Terraria TCG</span>
  </a>
  <nav class="desktop-nav" aria-label="Primary sections">
    <a href="#opportunity">Opportunity</a>
    <a href="#proposal">Proposal</a>
    <a href="#cards">Cards</a>
    <a href="#gameplay">Gameplay</a>
    <a href="#products">Products</a>
    <a href="#synergy">Physical + Digital</a>
    <a href="#gtm">Go-To-Market</a>
    <a href="#roadmap">Roadmap</a>
    <a href="#track-record">Team</a>
  </nav>
  <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Jump to section">
    <span class="burger" aria-hidden="true"><i></i><i></i><i></i></span>
    <span>Sections</span>
  </button>
  <span class="progress" id="progress"></span>
</header>
<nav class="mobile-nav" id="mobile-nav" aria-label="Jump to section">
  <a href="#opportunity">Opportunity</a>
  <a href="#proposal">Proposal</a>
  <a href="#cards">Cards</a>
  <a href="#gameplay">Gameplay</a>
  <a href="#products">Products</a>
  <a href="#synergy">Physical + Digital</a>
  <a href="#gtm">Go-To-Market</a>
  <a href="#roadmap">Roadmap</a>
  <a href="#track-record">Team</a>
</nav>

<section class="hero" id="top">
  <div class="hero-bg-photo" aria-hidden="true"></div>
  <svg class="aura" viewBox="0 0 1000 1000" aria-hidden="true">
    <defs>
      <linearGradient id="aurag" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#FFD048"/>
        <stop offset=".5" stop-color="#2EE88A"/>
        <stop offset="1" stop-color="#2FE6DA"/>
      </linearGradient>
      <radialGradient id="auraf">
        <stop offset=".5" stop-color="#2EE88A" stop-opacity="0"/>
        <stop offset="1" stop-color="#2FE6DA" stop-opacity=".32"/>
      </radialGradient>
    </defs>
    <circle cx="500" cy="500" r="465" fill="url(#auraf)"/>
    <circle class="ring" cx="500" cy="500" r="380"/>
    <circle class="ring2" cx="500" cy="500" r="295"/>
  </svg>

  <div class="wrap">
    <div class="hero-grid">
      <div>
        <img class="hero-logo rv" src="assets/terraria-logo.png" alt="Terraria">
        <div class="ttag rv" style="--d:1">Prepared for Re-Logic &amp; Bits + Pixels</div>
        <h1 class="rv" style="--d:2">Bring <span class="y">Terraria</span> to the card table.</h1>
        <div class="tag rv" style="--d:3">Dig, craft, survive Nightfall, and battle iconic Pre-Hardmode bosses in a flagship physical TCG built for local game stores and collectors.</div>
        <div class="meta rv" style="--d:4">
          <span class="pill hot">Set 1: Beneath the World</span>
          <span class="pill elx">6 Collector Rarity Tiers</span>
          <span class="pill">DRM-Free Pack Codes</span>
        </div>
        <div class="hero-cta-row rv" style="--d:5">
          <a class="btn-primary" href="#cards">Inspect the Cards</a>
          <a class="btn-ghost" href="#gameplay">Try Turn Demo</a>
        </div>
      </div>

      <div class="hfan" aria-label="Featured Terraria TCG print-ready concept cards">
        <figure class="hc" style="--x:-56%;--yy:6%;--rot:-12deg"><img src="assets/cards_v98/fullart-the-guide.jpg?v=102" alt="The Guide Full Art print-ready Terraria TCG card"></figure>
        <figure class="hc" style="--x:56%;--yy:6%;--rot:12deg"><img src="assets/cards_v98/ink-skeletron.jpg?v=102" alt="Skeletron Ink Variant print-ready Terraria TCG card"></figure>
        <figure class="hc mid" style="--x:0%;--yy:-4%;--rot:0deg"><img src="assets/cards_v98/fullart-eye-of-cthulhu.jpg?v=102" alt="Eye of Cthulhu Full Art print-ready Terraria TCG card" fetchpriority="high"></figure>
      </div>
    </div>
  </div>

  <div class="chase-track" aria-hidden="true">
    <div class="chase-group">
      <img class="chase-eye" src="assets/sprites/eye-of-cthulhu.gif" alt="" width="110" height="162">
      <img class="chase-slime" src="assets/sprites/blue-slime.gif" alt="" width="32" height="24">
      <img class="chase-hero" src="assets/sprites/terrarian-walk.gif" alt="" width="32" height="50">
      <img class="chase-bunny" src="assets/sprites/bunny.gif" alt="" width="30" height="28">
      <img class="chase-fairy" src="assets/sprites/blue-fairy.gif" alt="" width="16" height="18">
    </div>
  </div>

  <div class="marquee" aria-hidden="true">
    <div class="mtrack">
      <img src="assets/art-forest-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-glowing-mushrooms.jpg" alt="" loading="lazy">
      <img src="assets/art-jungle-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-corruption-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-underworld-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-crystal-caverns.jpg" alt="" loading="lazy">
      <img src="assets/art-journeys-night.jpg" alt="" loading="lazy">
      <img src="assets/art-10th-anniversary.jpg" alt="" loading="lazy">
      <img src="assets/art-forest-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-glowing-mushrooms.jpg" alt="" loading="lazy">
      <img src="assets/art-jungle-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-corruption-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-underworld-painted.jpg" alt="" loading="lazy">
      <img src="assets/art-crystal-caverns.jpg" alt="" loading="lazy">
      <img src="assets/art-journeys-night.jpg" alt="" loading="lazy">
      <img src="assets/art-10th-anniversary.jpg" alt="" loading="lazy">
    </div>
  </div>
</section>

<section class="s s-forest" id="opportunity">
  <div class="wrap">
    <div class="k rv"><span class="marker">!</span>The Opportunity</div>
    <h2 class="rv" style="--d:1">One of gaming's greatest worlds.<br>Still <span class="y">unclaimed</span> in TCGs.</h2>
    <div class="tape"></div>
    <div class="stats">
      <div class="stat rv" style="--c1:var(--y)"><div class="n" data-count="70" data-suf="M+">70M+</div><div class="l">Copies Sold</div><p>One of the best-selling video games of all time across PC, console, and mobile.</p></div>
      <div class="stat rv" style="--d:1;--c1:var(--g)"><div class="n" data-count="489886">489,886</div><div class="l">Peak Steam CCU</div><p>Massive evergreen daily playerbase heading into Terraria's 15th Anniversary era.</p></div>
      <div class="stat rv" style="--d:2;--c1:var(--t)"><div class="n" data-count="97" data-suf="%+">97%+</div><div class="l">Positive Reviews</div><p>Over 1,000,000 Steam reviews with lasting goodwill for Re-Logic's player-first ethos.</p></div>
      <div class="stat rv" style="--d:3;--c1:var(--fire)"><div class="n">ZERO</div><div class="l">Active Official TCG</div><p>Proven tabletop demand ($2.08M / 15,237-backer board game KS), yet no trading card game.</p></div>
    </div>
    <p class="bigline rv">Terraria already has the progression loop TCG players obsess over: <span class="y">biomes, ore mining, weapon crafting, day/night ambushes, and escalating boss fights.</span> A physical TCG turns Re-Logic's beloved sandbox into a year-round tabletop ecosystem across hundreds of local game stores.</p>
  </div>
</section>

<section class="s s-mushroom" id="proposal">
  <div class="wrap">
    <div class="k rv"><span class="marker">1</span>The Proposal</div>
    <h2 class="rv" style="--d:1">A flagship TCG built for<br><span class="y">play &amp; retail velocity.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Royal Authority Games proposes a worldwide exclusive Trading Card Game partnership with Re-Logic, built around an original Terraria-native game engine, bespoke hand-illustrated artwork, and a proven Kickstarter-to-global-hobby-retail launch model.</p>
    <div class="intro-grid">
      <div>
        <div class="pillar rv"><h3>Set 1: Beneath the World (120-Card Pre-Hardmode Core)</h3><p>48 Common, 36 Uncommon, 24 Rare, and 12 Mythic cards anchoring Terraria's Pre-Hardmode journey: Surface Forest, Glowing Mushroom, Jungle Hive, Corruption, Dungeon, and Underworld, climaxing with Wall of Flesh.</p></div>
        <div class="pillar rv" style="--d:1"><h3>50-Card Decks + 1 Hero Built for Box Velocity</h3><p>Fast 15 to 20 minute matches with zero dead land draws. Players dig through Depth 1 to 4, mine Ore from their Active Biome, forge weapons onto their Terrarian Hero, and summon Nightfall bosses.</p></div>
        <div class="pillar rv" style="--d:2"><h3>6 Collector Rarity Tiers &amp; Local Store Play</h3><p>Framed Normal, Borderless Full Art, Blood Moon Event Chases, Manga-Style Ink Variants, Hi-Bit Pixel Variants, and 24K Gold / Serialized (/100) chases, expanding in Set 2+ with Shimmered and Hallowed variants.</p></div>
      </div>
      <div>
        <div class="k" style="justify-content:center;width:100%">Set 1 Sample Card Showcase</div>
        <div class="fan">
          <figure class="tcard"><img src="assets/cards_v98/fullart-the-guide.jpg?v=102" alt="The Guide Full Art concept card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v98/fullart-the-dryad.jpg?v=102" alt="The Dryad Full Art concept card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v98/pixel-the-dryad.jpg?v=102" alt="The Dryad Pixel Variant concept card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v98/fullart-skeletron.jpg?v=102" alt="Skeletron Full Art concept card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v98/fullart-the-truffle.jpg?v=102" alt="The Truffle Full Art concept card" loading="lazy"></figure>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="s s-corruption" id="cards">
  <div class="wrap">
    <div class="k rv"><span class="marker">2</span>Print-Ready 2027 Collector Variants</div>
    <h2 class="rv" style="--d:1">Six distinct rarity tiers.<br><span class="y">Every pack tells a story.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">See the complete visual progression from Framed Normal and Borderless Full Art to Blood Moon Event Chases, Manga-style Ink Variants, Hi-Bit Pixel Variants, and 24K Gold / Serialized /100 chases. Set 2+ expands Terraria's biome and event chases with Shimmered and Hallowed variants. Switch views below to compare all 16 print-ready concept cards plus the Blood Moon chase.</p>
    <div class="tiers rv">
      <span style="--t:#DCEBF5">01 Normal (Matte)</span>
      <span style="--t:var(--b)">02 Holo Foil</span>
      <span style="--t:#4ade80">03 Full Art</span>
      <span style="--t:#f43f5e">04 Blood Moon</span>
      <span style="--t:#e2e8f0">05 Ink Variant</span>
      <span style="--t:#38bdf8">06 Pixel / Gold Chase</span>
    </div>

    <div class="vtabs rv" role="tablist" aria-label="Card variant collections">
      <button class="vtab active" type="button" data-vmode="ladder" aria-selected="true">6-Tier Rarity Ladder</button>
      <button class="vtab" type="button" data-vmode="framed" aria-selected="false">Framed Base (5)</button>
      <button class="vtab" type="button" data-vmode="fullart" aria-selected="false">Full Art (5)</button>
      <button class="vtab" type="button" data-vmode="ink" aria-selected="false">Ink Variants (5)</button>
      <button class="vtab" type="button" data-vmode="chases" aria-selected="false">Gold &amp; Chases (5)</button>
    </div>

    <div class="rar" id="rar-grid">
      <figure data-card="guide_norm">
        <div class="card"><img src="assets/cards_v98/framed-the-guide.jpg?v=102" alt="The Guide Tier 01 Framed Normal card" loading="lazy"></div>
        <figcaption><b>The Guide</b><i>Tier 01 &middot; Normal</i></figcaption>
      </figure>
      <figure class="is-foil" data-card="eye_foil">
        <div class="card"><img src="assets/cards_v98/foil-eye-of-cthulhu.jpg?v=102" alt="Eye of Cthulhu Tier 02 Holographic Foil card" loading="lazy"></div>
        <figcaption><b>Eye of Cthulhu</b><i>Tier 02 &middot; Holo Foil</i></figcaption>
      </figure>
      <figure data-card="truffle_fa">
        <div class="card"><img src="assets/cards_v98/fullart-the-truffle.jpg?v=102" alt="The Truffle Tier 03 Borderless Full Art card" loading="lazy"></div>
        <figcaption><b>The Truffle</b><i>Tier 03 &middot; Full Art</i></figcaption>
      </figure>
      <figure class="active" data-card="eye_bloodmoon">
        <div class="card"><img src="assets/cards_v98/bloodmoon-eye-of-cthulhu.jpg?v=102" alt="Eye of Cthulhu Tier 04 Blood Moon Chase card" loading="lazy"></div>
        <figcaption><b>Eye of Cthulhu</b><i>Tier 04 &middot; Blood Moon</i></figcaption>
      </figure>
      <figure data-card="skeletron_ink">
        <div class="card"><img src="assets/cards_v98/ink-skeletron.jpg?v=102" alt="Skeletron Tier 05 Ink Variant card" loading="lazy"></div>
        <figcaption><b>Skeletron</b><i>Tier 05 &middot; Ink Variant</i></figcaption>
      </figure>
      <figure data-card="dryad_pixel">
        <div class="card"><img src="assets/cards_v98/pixel-the-dryad.jpg?v=102" alt="The Dryad Tier 06 Pixel Variant card" loading="lazy"></div>
        <figcaption><b>The Dryad</b><i>Tier 06 &middot; Pixel Variant</i></figcaption>
      </figure>
    </div>

    <div class="card-inspector rv" id="card-inspector">
      <div>
        <div class="ci-head">
          <span class="ci-badge" id="ci-tier">Full Art &middot; Print-Ready Concept</span>
          <span class="ci-badge sub" id="ci-rarity">Full Art &middot; BTW 014/120</span>
          <span class="ci-badge sub" id="ci-role">Nightfall &middot; Pre-Hardmode Boss</span>
        </div>
        <h3 id="ci-name" style="font-size:clamp(26px,3vw,36px);color:var(--y)">Eye of Cthulhu</h3>
        <div class="ci-stats">
          <div class="ci-stat"><b id="ci-lbl-cost">Cost:</b> <span id="ci-cost">5 Ore</span></div>
          <div class="ci-stat"><b id="ci-lbl-atk">ATK:</b> <span id="ci-atk">5 ATK</span></div>
          <div class="ci-stat"><b id="ci-lbl-hp">HP:</b> <span id="ci-hp">9 HP</span></div>
          <div class="ci-stat"><b id="ci-lbl-depth">Depth:</b> <span id="ci-depth">Depth 2</span></div>
        </div>
      </div>
      <div class="ci-abilities">
        <div class="ci-box">
          <small id="ci-trig-t">Swarm Attack &amp; Rapid Dash</small>
          <p id="ci-trig-p">Swarm Attack: Nightfall: Summon two 1/1 Servant tokens with Intercept. Rapid Dash: Attack: Deal +3 ATK burst damage if your opponent controls no Biome.</p>
        </div>
        <div class="ci-box ult">
          <small>Terraria Lore &amp; Print Treatment</small>
          <p id="ci-lore-p">Terraria's signature first night-time boss encounter, showcasing Phase 2 jaws and Servants of Cthulhu in full-bleed print-ready art.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="s s-underworld" id="gameplay">
  <div class="wrap">
    <div class="k rv"><span class="marker">3</span>Interactive Tabletop Demo</div>
    <h2 class="rv" style="--d:1">Dig deeper. Forge gear.<br><span class="y">Survive Nightfall.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">An original game engine built specifically for Terraria. Tap through all 4 Depth stages below or toggle the Day/Night cycle to see how Biomes, Ore mining, weapon crafting, and Pre-Hardmode bosses play out on the table.</p>

    <div class="board-shell rv" id="board-shell">
      <div class="board-top">
        <span class="ab-turn" id="ab-turn">DEPTH 1 &middot; SURFACE (DAY)</span>
        <div class="depth-rail" aria-label="Depth progression dial">
          <span class="d-node lit">1 Surface</span>
          <span class="d-node">2 Underground</span>
          <span class="d-node">3 Cavern</span>
          <span class="d-node">4 Underworld</span>
        </div>
        <button type="button" class="cycle-btn" id="cycle-btn">Cycle: DAYLIGHT (Town NPC Buff)</button>
      </div>

      <div class="sprite-stage" aria-hidden="true">
        <div class="sprite-side">
          <img class="sprite-hero" src="assets/sprites/terrarian-walk.gif" alt="" width="32" height="50">
          <img class="sprite-fairy" src="assets/sprites/blue-fairy.gif" alt="" width="16" height="18">
        </div>
        <div class="sprite-vs">SURFACE &rarr; UNDERWORLD ENCOUNTER</div>
        <div class="sprite-side">
          <img class="sprite-greenslime" src="assets/sprites/green-slime.gif" alt="" width="32" height="24">
          <img class="sprite-kingslime" src="assets/sprites/king-slime.gif" alt="" width="166" height="152">
          <img class="sprite-bee" src="assets/sprites/queen-bee.gif" alt="" width="168" height="134">
        </div>
      </div>

      <div class="ore-bar">
        <div class="ore-pips" aria-label="Active Ore Gauge">
          <span class="ore-pip on"></span><span class="ore-pip on"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
        </div>
        <div class="ore-meta"><b id="ab-ore-txt">2 / 8 Ore &middot; Active Forest Biome</b> &nbsp;|&nbsp; <span id="ab-hero-txt">Melee Terrarian (20 HP)</span></div>
      </div>

      <div class="zones">
        <div class="zone active" id="zone-hero">
          <small>Zone 01 &middot; Terrarian Hero</small>
          <b>Hero &amp; Forged Weapons</b>
          <div class="z-status">Melee Terrarian (20 HP) &middot; Dig &amp; Forge (+1 Ore)</div>
        </div>
        <div class="zone active" id="zone-biome">
          <small>Zone 02 &middot; Shared World Slot</small>
          <b>Active Biome</b>
          <div class="z-status">Surface Forest (+1 Ore &middot; Day NPC Discount)</div>
        </div>
        <div class="zone" id="zone-boss">
          <small>Zone 03 &middot; Arena Combat</small>
          <b>Bosses &amp; Town NPCs</b>
          <div class="z-status">Town NPC: The Guide tutoring early Weapon</div>
        </div>
      </div>

      <p class="ab-cap" id="ab-cap">Step 01 (Excavate &amp; Establish): Zero dead land draws. Your Active Biome generates reliable Ore every turn while Day buffs Town NPCs like The Guide.</p>

      <div class="steps" role="tablist" aria-label="Turn progression phases">
        <button type="button" class="step on"><small>STEP 01</small><b>Depth 1: Surface Day</b></button>
        <button type="button" class="step"><small>STEP 02</small><b>Depth 2: Underground</b></button>
        <button type="button" class="step"><small>STEP 03</small><b>Depth 3: Cavern &amp; Bosses</b></button>
        <button type="button" class="step"><small>STEP 04</small><b>Depth 4: Underworld</b></button>
      </div>
    </div>
  </div>
</section>

<section class="s s-cavern" id="products">
  <div class="wrap">
    <div class="k rv"><span class="marker">4</span>Wave 1 Product Lineup</div>
    <h2 class="rv" style="--d:1">Shelf-ready <span class="y">TCG SKUs</span><br>built for hobby stores.</h2>
    <div class="tape"></div>
    <p class="lead rv">True trading card game retail packaging engineered for countertop visibility, release-weekend sealed play, and repeat booster velocity across local game stores and direct collector bundles.</p>

    <div class="sku-grid">
      <article class="sku-card">
        <div class="sku-media">
          <img src="assets/packaging_v95/sku-booster-pack.png?v=102" alt="Terraria TCG Set 1 12-Card Foil Booster Packs featuring Queen Bee, Eater of Worlds, and Eye of Cthulhu" width="1200" height="900" loading="lazy">
        </div>
        <div class="sku-body">
          <div class="sku-top"><small>SKU 01 &middot; Core Driver</small><span class="sku-tag">12 Cards + 1 Foil</span></div>
          <h3>12-Card Foil Booster Pack</h3>
          <p>Pillowed metallic foil packs across iconic Pre-Hardmode boss artworks, featuring 1 guaranteed Foil per pack, chase slots across all 6 collector tiers, and 1 DRM-free cosmetic voucher card.</p>
        </div>
      </article>

      <article class="sku-card">
        <div class="sku-media">
          <img src="assets/packaging_v95/sku-booster-box.png?v=102" alt="Terraria TCG Set 1 24-Pack Open-Tray Booster Display Box with die-cut pop-up header" width="1200" height="900" loading="lazy">
        </div>
        <div class="sku-body">
          <div class="sku-top"><small>SKU 02 &middot; LGS Countertop</small><span class="sku-tag">24 Booster Packs</span></div>
          <h3>24-Pack Booster Display</h3>
          <p>Open-tray retail countertop display with die-cut pop-up boss header and 24 upright foil packs, engineered for local game store draft pods, sealed release events, and collector box openings.</p>
        </div>
      </article>

      <article class="sku-card">
        <div class="sku-media">
          <img src="assets/packaging_v95/sku-starter-decks.png?v=102" alt="Terraria TCG Ready-to-Play Starter Decks: Melee Terrarian and Ranged Terrarian" width="1200" height="900" loading="lazy">
        </div>
        <div class="sku-body">
          <div class="sku-top"><small>SKU 03 &middot; Onboarding</small><span class="sku-tag">50-Card Decks</span></div>
          <h3>Ready-to-Play Starter Decks</h3>
          <p>Two balanced 50-card entry decks built around Terraria's four core classes (Melee, Ranged, Magic, and Summoner), each complete with a foil Terrarian Hero card, Depth dial, Day/Night token, quick-start rules, and cosmetic voucher.</p>
        </div>
      </article>

      <article class="sku-card">
        <div class="sku-media">
          <img src="assets/packaging_v95/sku-collector-box.png?v=102" alt="Terraria TCG Two-Player Collector Launch Box with fanned 2027 flagship chase cards" width="1200" height="900" loading="lazy">
        </div>
        <div class="sku-body">
          <div class="sku-top"><small>SKU 04 &middot; Launch Collector</small><span class="sku-tag">2-Player Edition</span></div>
          <h3>Collector Launch Box</h3>
          <p>Rigid two-player presentation box uniting both ready-to-play starter decks, 4 booster packs, an exclusive foil chase promo, dual-zone paper playmat, and an official Pre-Hardmode rules guide.</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="s s-night" id="synergy">
  <div class="wrap">
    <div class="k rv"><span class="marker">5</span>Physical + Digital Synergy</div>
    <h2 class="rv" style="--d:1">Pack-to-game rewards.<br><span class="y">Zero microtransactions.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Crack the pack. Redeem a single-use cosmetic voucher. Every sealed Terraria TCG Booster Pack connects tabletop play to Re-Logic's PC and console worlds with zero microtransactions and zero mandatory accounts.</p>

    <div class="unlock-grid">
      <div class="insert rv">
        <div class="k" style="color:var(--y)">Physical Pack Insert</div>
        <h3>Terraria Cosmetic Voucher</h3>
        <div class="ib"><img src="assets/cards_v9/card-digital-code.png" alt="Terraria TCG Cosmetic Voucher sample insert card" loading="lazy"></div>
        <div class="code">TRR-0000 &middot; Sample only, no reward</div>
      </div>

      <div>
        <div class="k">Re-Logic-Native Cosmetic Unlocks</div>
        <div class="unl">
          <figure class="rv"><b>Booster Pack Vanity</b><span>Every sealed 12-card Booster Pack includes 1 unique code unlocking an exclusive vanity outfit, pet, mount, or dye.</span></figure>
          <figure class="rv" style="--d:1"><b>Starter Deck Companion</b><span>Starter Decks include a themed Pre-Hardmode companion pet or banner trophy tied to that deck's biome.</span></figure>
          <figure class="rv" style="--d:2"><b>Collector Box Relic</b><span>Collector Launch Bundles carry a curated cosmetic set scaled to the collector SKU.</span></figure>
          <figure class="rv" style="--d:3"><b>DRM-Free Redemption</b><span>Clean Steam or console DLC key (or lightweight web portal) built around Re-Logic's player-first values.</span></figure>
        </div>
        <div class="flow">
          <div><small>01 OPEN</small><b>Crack Pack</b><span>Find the sealed voucher card inside.</span></div>
          <div><small>02 ENTER</small><b>Redeem Key</b><span>Steam, console, or lightweight portal.</span></div>
          <div><small>03 UNLOCK</small><b>Claim Cosmetic</b><span>Exclusive vanity, pet, or dye.</span></div>
          <div><small>04 PLAY</small><b>Show Pride</b><span>Bring tabletop fandom back in-game.</span></div>
        </div>
      </div>
    </div>

    <h3 class="rv" style="margin-top:52px;font-size:clamp(24px,3vw,36px)">A two-way <span class="y">Terraria flywheel.</span></h3>
    <div class="wheel">
      <div class="rv"><h3>Physical Packs</h3><p>Boosters, Starter Decks, and Collector Boxes drive fresh engagement back into Re-Logic's PC and console worlds.</p></div>
      <div class="rv" style="--d:1"><h3>Re-Logic Ecosystem</h3><p>Steam News, Discord, and social co-marketing introduce millions of active Terraria fans to the physical TCG at launch.</p></div>
      <div class="rv" style="--d:2"><h3>LGS Biome Nights</h3><p>Weekly local game store play turns digital Terraria fans into thriving real-world tabletop communities.</p></div>
      <div class="rv" style="--d:3"><h3>Collector Chase</h3><p>Foil, Blood Moon, 24K Gold, Serialized /100, and retro pixel-tribute chase cards reward collectors across every release.</p></div>
    </div>
  </div>
</section>

<section class="s s-jungle" id="gtm">
  <div class="wrap">
    <div class="k rv"><span class="marker">6</span>Go-To-Market Strategy</div>
    <h2 class="rv" style="--d:1">Launch with proof.<br><span class="y">Scale to global retail.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Leading with Kickstarter validates global demand before full print commitment, turns Terraria's PC and console community into founding tabletop players, and builds immediate momentum for hobby store distribution.</p>

    <div class="gtm-band">
      <div class="gtm-col rv">
        <small>01 &middot; T-90 DAYS PRE-LAUNCH</small>
        <h3>Community &amp; Creator Seeding</h3>
        <p>In-house pre-launch waitlist acquisition, early prototype seeding with Terraria YouTube and Twitch creators, and coordinated Re-Logic community announcements across Steam News, Discord, and socials.</p>
      </div>
      <div class="gtm-col rv" style="--d:1">
        <small>02 &middot; MONTH 0 LAUNCH</small>
        <h3>30-Day Kickstarter Campaign</h3>
        <p>Flagship crowdfunding debut turning Terraria's global player base into founding tabletop collectors while onboarding local game stores early through a dedicated Verified Retailer program.</p>
      </div>
      <div class="gtm-col rv" style="--d:2">
        <small>03 &middot; MONTHS 1 TO 5</small>
        <h3>Print Run &amp; Distributor Lock-In</h3>
        <p>Kickstarter demand directly sizes the initial print run and locks in Tier-1 hobby distributor allocations across North America, Europe, Asia, LATAM, and Australia ahead of street date.</p>
      </div>
      <div class="gtm-col rv" style="--d:3">
        <small>04 &middot; MONTH 6+ RETAIL</small>
        <h3>Global LGS Rollout &amp; Set Cadence</h3>
        <p>Backer fulfillment transitions directly into worldwide local game store retail with demo decks, store event kits, and 2 to 3 expansions per year stepping through Terraria's progression.</p>
      </div>
    </div>

    <div class="k rv">Kickstarter Market Validation</div>
    <p class="lead rv" style="margin-bottom:16px">Healthy modern TCGs have proven Kickstarter as a springboard into lasting local game store retail, and Terraria's own audience already backs physical tabletop launches at scale.</p>
    <div class="ks-grid">
      <div class="ks-card hl rv">
        <div class="ks-badge">OUTLIER &middot; VIDEO GAME IP UPSIDE</div>
        <div class="ks-num">$26.95M</div>
        <div class="ks-title">The Official Cyberpunk TCG</div>
        <div class="ks-sub">47,676 Backers &middot; April 2026</div>
        <p>Category outlier showing the ceiling of a beloved video-game IP trading card game on Kickstarter.</p>
      </div>
      <div class="ks-card rv" style="--d:1">
        <div class="ks-num">~$4.1M</div>
        <div class="ks-title">Sorcery: Contested Realm</div>
        <div class="ks-sub">NZ$5.78M &middot; 6,456 Backers</div>
        <p>Thriving hand-painted fantasy TCG that launched on Kickstarter and scaled into global hobby retail.</p>
      </div>
      <div class="ks-card hl rv" style="--d:2">
        <div class="ks-num">$2.08M</div>
        <div class="ks-title">Terraria: The Board Game</div>
        <div class="ks-sub">&pound;1.63M &middot; 15,237 Backers</div>
        <p>Direct proof of Terraria fan demand for physical tabletop products on Kickstarter.</p>
      </div>
      <div class="ks-card rv" style="--d:3">
        <div class="ks-num">$1.47M</div>
        <div class="ks-title">Elestrals TCG</div>
        <div class="ks-sub">7,530 Backers &middot; Active Retail Line</div>
        <p>Healthy creator-backed TCG that transitioned from Kickstarter into ongoing retail sets and Organized Play.</p>
      </div>
    </div>
  </div>
</section>

<section class="s s-cavern" id="roadmap">
  <div class="wrap">
    <div class="k rv"><span class="marker">7</span>Expansions &amp; Organized Play</div>
    <h2 class="rv" style="--d:1">Built to grow with<br><span class="y">player demand.</span></h2>
    <div class="tape"></div>

    <div class="k rv">Multi-Set Expansion Cadence</div>
    <div class="road-banner rv"><div class="road-banner-lbl"><span>PRE-HARDMODE &rarr; HARDMODE &rarr; ENDGAME</span><span>2 TO 3 SETS / YEAR</span></div></div>
    <div class="road">
      <div style="--t:var(--g)"><small>SET 1 &middot; LAUNCH</small><h3>Beneath the World</h3><p>120-card Pre-Hardmode core anchoring Depth 1 to 4, Day/Night Boss Encounters, Glowing Mushroom, Eye of Cthulhu, Queen Bee, Skeletron, Eater of Worlds, and Wall of Flesh.</p></div>
      <div style="--t:var(--y)"><small>SET 2 &middot; EXPANSION 2</small><h3>Spirits of Light &amp; Dark</h3><p>Hardmode awakens. Introduces The Hallow, Mechanical Bosses, Hardmode Ore veins, and expanded biome tug-of-war synergies.</p></div>
      <div style="--t:var(--t)"><small>SET 3 &middot; EXPANSION 3</small><h3>Celestial Pillars</h3><p>Endgame escalation featuring Lunatic Cultist, Pillar invasions, Moon Lord climax encounters, and high-tier endgame weaponry.</p></div>
      <div style="--t:var(--ep)"><small>SET 4 &middot; EXPANSION 4</small><h3>Journey's End &amp; Raids</h3><p>Cooperative multiplayer Boss Raid store kits, seasonal biome formats, and community-driven local game store league play.</p></div>
    </div>

    <div class="k rv">Demand-Scaled Organized Play</div>
    <div class="op-scale rv">
      <div class="op-box">
        <small>PHASE 01 &middot; LAUNCH FOUNDATION</small>
        <h3>Weekly Biome Nights &amp; Store Championships</h3>
        <p>Begin post-retail with accessible local game store play: Weekly Biome Nights backed by store promo kits and demo decks, growing naturally into Store Championships as local scenes take hold.</p>
      </div>
      <div class="op-box">
        <small>PHASE 02 &middot; AS DEMAND GROWS</small>
        <h3>Regionals, Nationals &amp; Path to Worlds</h3>
        <p>As player adoption and store participation expand across sets, scale the circuit into Regional and National Championships, with a long-term path toward an annual Terraria TCG World Championship.</p>
      </div>
    </div>
    <p class="op-cap">Organized Play tiers and season dates will scale with launch demand and be announced in upcoming releases.</p>
  </div>
</section>

<section class="s s-royal" id="track-record">
  <div class="wrap">
    <div class="k rv"><span class="marker">8</span>Track Record &amp; Leadership</div>
    <h2 class="rv" style="--d:1;margin-bottom:30px">Built from design <span class="y">to shelf.</span></h2>

    <div class="track-grid">
      <div class="track ceo rv">
        <div class="track-head">
          <div class="badge ceo">CEO</div>
          <div>
            <h3>Garett Kiley</h3>
            <div class="role-sub">Chief Executive Officer, Royal Authority Games</div>
          </div>
        </div>
        <ul class="tr-list">
          <li><b>Co-Founder &amp; Studio Leadership.</b> Chief Executive Officer and co-founder of Royal Authority Games, leading corporate strategy, licensing partnerships, and studio execution.</li>
          <li><b>Rising Empire Studios &amp; Alpha Clash.</b> Partner at Rising Empire Studios, supporting the launch, publishing, and expansion of the Alpha Clash original TCG across hobby retail and player communities.</li>
          <li><b>Licensing &amp; Partner Strategy.</b> Directs licensor relations, licensing strategy, and partner execution across Royal Authority Games' licensed TCG slate.</li>
          <li><b>Turnkey Partner Alignment.</b> Unites executive leadership with Alexander Alexopoulos's global retail and organized play operations and Ridge Kiley's creative game design for Re-Logic.</li>
        </ul>
      </div>

      <div class="track coo rv" style="--d:1">
        <div class="track-head">
          <div class="badge coo">COO</div>
          <div>
            <h3>Alexander Alexopoulos</h3>
            <div class="role-sub">Chief Operating Officer, Royal Authority Games</div>
          </div>
        </div>
        <ul class="tr-list">
          <li><b>Jasco Games &amp; UVS Games.</b> Served as Chief Operating Officer of Jasco Games and Vice President of UVS Games.</li>
          <li><b>My Hero Academia TCG.</b> Masterminded and created the My Hero Academia TCG at Jasco Games, the first North American company authorized to create original art based on the Studio Bones anime.</li>
          <li><b>Bandai TCG Programs.</b> Led Bandai TCG programs across Canada and the US (organized play, convention and judge programs up to 8,000 players, plus Canadian distribution for One Piece, Digimon, and Dragon Ball Super).</li>
          <li><b>Disney Lorcana.</b> Helped create Disney Lorcana's organized play program (2024).</li>
          <li><b>Carta Magica &amp; Learn2Spiel.</b> CEO of Carta Magica and Learn2Spiel, operating brick-and-mortar TCG stores and weekly organized play communities.</li>
        </ul>
      </div>

      <div class="track cco rv" style="--d:2">
        <div class="track-head">
          <div class="badge cco">CCO</div>
          <div>
            <h3>Ridge Kiley</h3>
            <div class="role-sub">Chief Creative Officer, Royal Authority Games</div>
          </div>
        </div>
        <ul class="tr-list">
          <li><b>Creator of Alpha Clash.</b> Founder of Rising Empire Studios' original hero-based TCG and CEO of Rising Empire Studios.</li>
          <li><b>Game Design &amp; Set Architecture.</b> Leads core TCG engine design, set mechanics, rarity curves, and collector chase architecture across Royal Authority Games' original and licensed TCG slate.</li>
          <li><b>Global Retail &amp; Distribution Track Record.</b> Proven execution taking an original TCG through 6 successful Kickstarter campaigns, 11 sets released since 2023, and hundreds of local game stores across 5 continents.</li>
          <li><b>Complete Design-to-Shelf Leadership.</b> Paired with Garett's strategic execution and Alex's retail and organized play leadership, Re-Logic gets a single turnkey partner from game design to weekly store play.</li>
        </ul>
      </div>
    </div>

    <div class="brands-wrap rv">
      <div class="brands-head">
        <h3>Licensors &amp; Brands Our Team Has Worked With</h3>
        <span>Team Member Industry Experience</span>
      </div>
      <div class="logo-square">
        <div class="logo-tile wide"><img src="assets/rag/color/l_nintendo.svg" alt="Nintendo" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_sony.png" alt="Sony" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_wb.png" alt="Warner Bros." loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_paramount.png" alt="Paramount" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_capcom.png" alt="Capcom" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_konami.svg" alt="Konami" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/logo_bandai.png" alt="Bandai" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_toei.png" alt="Toei Animation" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_crunchyroll.png" alt="Crunchyroll" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_studiocanal.png" alt="StudioCanal" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/logo_play_dark.png" alt="Play! Pokemon" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/logo_lorcana.png" alt="Disney Lorcana" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/g_onepiece.png" alt="One Piece Card Game" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/g_digimon.png" alt="Digimon Card Game" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/g_dbs.png" alt="Dragon Ball Super CG" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/logo_mha.png" alt="My Hero Academia CCG" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_streetfighter.png" alt="Street Fighter" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_alphaclash.png" alt="Alpha Clash" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_res.png" alt="Rising Empire Studios" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_bossstage.png" alt="Boss Stage" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/l_uvsgames.png" alt="UVS Games" loading="lazy"></div>
        <div class="logo-tile wide"><img src="assets/rag/color/logo_jasco.png" alt="Jasco Games" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_cartamagica.png" alt="Carta Magica" loading="lazy"></div>
        <div class="logo-tile emblem"><img src="assets/rag/color/l_learn2spiel.png" alt="Learn2Spiel" loading="lazy"></div>
      </div>
    </div>
  </div>
</section>

<section class="contact" id="contact">
  <div class="wrap">
    <div class="k rv" style="justify-content:center">Next Step</div>
    <h2 class="rv" style="--d:1">Bring <span class="y">Terraria</span><br>to every game store table.</h2>
    <p class="lead rv" style="margin:16px auto 0;text-align:center">We would love to schedule a meeting with Re-Logic and Bits + Pixels to discuss a potential Terraria TCG partnership.</p>
    <div class="who rv" style="--d:2">
      <img src="assets/rag/rag-inverse.png" alt="Royal Authority Games logo">
      <div>
        <b>Garett Kiley</b>
        <i>Chief Executive Officer, Royal Authority Games LLC</i>
        <a href="mailto:info@royalauthoritygames.com">info@royalauthoritygames.com</a><br>
        <a href="https://www.royalauthoritygames.com/" target="_blank" rel="noopener">www.royalauthoritygames.com</a>
      </div>
    </div>
  </div>
</section>

<footer>
  &copy; 2026 Royal Authority Games LLC &middot; Concept licensing proposal prepared for Re-Logic &amp; Bits + Pixels. Terraria and all related marks belong to Re-Logic.
</footer>

<script src="main.js"></script>
</body>
</html>
"""

(ROOT / "style.css").write_text(CSS)
(ROOT / "main.js").write_text(JS)
(ROOT / "index.html").write_text(HTML)
print("Wrote Terraria v9 interactive microsite:",
      f"index.html ({len(HTML)//1024}KB), style.css ({len(CSS)//1024}KB), main.js ({len(JS)//1024}KB)")
