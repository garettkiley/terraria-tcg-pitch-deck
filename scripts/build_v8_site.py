import json
from pathlib import Path

ROOT = Path("/workspace/terraria-tcg-pitch-deck")
data = json.loads((ROOT / "scripts/v8_gameplay_data.json").read_text())

CSS = r"""/* Terraria: The Trading Card Game — Interactive Licensor Proposal (v8)
   Modeled on Royal Authority Games' interactive proposal architecture */
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --bg: #07131B;
  --bg-alt: #0B1D29;
  --surface: rgba(13, 33, 47, 0.84);
  --surface-strong: #10283A;
  --line: rgba(244, 196, 78, 0.18);
  --line-soft: rgba(255, 255, 255, 0.09);
  --text: #F2F7FA;
  --mute: #A8C0D0;
  --y: #F4C44E;
  --y-deep: #C48A1E;
  --g: #2ED87B;
  --t: #2FD3C9;
  --b: #4CA6FF;
  --ep: #B96BFF;
  --fire: #F05D5E;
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
  line-height: 1.62;
  color: var(--text);
  background: var(--bg);
  overflow-x: hidden;
  -webkit-font-smoothing: antialiased;
}
img { max-width: 100%; display: block; }
a { color: var(--y); text-decoration: none; }
a:hover { text-decoration: underline; }

.wrap { width: min(1220px, calc(100% - 40px)); margin: 0 auto; position: relative; z-index: 2; }

/* Sticky Top Navigation Bar */
.bar {
  position: fixed; top: 0; left: 0; right: 0; z-index: 80;
  display: flex; align-items: center; justify-content: space-between; gap: 18px;
  padding: 10px 28px;
  background: rgba(7, 19, 27, 0.86);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--line-soft);
}
.bar .brand { display: flex; align-items: center; gap: 12px; min-width: 0; }
.bar .brand img { height: 38px; width: auto; object-fit: contain; flex: none; }
.bar .brand span {
  font-size: 12px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase;
  color: var(--mute); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.bar nav { display: flex; align-items: center; gap: 18px; flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; }
.bar nav::-webkit-scrollbar { display: none; }
.bar nav a {
  font-size: 12.5px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase;
  color: #D7E6F0; white-space: nowrap; transition: color .18s;
}
.bar nav a:hover, .bar nav a.active { color: var(--y); text-decoration: none; }
.progress {
  position: absolute; left: 0; right: 0; bottom: -1px; height: 2.5px;
  background: linear-gradient(90deg, var(--g), var(--y), var(--t));
  transform-origin: left center; transform: scaleX(0);
}

/* Scroll Reveal */
.js .rv { opacity: 0; transform: translateY(26px); transition: opacity .65s cubic-bezier(.22,1,.36,1), transform .65s cubic-bezier(.22,1,.36,1); transition-delay: calc(var(--d, 0) * 90ms); }
.js .rv.in { opacity: 1; transform: none; }

/* Section Rhythm */
.s { padding: 108px 0; position: relative; overflow: hidden; background: var(--bg); }
.s.alt { background: var(--bg-alt); border-top: 1px solid var(--line-soft); border-bottom: 1px solid var(--line-soft); }
.k {
  display: inline-flex; align-items: center; gap: 10px;
  font-family: var(--mono); font-size: 12px; font-weight: 700;
  letter-spacing: .18em; text-transform: uppercase; color: var(--t); margin-bottom: 14px;
}
.k .marker {
  width: 24px; height: 24px; border-radius: 7px; display: inline-flex; align-items: center; justify-content: center;
  background: rgba(244, 196, 78, 0.14); border: 1px solid rgba(244, 196, 78, 0.45);
  color: var(--y); font-size: 12px; font-weight: 800;
}
h1, h2, h3 { font-family: var(--display); margin: 0; letter-spacing: .01em; }
h2 { font-size: clamp(32px, 4.4vw, 56px); line-height: 1.08; font-weight: 800; color: #fff; }
.y { color: var(--y); }
.g { color: var(--g); }
.em { color: var(--t); }
.tape {
  width: 96px; height: 4px; border-radius: 99px; margin: 20px 0 28px;
  background: linear-gradient(90deg, var(--y), var(--g), var(--t));
  transform-origin: left;
}
.lead { max-width: 780px; font-size: 18px; color: #CFE0EC; margin: 0 0 38px; line-height: 1.65; }
.cap { font-size: 13px; color: var(--mute); text-align: center; margin: 18px auto 0; max-width: 760px; }
.cap b { color: var(--y); }

/* Hero */
.hero {
  position: relative; min-height: 100vh; padding: 112px 0 0;
  display: flex; flex-direction: column; justify-content: space-between;
  overflow: hidden; background: #050F16;
}
.hero-bg-photo {
  position: absolute; inset: 0; z-index: 0;
  background:
    radial-gradient(circle at 72% 38%, rgba(47, 211, 201, 0.16), transparent 46%),
    radial-gradient(circle at 22% 28%, rgba(46, 216, 123, 0.14), transparent 50%),
    linear-gradient(180deg, rgba(5, 15, 22, 0.72) 0%, rgba(5, 15, 22, 0.54) 45%, rgba(7, 19, 27, 0.96) 100%),
    url('assets/relogic-world-hero.jpg') center/cover no-repeat;
}
.aura {
  position: absolute; right: -8%; top: 4%; width: min(860px, 76vw); height: auto;
  opacity: .55; pointer-events: none; z-index: 1;
}
.aura .ring { fill: none; stroke: url(#aurag); stroke-width: 1.5; stroke-dasharray: 10 14; opacity: .5; }
.aura .ring2 { fill: none; stroke: rgba(244, 196, 78, 0.35); stroke-width: 1; stroke-dasharray: 4 10; }
.hero-grid {
  display: grid; grid-template-columns: minmax(0, 1.08fr) minmax(0, .92fr);
  gap: 44px; align-items: center; padding: 26px 0 46px;
}
.hero-brand-lockup {
  display: inline-flex; align-items: center; gap: 14px; margin-bottom: 18px;
  padding: 8px 14px; border-radius: 999px;
  background: rgba(7, 19, 27, 0.76); border: 1px solid rgba(244, 196, 78, 0.3);
}
.hero-brand-lockup img { height: 28px; width: auto; }
.hero-brand-lockup span { font-size: 12px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--y); }
.hero-logo { width: min(360px, 76%); height: auto; margin: 0 0 14px; filter: drop-shadow(0 12px 28px rgba(0,0,0,.65)); }
.ttag {
  font-family: var(--mono); font-size: 12.5px; font-weight: 700;
  letter-spacing: .22em; text-transform: uppercase; color: var(--g); margin-bottom: 12px;
}
.hero h1 { font-size: clamp(38px, 5vw, 68px); line-height: 1.04; font-weight: 900; color: #fff; text-shadow: 0 10px 34px rgba(0,0,0,.55); }
.hero .tag { font-size: clamp(16px, 1.6vw, 20px); color: #D9E8F2; margin: 18px 0 24px; max-width: 580px; }
.meta { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 26px; }
.pill {
  padding: 7px 14px; border-radius: 999px; font-size: 12.5px; font-weight: 700; letter-spacing: .04em;
  background: rgba(16, 40, 58, 0.85); border: 1px solid rgba(255,255,255,.16); color: #E8F3FA;
}
.pill.hot { background: rgba(244, 196, 78, 0.16); border-color: rgba(244, 196, 78, 0.52); color: var(--y); }
.pill.elx { background: rgba(46, 216, 123, 0.15); border-color: rgba(46, 216, 123, 0.45); color: #9BFFCA; }
.hero-cta-row { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }
.btn-primary {
  display: inline-flex; align-items: center; gap: 10px;
  padding: 13px 22px; border-radius: 12px; font-weight: 800; font-size: 14px; letter-spacing: .06em; text-transform: uppercase;
  background: linear-gradient(135deg, #F8D46B, #D69722); color: #07131B;
  box-shadow: 0 10px 28px rgba(244, 196, 78, 0.28); transition: transform .18s, filter .18s;
}
.btn-primary:hover { transform: translateY(-2px); filter: brightness(1.06); text-decoration: none; }
.btn-ghost {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 12px 20px; border-radius: 12px; font-weight: 700; font-size: 14px; letter-spacing: .05em; text-transform: uppercase;
  border: 1px solid rgba(255,255,255,.26); color: #fff; background: rgba(7, 19, 27, 0.58);
}
.btn-ghost:hover { border-color: var(--y); color: var(--y); text-decoration: none; }

/* Animated 3-Card Hero Fan */
.hfan { position: relative; height: 470px; display: flex; align-items: center; justify-content: center; }
.hfan .hc {
  position: absolute; margin: 0; width: 248px;
  transform: translate(var(--x, 0), var(--yy, 0)) rotate(var(--rot, 0));
  transition: transform .55s cubic-bezier(.22,1,.36,1), filter .3s;
  filter: drop-shadow(0 26px 42px rgba(0,0,0,.72));
}
.hfan .hc.mid { z-index: 3; width: 274px; }
.hfan .hc:hover { z-index: 5; transform: translate(var(--x, 0), calc(var(--yy, 0) - 18px)) rotate(0deg) scale(1.06); }
.hfan .hc img { width: 100%; height: auto; border-radius: 14px; }

/* Hero Marquee Strip */
.marquee {
  position: relative; z-index: 2; width: 100%; overflow: hidden;
  border-top: 1px solid rgba(244, 196, 78, 0.2); border-bottom: 1px solid rgba(255,255,255,.08);
  background: rgba(5, 14, 20, 0.78); padding: 14px 0;
}
.mtrack { display: flex; gap: 14px; width: max-content; animation: marq 42s linear infinite; }
.mtrack img { height: 84px; width: 150px; object-fit: cover; border-radius: 10px; border: 1px solid rgba(255,255,255,.14); opacity: .9; }
@keyframes marq { from { transform: translateX(0); } to { transform: translateX(-50%); } }
.credit {
  position: relative; z-index: 2; text-align: center; padding: 10px 16px 14px;
  font-size: 12px; color: var(--mute); background: rgba(5, 14, 20, 0.92);
}

/* Stats Grid (#opportunity) */
.stats { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px; margin: 34px 0 38px; }
.stat {
  padding: 26px 24px; border-radius: var(--radius);
  background: linear-gradient(180deg, rgba(16, 40, 58, 0.76), rgba(9, 23, 34, 0.92));
  border: 1px solid var(--line-soft); border-top: 3px solid var(--c1, var(--y));
}
.stat .n { font-family: var(--display); font-size: clamp(32px, 3.4vw, 48px); font-weight: 900; color: var(--c1, var(--y)); line-height: 1.05; }
.stat .l { font-size: 14px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: #fff; margin: 10px 0 6px; }
.stat p { margin: 0; font-size: 14px; color: var(--mute); }
.bigline {
  font-size: clamp(20px, 2.2vw, 27px); line-height: 1.48; font-weight: 600;
  color: #EAF3F8; max-width: 1020px; margin: 0;
  padding-left: 22px; border-left: 3px solid var(--y);
}
.sources-note { margin-top: 22px; font-size: 12.5px; color: #8AA6B8; }

/* Proposal Grid & 5-Card Flip Fan */
.intro-grid { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: 46px; align-items: center; }
.pillar {
  padding: 20px 0 20px 20px; border-left: 2.5px solid rgba(244, 196, 78, 0.45);
  margin-bottom: 18px;
}
.pillar h3 { font-size: 20px; color: var(--y); margin-bottom: 6px; }
.pillar p { margin: 0; color: #CFE0EC; font-size: 15.5px; }
.fan {
  display: flex; justify-content: center; align-items: flex-end;
  padding: 24px 0 12px; min-height: 360px; position: relative;
}
.tcard {
  width: 154px; margin: 0 -24px; transition: transform .35s cubic-bezier(.22,1,.36,1), z-index .2s;
  filter: drop-shadow(0 18px 28px rgba(0,0,0,.65));
}
.tcard:nth-child(1) { transform: translateY(22px) rotate(-14deg); z-index: 1; }
.tcard:nth-child(2) { transform: translateY(8px) rotate(-7deg); z-index: 2; }
.tcard:nth-child(3) { transform: translateY(-10px) rotate(0deg) scale(1.08); z-index: 4; }
.tcard:nth-child(4) { transform: translateY(8px) rotate(7deg); z-index: 2; }
.tcard:nth-child(5) { transform: translateY(22px) rotate(14deg); z-index: 1; }
.tcard:hover { transform: translateY(-28px) scale(1.16) rotate(0deg) !important; z-index: 10 !important; }
.tcard img { width: 100%; border-radius: 12px; }

/* Interactive 6-Tier Card Showcase (#cards) */
.tiers { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 28px; }
.tiers span {
  padding: 6px 13px; border-radius: 999px; font-size: 12px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
  background: rgba(16, 40, 58, 0.8); border: 1px solid color-mix(in srgb, var(--t, var(--y)) 50%, transparent);
  color: var(--t, var(--y));
}
.rar { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 16px; margin-bottom: 28px; }
.rar figure {
  margin: 0; cursor: pointer; text-align: center; padding: 10px 8px 14px; border-radius: 16px;
  background: rgba(12, 31, 45, 0.55); border: 1.5px solid rgba(255,255,255,.08);
  transition: transform .22s, border-color .22s, background .22s, box-shadow .22s;
}
.rar figure:hover { transform: translateY(-6px); border-color: rgba(244, 196, 78, 0.45); }
.rar figure.active {
  border-color: var(--y); background: rgba(244, 196, 78, 0.1);
  box-shadow: 0 12px 32px rgba(244, 196, 78, 0.16);
}
.rar .card {
  perspective: 900px; transform-style: preserve-3d;
  transform: rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg));
  transition: transform .12s ease-out;
}
.rar .card img { width: 100%; border-radius: 10px; box-shadow: 0 12px 24px rgba(0,0,0,.55); }
.rar figcaption { margin-top: 10px; }
.rar figcaption b { display: block; font-size: 13.5px; color: #fff; }
.rar figcaption i { display: block; font-style: normal; font-size: 11.5px; color: var(--y); margin-top: 2px; }

.card-inspector {
  display: grid; grid-template-columns: minmax(0, .95fr) minmax(0, 1.05fr); gap: 28px; align-items: center;
  padding: 28px 32px; border-radius: 20px;
  background: linear-gradient(135deg, rgba(16, 40, 58, 0.92), rgba(9, 22, 33, 0.96));
  border: 1px solid rgba(244, 196, 78, 0.34);
}
.ci-head { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.ci-badge {
  padding: 4px 11px; border-radius: 999px; font-family: var(--mono); font-size: 11px; font-weight: 700;
  background: rgba(244, 196, 78, 0.14); border: 1px solid rgba(244, 196, 78, 0.38); color: var(--y);
}
.ci-badge.sub { background: rgba(47, 211, 201, 0.12); border-color: rgba(47, 211, 201, 0.36); color: var(--t); }
.ci-stats { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 16px; }
.ci-stat {
  padding: 8px 14px; border-radius: 10px; background: rgba(7, 19, 27, 0.8);
  border: 1px solid var(--line-soft); font-size: 13.5px;
}
.ci-stat b { color: var(--mute); font-weight: 600; margin-right: 4px; }
.ci-stat span { color: #fff; font-weight: 800; }
.ci-abilities { display: grid; gap: 14px; }
.ci-box {
  padding: 16px 18px; border-radius: 14px; background: rgba(7, 19, 27, 0.72);
  border-left: 3px solid var(--t);
}
.ci-box.ult { border-left-color: var(--y); background: rgba(244, 196, 78, 0.08); }
.ci-box small { display: block; font-family: var(--mono); font-size: 11.5px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--y); margin-bottom: 5px; }
.ci-box p { margin: 0; font-size: 14.5px; color: #DFEDF6; }

/* Interactive Terraria Tabletop Demo (#gameplay) */
.board-shell {
  border-radius: 22px; padding: 26px;
  background:
    radial-gradient(circle at 80% 10%, rgba(47, 211, 201, 0.14), transparent 45%),
    linear-gradient(180deg, #0D2231 0%, #081520 100%);
  border: 1.5px solid rgba(244, 196, 78, 0.34);
  box-shadow: 0 24px 60px rgba(0,0,0,.45);
  transition: background .35s, border-color .35s;
}
.board-shell.night {
  background:
    radial-gradient(circle at 80% 10%, rgba(185, 107, 255, 0.22), transparent 45%),
    radial-gradient(circle at 18% 90%, rgba(240, 93, 94, 0.16), transparent 45%),
    linear-gradient(180deg, #13132B 0%, #090C19 100%);
  border-color: rgba(185, 107, 255, 0.48);
}
.board-top {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px;
  padding-bottom: 18px; border-bottom: 1px solid var(--line-soft);
}
.ab-turn {
  font-family: var(--mono); font-size: 13px; font-weight: 700; letter-spacing: .12em;
  padding: 7px 14px; border-radius: 999px;
  background: rgba(46, 216, 123, 0.14); border: 1px solid rgba(46, 216, 123, 0.45); color: #9BFFCA;
}
.ab-turn.night { background: rgba(185, 107, 255, 0.18); border-color: rgba(185, 107, 255, 0.55); color: #E2BEFF; }
.depth-rail { display: flex; flex-wrap: wrap; gap: 8px; }
.d-node {
  padding: 6px 12px; border-radius: 8px; font-family: var(--mono); font-size: 11.5px; font-weight: 700;
  background: rgba(255,255,255,.05); color: var(--mute); border: 1px solid var(--line-soft);
}
.d-node.lit { background: rgba(244, 196, 78, 0.18); color: var(--y); border-color: var(--y); }
.cycle-btn {
  padding: 8px 14px; border-radius: 10px; border: 1px solid rgba(244, 196, 78, 0.5);
  background: rgba(244, 196, 78, 0.14); color: var(--y); font-family: var(--mono); font-size: 11.5px; font-weight: 700;
  cursor: pointer; transition: all .18s;
}
.cycle-btn.on { background: rgba(185, 107, 255, 0.25); border-color: #C78BFF; color: #F0D9FF; }
.ore-bar {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
  margin: 18px 0; padding: 12px 16px; border-radius: 12px; background: rgba(5, 14, 20, 0.66);
}
.ore-pips { display: flex; gap: 7px; }
.ore-pip {
  width: 24px; height: 12px; border-radius: 4px; background: rgba(255,255,255,.1);
  border: 1px solid rgba(255,255,255,.15); transition: all .22s;
}
.ore-pip.on { background: linear-gradient(90deg, var(--t), var(--g)); border-color: #A7FFF8; box-shadow: 0 0 12px rgba(47,211,201,.5); }
.ore-meta { font-family: var(--mono); font-size: 12.5px; color: #E2F1F8; }
.zones { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-bottom: 18px; }
.zone {
  padding: 18px; border-radius: 14px; background: rgba(6, 17, 25, 0.78);
  border: 1.5px dashed rgba(255,255,255,.18); transition: all .25s;
}
.zone.active { border-style: solid; border-color: var(--t); background: rgba(47, 211, 201, 0.08); }
.zone.contested { border-style: solid; border-color: var(--fire); background: rgba(240, 93, 94, 0.1); }
.zone.claimed { border-style: solid; border-color: var(--y); background: rgba(244, 196, 78, 0.1); }
.zone small { display: block; font-family: var(--mono); font-size: 11px; letter-spacing: .12em; text-transform: uppercase; color: var(--mute); margin-bottom: 6px; }
.zone b { display: block; font-size: 15.5px; color: #fff; margin-bottom: 6px; }
.zone .z-status { font-size: 13.5px; color: #CFE0EC; }
.ab-cap {
  margin: 0 0 20px; padding: 14px 16px; border-radius: 12px;
  background: rgba(244, 196, 78, 0.08); border-left: 3px solid var(--y);
  font-size: 14.5px; color: #EEF6FB;
}
.steps { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
.step {
  text-align: left; cursor: pointer; padding: 14px 16px; border-radius: 12px;
  background: rgba(7, 19, 27, 0.72); border: 1px solid var(--line-soft); color: var(--mute);
  transition: all .18s;
}
.step:hover { border-color: rgba(244, 196, 78, 0.4); color: #fff; }
.step.on { background: rgba(244, 196, 78, 0.14); border-color: var(--y); color: #fff; }
.step small { display: block; font-family: var(--mono); font-size: 11px; color: var(--y); margin-bottom: 4px; }
.step b { display: block; font-size: 14px; }

/* Products (#products) */
.prod-stage {
  border-radius: 22px; padding: 28px; margin-bottom: 28px;
  background:
    radial-gradient(circle at 50% 62%, rgba(47, 211, 201, 0.16), transparent 55%),
    linear-gradient(180deg, #0D2231 0%, #07131B 100%);
  border: 1px solid rgba(244, 196, 78, 0.28);
  text-align: center;
}
.prod-stage img { margin: 0 auto; max-height: 440px; width: auto; object-fit: contain; }
.sku-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; }
.sku-card {
  padding: 22px; border-radius: 16px; background: rgba(12, 31, 45, 0.72);
  border: 1px solid var(--line-soft); border-top: 2.5px solid var(--y);
}
.sku-card small { display: block; font-family: var(--mono); font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: var(--t); margin-bottom: 8px; }
.sku-card h3 { font-size: 18px; color: #fff; margin-bottom: 8px; }
.sku-card p { margin: 0; font-size: 14px; color: var(--mute); }

/* Physical + Digital Synergy (#synergy) */
.unlock-grid { display: grid; grid-template-columns: minmax(0, .86fr) minmax(0, 1.14fr); gap: 32px; align-items: start; }
.insert {
  padding: 26px; border-radius: 20px;
  background: linear-gradient(160deg, rgba(16, 40, 58, 0.92), rgba(7, 19, 27, 0.96));
  border: 1.5px solid rgba(244, 196, 78, 0.36);
}
.insert h3 { font-size: 24px; color: #fff; margin-bottom: 14px; }
.insert .ib { display: flex; justify-content: center; margin-bottom: 16px; }
.insert .ib img { max-height: 290px; width: auto; border-radius: 12px; box-shadow: 0 18px 34px rgba(0,0,0,.6); }
.code {
  margin-top: 14px; padding: 10px 14px; border-radius: 10px; text-align: center;
  font-family: var(--mono); font-size: 13px; font-weight: 700; letter-spacing: .08em;
  background: rgba(47, 211, 201, 0.12); border: 1px dashed rgba(47, 211, 201, 0.5); color: var(--t);
}
.unl { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin-bottom: 20px; }
.unl figure {
  margin: 0; padding: 18px; border-radius: 14px; background: rgba(7, 19, 27, 0.72);
  border: 1px solid var(--line-soft);
}
.unl figure b { display: block; font-size: 15px; color: var(--y); margin-bottom: 6px; }
.unl figure span { font-size: 13.5px; color: #CFE0EC; }
.flow { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.flow div {
  padding: 14px; border-radius: 12px; background: rgba(16, 40, 58, 0.65);
  border-top: 2px solid var(--g);
}
.flow small { display: block; font-family: var(--mono); font-size: 11px; color: var(--g); font-weight: 700; }
.flow b { display: block; font-size: 14px; color: #fff; margin: 4px 0 2px; }
.flow span { font-size: 12.5px; color: var(--mute); }
.wheel { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-top: 22px; }
.wheel > div {
  padding: 20px; border-radius: 16px; background: rgba(7, 19, 27, 0.72);
  border: 1px solid var(--line-soft);
}
.wheel h3 { font-size: 17px; color: var(--y); margin-bottom: 8px; }
.wheel p { margin: 0; font-size: 13.8px; color: var(--mute); }

/* GTM & Roadmap (#roadmap) */
.gtm-band { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; margin-bottom: 46px; }
.gtm-col {
  padding: 24px; border-radius: 18px; background: rgba(12, 31, 45, 0.78);
  border: 1px solid var(--line-soft); border-top: 3px solid var(--y);
}
.gtm-col small { display: block; font-family: var(--mono); font-size: 11.5px; font-weight: 700; letter-spacing: .12em; color: var(--g); margin-bottom: 8px; }
.gtm-col h3 { font-size: 19px; color: #fff; margin-bottom: 10px; }
.gtm-col p { margin: 0; font-size: 14.2px; color: #CFE0EC; }

.road { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; margin-bottom: 34px; }
.road > div {
  padding: 22px; border-radius: 16px; background: rgba(12, 31, 45, 0.68);
  border: 1px solid var(--line-soft); border-top: 3px solid var(--t, var(--y));
}
.road small { display: block; font-family: var(--mono); font-size: 11px; font-weight: 700; letter-spacing: .12em; color: var(--t, var(--y)); margin-bottom: 8px; }
.road h3 { font-size: 18px; color: #fff; margin-bottom: 8px; }
.road p { margin: 0; font-size: 13.8px; color: var(--mute); }

.op-strip { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
.op-step {
  padding: 16px 18px; border-radius: 14px; background: rgba(244, 196, 78, 0.06);
  border: 1px solid rgba(244, 196, 78, 0.24);
}
.op-step small { display: block; font-family: var(--mono); font-size: 11px; color: var(--y); }
.op-step b { display: block; font-size: 15px; color: #fff; margin: 4px 0; }
.op-step span { font-size: 13px; color: var(--mute); }

/* Commercial Terms Editorial Ledger (#terms) */
.terms-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 36px; }
.term-list { border-top: 1px solid rgba(244, 196, 78, 0.35); }
.term-row {
  display: grid; grid-template-columns: 190px minmax(0, 1fr); gap: 16px;
  padding: 16px 0; border-bottom: 1px solid var(--line-soft);
}
.term-row b { font-family: var(--mono); font-size: 12px; letter-spacing: .08em; text-transform: uppercase; color: var(--y); }
.term-row span { font-size: 14.5px; color: #DFEDF6; }

/* Track Record & 3-Leader RAG Team (#track-record) */
.track-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; margin-bottom: 32px; }
.track {
  padding: 26px; border-radius: 20px; background: rgba(7, 19, 27, 0.85);
  border: 1px solid var(--line-soft); border-top: 3px solid var(--y);
}
.track.coo { border-top-color: var(--t); }
.track.cco { border-top-color: var(--g); }
.track-head { display: flex; align-items: center; gap: 14px; margin-bottom: 18px; }
.badge {
  width: 50px; height: 50px; border-radius: 12px; flex: none;
  display: flex; align-items: center; justify-content: center;
  font-family: var(--mono); font-size: 13px; font-weight: 800; color: #07131B; background: var(--y);
}
.badge.coo { background: var(--t); }
.badge.cco { background: var(--g); }
.track h3 { font-size: 21px; color: #fff; }
.role-sub { font-size: 12.5px; color: var(--mute); margin-top: 2px; }
.tr-list { margin: 0; padding: 0; list-style: none; display: grid; gap: 12px; }
.tr-list li { font-size: 13.8px; color: #CFE0EC; padding-left: 14px; border-left: 2px solid rgba(255,255,255,.14); }
.tr-list li b { color: #fff; }

.proof-banner {
  display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); gap: 28px; align-items: center;
  padding: 26px 30px; border-radius: 20px;
  background: linear-gradient(135deg, rgba(16, 40, 58, 0.9), rgba(7, 19, 27, 0.95));
  border: 1px solid rgba(244, 196, 78, 0.3);
}
.proof-banner h3 { font-size: 22px; color: var(--y); margin-bottom: 10px; }
.proof-banner p { margin: 0 0 14px; font-size: 14.5px; color: #DFEDF6; }
.proof-pills { display: flex; flex-wrap: wrap; gap: 8px; }
.proof-boxes { display: flex; justify-content: center; align-items: center; gap: 14px; }
.proof-boxes img { max-height: 170px; width: auto; filter: drop-shadow(0 16px 26px rgba(0,0,0,.65)); }

/* Contact & Footer */
.contact { padding: 96px 0 80px; text-align: center; background: radial-gradient(circle at 50% 0%, rgba(244, 196, 78, 0.12), transparent 55%), var(--bg); }
.who {
  display: inline-flex; align-items: center; gap: 24px; text-align: left;
  margin-top: 28px; padding: 24px 32px; border-radius: 20px;
  background: rgba(12, 31, 45, 0.85); border: 1px solid rgba(244, 196, 78, 0.34);
}
.who img { height: 74px; width: auto; object-fit: contain; }
.who b { display: block; font-family: var(--display); font-size: 22px; color: #fff; }
.who i { display: block; font-style: normal; font-size: 13.5px; color: var(--t); margin-bottom: 8px; }
footer {
  padding: 28px 24px 42px; text-align: center; font-size: 12.5px; color: #87A3B5;
  border-top: 1px solid var(--line-soft); background: #050E14; line-height: 1.7;
}
footer b { display: block; color: var(--y); margin-bottom: 6px; font-size: 13px; }

/* Responsive Breakpoints */
@media (max-width: 1080px) {
  .hero-grid, .intro-grid, .card-inspector, .unlock-grid, .proof-banner, .terms-grid { grid-template-columns: 1fr; }
  .rar { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .stats, .sku-grid, .road, .op-strip, .wheel, .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .track-grid, .gtm-band, .zones { grid-template-columns: 1fr; }
  .hfan { height: 370px; margin-top: 14px; }
  .hfan .hc { width: 196px; }
  .hfan .hc.mid { width: 220px; }
}
@media (max-width: 680px) {
  .wrap { width: calc(100% - 28px); }
  .bar { padding: 10px 14px; gap: 10px; }
  .bar .brand span { display: none; }
  .bar .brand img { height: 32px; }
  .bar nav { gap: 12px; }
  .bar nav a { font-size: 11px; }
  .s { padding: 72px 0; }
  .hero { padding-top: 84px; }
  .hero-logo { width: min(260px, 82%); }
  .hfan { height: 310px; }
  .hfan .hc { width: 150px; }
  .hfan .hc.mid { width: 172px; }
  .stats, .rar, .sku-grid, .unl, .flow, .wheel, .road, .op-strip, .steps { grid-template-columns: 1fr; }
  .rar { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
  .tcard { width: 96px; margin: 0 -14px; }
  .fan { min-height: 210px; }
  .term-row { grid-template-columns: 1fr; gap: 4px; }
  .who { flex-direction: column; text-align: center; padding: 22px 20px; }
  .proof-boxes img { max-height: 126px; }
}
"""

JS = f"""(function(){{
'use strict';
var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var targets = [].slice.call(document.querySelectorAll('.rv'));

function count(n){{
  if(n._done) return; n._done = 1; if(reduce) return;
  var to = parseFloat(n.getAttribute('data-count')), dec = +n.getAttribute('data-dec') || 0,
      pre = n.getAttribute('data-pre') || '', suf = n.getAttribute('data-suf') || '';
  var t0 = null, dur = 1200, finalTxt = n.textContent;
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
  }}, {{ rootMargin: '0px 0px -6% 0px', threshold: 0.05 }});
  targets.forEach(function(el){{ io.observe(el); }});
}}

var CARDS = {json.dumps(data['cards'])};
var PHASES = {json.dumps(data['phases'])};

var rarFigs = [].slice.call(document.querySelectorAll('.rar figure'));
function selectCard(key){{
  var d = CARDS[key]; if(!d) return;
  rarFigs.forEach(function(f){{ f.classList.toggle('active', f.getAttribute('data-card') === key); }});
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
rarFigs.forEach(function(fig){{
  var c = fig.querySelector('.card');
  if(c){{
    c.addEventListener('pointermove', function(e){{
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left)/r.width - .5, y = (e.clientY - r.top)/r.height - .5;
      c.style.setProperty('--ry', (x * 18).toFixed(1) + 'deg');
      c.style.setProperty('--rx', (-y * 18).toFixed(1) + 'deg');
    }});
    c.addEventListener('pointerleave', function(){{
      c.style.setProperty('--ry', '0deg'); c.style.setProperty('--rx', '0deg');
    }});
  }}
  fig.addEventListener('click', function(){{ selectCard(fig.getAttribute('data-card')); }});
}});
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
var zones = {{
  hero: document.getElementById('zone-hero'),
  biome: document.getElementById('zone-biome'),
  boss: document.getElementById('zone-boss')
}};
var nightOverride = null;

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
  nightOverride = null;
  applyNight(!!ph.isNight);
}}

steps.forEach(function(s, i){{ s.addEventListener('click', function(){{ setPhase(i); }}); }});
if(cycleBtn){{
  cycleBtn.addEventListener('click', function(){{
    var cur = boardShell.classList.contains('night');
    nightOverride = !cur;
    applyNight(nightOverride);
  }});
}}
setPhase(0);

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
<meta name="theme-color" content="#07131B">
<title>Terraria: The Trading Card Game | Licensing Proposal for Re-Logic</title>
<script>document.documentElement.classList.add('js');</script>
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="bar">
  <div class="brand">
    <img src="assets/rag/royal-authority-logo.png" alt="Royal Authority Games">
    <span>Royal Authority Games &middot; Terraria TCG Proposal</span>
  </div>
  <nav>
    <a href="#opportunity">Opportunity</a>
    <a href="#proposal">Proposal</a>
    <a href="#cards">Cards</a>
    <a href="#gameplay">Gameplay</a>
    <a href="#products">Products</a>
    <a href="#synergy">Physical + Digital</a>
    <a href="#roadmap">Roadmap</a>
    <a href="#terms">Terms</a>
    <a href="#track-record">Track Record</a>
  </nav>
  <span class="progress" id="progress"></span>
</header>

<section class="hero" id="top">
  <div class="hero-bg-photo" aria-hidden="true"></div>
  <svg class="aura" viewBox="0 0 1000 1000" aria-hidden="true">
    <defs>
      <linearGradient id="aurag" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#F4C44E"/>
        <stop offset=".5" stop-color="#2ED87B"/>
        <stop offset="1" stop-color="#2FD3C9"/>
      </linearGradient>
      <radialGradient id="auraf">
        <stop offset=".55" stop-color="#2FD3C9" stop-opacity="0"/>
        <stop offset="1" stop-color="#2ED87B" stop-opacity=".28"/>
      </radialGradient>
    </defs>
    <circle cx="500" cy="500" r="465" fill="url(#auraf)"/>
    <circle class="ring" cx="500" cy="500" r="380"/>
    <circle class="ring2" cx="500" cy="500" r="295"/>
  </svg>

  <div class="wrap">
    <div class="hero-grid">
      <div>
        <div class="hero-brand-lockup rv">
          <img src="assets/rag/royal-authority-logo.png" alt="Royal Authority Games logo">
          <span>Prepared for Re-Logic &amp; Bits + Pixels</span>
        </div>
        <img class="hero-logo rv" style="--d:1" src="assets/terraria-logo.png" alt="Terraria">
        <div class="ttag rv" style="--d:1">Official Tabletop Trading Card Game Proposal</div>
        <h1 class="rv" style="--d:2">Bring <span class="y">Terraria</span> to the card table.</h1>
        <div class="tag rv" style="--d:3">Dig, craft, survive Nightfall, and battle iconic Pre-Hardmode bosses in a flagship physical TCG built for weekly local game store play and lifelong collectors.</div>
        <div class="meta rv" style="--d:4">
          <span class="pill hot">Set 1: Beneath the World (120 Cards)</span>
          <span class="pill elx">6 Collector Rarity Tiers</span>
          <span class="pill">DRM-Free Cosmetic Pack Codes</span>
        </div>
        <div class="hero-cta-row rv" style="--d:5">
          <a class="btn-primary" href="#cards">Inspect the Cards</a>
          <a class="btn-ghost" href="#gameplay">Try the Turn Demo</a>
        </div>
      </div>

      <div class="hfan" aria-label="Featured Terraria TCG sample cards">
        <figure class="hc" style="--x:-56%;--yy:6%;--rot:-12deg"><img src="assets/cards_v8/card-solar-vanguard.png" alt="Solar Vanguard Terrarian Hero sample card"></figure>
        <figure class="hc" style="--x:56%;--yy:6%;--rot:12deg"><img src="assets/cards_v8/tier-3-fullart.png" alt="Eater of Worlds Full Art sample card"></figure>
        <figure class="hc mid" style="--x:0%;--yy:-4%;--rot:0deg"><img src="assets/cards_v8/tier-4-gold.png" alt="Queen Bee Etched Gold Foil sample card" fetchpriority="high"></figure>
      </div>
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
  <div class="credit">Sample concept cards and product mockups, subject to Re-Logic license and brand approval. Official Terraria artwork belongs to Re-Logic.</div>
</section>

<section class="s" id="opportunity">
  <div class="wrap">
    <div class="k rv"><span class="marker">!</span>The Opportunity</div>
    <h2 class="rv" style="--d:1">One of gaming's greatest worlds.<br>Still <span class="y">unclaimed</span> in TCGs.</h2>
    <div class="tape"></div>
    <div class="stats">
      <div class="stat rv" style="--c1:var(--y)"><div class="n" data-count="70" data-suf="M+">70M+</div><div class="l">Copies Sold Worldwide</div><p>One of the best-selling video games of all time across PC, console, and mobile.</p></div>
      <div class="stat rv" style="--d:1;--c1:var(--g)"><div class="n" data-count="489886">489,886</div><div class="l">Peak Steam CCU</div><p>Massive evergreen daily playerbase heading into Terraria's 15th Anniversary era.</p></div>
      <div class="stat rv" style="--d:2;--c1:var(--t)"><div class="n" data-count="97" data-suf="%+">97%+</div><div class="l">Overwhelmingly Positive</div><p>Over 1,000,000 Steam reviews with enduring goodwill for Re-Logic's player-first ethos.</p></div>
      <div class="stat rv" style="--d:3;--c1:var(--fire)"><div class="n">ZERO</div><div class="l">Active Official TCG</div><p>Proven tabletop demand (£1.63M / 15,237-backer board game KS), yet no trading card game.</p></div>
    </div>
    <p class="bigline rv">Terraria already has the progression loop TCG players obsess over: <span class="y">biomes, ore mining, weapon crafting, day/night ambushes, and escalating boss fights.</span> A physical TCG turns Re-Logic's beloved sandbox into a year-round tabletop ecosystem across hundreds of local game stores.</p>
    <p class="sources-note">Sources: Re-Logic official sales milestones (70M+ copies); SteamDB (489,886 peak concurrent players; 1M+ Steam reviews at 97%+ positive); Kickstarter (Paper Fort Games Terraria: The Board Game, £1,632,126 pledged by 15,237 backers, 2024).</p>
  </div>
</section>

<section class="s alt" id="proposal">
  <div class="wrap">
    <div class="k rv"><span class="marker">1</span>The Proposal</div>
    <h2 class="rv" style="--d:1">A flagship TCG built for<br><span class="y">play &amp; retail velocity.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Royal Authority Games proposes a worldwide exclusive Trading Card Game partnership with Re-Logic, built from the ground up with an original Terraria-native game engine, 100% hand-illustrated artwork (zero AI art), and a Kickstarter-to-global-hobby-retail launch engine.</p>
    <div class="intro-grid">
      <div>
        <div class="pillar rv"><h3>Set 1: Beneath the World (120-Card Pre-Hardmode Core)</h3><p>48 Common, 36 Uncommon, 24 Rare, and 12 Mythic cards anchoring Terraria's iconic Pre-Hardmode journey: Surface Forest, Glowing Mushroom, Jungle Hive, Corruption, Dungeon, and Underworld, climaxing with Wall of Flesh.</p></div>
        <div class="pillar rv" style="--d:1"><h3>50-Card Decks + 1 Hero Built for Box Velocity</h3><p>Fast 15 to 20 minute matches with zero dead land draws. Players dig through Depth 1 to 4, mine Ore from their Active Biome, forge weapons onto their Terrarian Hero, and summon Nightfall bosses.</p></div>
        <div class="pillar rv" style="--d:2"><h3>6 Collector Rarity Tiers &amp; Weekly LGS Play</h3><p>Normal, Foil, Borderless Full Art, Etched Gold, Serialized (/100), and an optional retro 16-bit tribute chase tier paired with DRM-free cosmetic pack codes and structured local store leagues.</p></div>
      </div>
      <div>
        <div class="k" style="justify-content:center;width:100%">Set 1 Sample Card Showcase</div>
        <div class="fan">
          <figure class="tcard"><img src="assets/cards_v8/card-the-guide.png" alt="The Guide Town NPC sample card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v8/card-solar-vanguard.png" alt="Solar Vanguard Hero sample card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v8/tier-4-gold.png" alt="Queen Bee Etched Gold Foil sample card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v8/card-glowing-mushroom.png" alt="Glowing Mushroom Biome sample card" loading="lazy"></figure>
          <figure class="tcard"><img src="assets/cards_v8/card-shadow-seeker.png" alt="Shadow Seeker Hero sample card" loading="lazy"></figure>
        </div>
        <p class="cap"><b>SAMPLE</b> concept cards rendered at standard 2.5" x 3.5" TCG proportions. Final mechanics, framing, and commissioned illustrations subject to Re-Logic approval.</p>
      </div>
    </div>
  </div>
</section>

<section class="s" id="cards">
  <div class="wrap">
    <div class="k rv"><span class="marker">2</span>Interactive 6-Tier Card Showcase</div>
    <h2 class="rv" style="--d:1">Six collector tiers.<br><span class="y">Every pack tells a story.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">From crisp tournament-grade Normals to Etched Gold frames and Serialized /100 collector chases. Hover any card to tilt in 3D, or click to inspect its exact Set 1 stats, Ore cost, and Pre-Hardmode rules.</p>
    <div class="tiers rv">
      <span style="--t:#D7E6F0">01 Normal</span>
      <span style="--t:var(--b)">02 Foil</span>
      <span style="--t:var(--g)">03 Full Art</span>
      <span style="--t:var(--y)">04 Etched Gold</span>
      <span style="--t:var(--fire)">05 Serialized /100</span>
      <span style="--t:var(--ep)">06 Video Game Alt-Art</span>
    </div>

    <div class="rar">
      <figure class="rv" data-card="eye" style="--d:0">
        <div class="card"><img src="assets/cards_v8/tier-1-normal.png" alt="Eye of Cthulhu Tier 1 Normal card" loading="lazy"></div>
        <figcaption><b>Eye of Cthulhu</b><i>Tier 01 &middot; Normal</i></figcaption>
      </figure>
      <figure class="rv" data-card="nights_edge" style="--d:1">
        <div class="card"><img src="assets/cards_v8/tier-2-foil.png" alt="Night's Edge Tier 2 Foil card" loading="lazy"></div>
        <figcaption><b>Night's Edge</b><i>Tier 02 &middot; Foil</i></figcaption>
      </figure>
      <figure class="rv" data-card="eater" style="--d:2">
        <div class="card"><img src="assets/cards_v8/tier-3-fullart.png" alt="Eater of Worlds Tier 3 Full Art card" loading="lazy"></div>
        <figcaption><b>Eater of Worlds</b><i>Tier 03 &middot; Full Art</i></figcaption>
      </figure>
      <figure class="rv active" data-card="queen_bee" style="--d:3">
        <div class="card"><img src="assets/cards_v8/tier-4-gold.png" alt="Queen Bee Tier 4 Etched Gold card" loading="lazy"></div>
        <figcaption><b>Queen Bee</b><i>Tier 04 &middot; Gold</i></figcaption>
      </figure>
      <figure class="rv" data-card="wall_of_flesh" style="--d:4">
        <div class="card"><img src="assets/cards_v8/tier-5-serialized.png" alt="Wall of Flesh Tier 5 Serialized card" loading="lazy"></div>
        <figcaption><b>Wall of Flesh</b><i>Tier 05 &middot; Serialized</i></figcaption>
      </figure>
      <figure class="rv" data-card="skeletron" style="--d:5">
        <div class="card"><img src="assets/cards_v8/tier-6-vg-altart.png" alt="Skeletron Tier 6 Video Game Alt-Art card" loading="lazy"></div>
        <figcaption><b>Skeletron</b><i>Tier 06 &middot; Retro Tribute</i></figcaption>
      </figure>
    </div>

    <div class="card-inspector rv" id="card-inspector">
      <div>
        <div class="ci-head">
          <span class="ci-badge" id="ci-tier">Tier 04 &middot; Gold</span>
          <span class="ci-badge sub" id="ci-rarity">Etched Gold Foil &middot; BTW 051/120</span>
          <span class="ci-badge sub" id="ci-role">Boss &middot; Jungle Hive &middot; Swarm</span>
        </div>
        <h3 id="ci-name" style="font-size:clamp(26px,3vw,36px);color:var(--y)">Queen Bee</h3>
        <div class="ci-stats">
          <div class="ci-stat"><b>Cost:</b> <span id="ci-cost">5 Ore</span></div>
          <div class="ci-stat"><b>Attack:</b> <span id="ci-atk">6 ATK</span></div>
          <div class="ci-stat"><b>Health:</b> <span id="ci-hp">10 HP</span></div>
          <div class="ci-stat"><b>Unlock:</b> <span id="ci-depth">Depth 2</span></div>
        </div>
      </div>
      <div class="ci-abilities">
        <div class="ci-box">
          <small id="ci-trig-t">Royal Swarm &amp; Enraged</small>
          <p id="ci-trig-p">When Queen Bee attacks, summon two 1/1 Hornet tokens with Swift. Gains +2 ATK outside a Jungle Biome.</p>
        </div>
        <div class="ci-box ult">
          <small>Collector Print Treatment</small>
          <p id="ci-lore-p">Etched metallic gold frame and micro-textured foil finish.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="s alt" id="gameplay">
  <div class="wrap">
    <div class="k rv"><span class="marker">3</span>Interactive Tabletop Demo</div>
    <h2 class="rv" style="--d:1">Dig deeper. Forge gear.<br><span class="y">Survive Nightfall.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">An original game engine built specifically for Terraria. Click through all 4 Depth stages below or toggle the Day/Night cycle to see how Biomes, Ore mining, weapon crafting, and Pre-Hardmode bosses play out on the table.</p>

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

      <div class="ore-bar">
        <div class="ore-pips" aria-label="Active Ore Gauge">
          <span class="ore-pip on"></span><span class="ore-pip on"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
          <span class="ore-pip"></span><span class="ore-pip"></span>
        </div>
        <div class="ore-meta"><b id="ab-ore-txt">2 / 8 Ore &middot; Active Forest Biome</b> &nbsp;|&nbsp; <span id="ab-hero-txt">Solar Vanguard (20 HP)</span></div>
      </div>

      <div class="zones">
        <div class="zone active" id="zone-hero">
          <small>Zone 01 &middot; Terrarian Hero</small>
          <b>Hero &amp; Forged Weapons</b>
          <div class="z-status">Solar Vanguard (20 HP) &middot; Dig &amp; Forge (+1 Ore)</div>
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

<section class="s" id="products">
  <div class="wrap">
    <div class="k rv"><span class="marker">4</span>Wave 1 Product Architecture</div>
    <h2 class="rv" style="--d:1">Shelf-ready <span class="y">TCG SKUs</span><br>built for hobby stores.</h2>
    <div class="tape"></div>
    <p class="lead rv">True trading card game retail packaging engineered for countertop visibility, release-weekend sealed play, and repeat booster velocity across local game stores and direct collector bundles.</p>

    <div class="prod-stage rv">
      <img src="assets/packaging_v7/packaging-lineup-3d.png" alt="Terraria TCG Wave 1 3D product lineup: 24-pack open-tray booster display, duel slipcase, starter decks, and foil booster packs" loading="lazy">
    </div>

    <div class="sku-grid">
      <article class="sku-card rv">
        <small>SKU 01 &middot; Core Driver</small>
        <h3>12-Card Foil Booster Pack</h3>
        <p>Four collectible pack artworks featuring 1 guaranteed Foil per pack, rare chase slots across all 6 collector tiers, and 1 DRM-free cosmetic voucher card.</p>
      </article>
      <article class="sku-card rv" style="--d:1">
        <small>SKU 02 &middot; LGS Countertop</small>
        <h3>24-Pack Booster Display</h3>
        <p>Open-tray retail countertop display showcasing upright foil packs for local game store draft pods, sealed release events, and collector box openings.</p>
      </article>
      <article class="sku-card rv" style="--d:2">
        <small>SKU 03 &middot; Onboarding</small>
        <h3>Ready-to-Play Starter Decks</h3>
        <p>Two balanced 50-card decks (Solar Vanguard vs. Shadow Seeker) with Depth dials, Day/Night tokens, quick-start rules, and a companion cosmetic voucher.</p>
      </article>
      <article class="sku-card rv" style="--d:3">
        <small>SKU 04 &middot; Launch Collector</small>
        <h3>2-Player Duel &amp; Collector Box</h3>
        <p>Premium slipcase housing both starter decks, bonus booster packs, metallic Depth trackers, and an exclusive alternate-art foil promo.</p>
      </article>
    </div>
    <p class="cap"><b>SAMPLE</b> concept 3D packaging renders at true TCG retail proportions. Final packaging artwork and SKU specifications subject to Re-Logic approval.</p>
  </div>
</section>

<section class="s alt" id="synergy">
  <div class="wrap">
    <div class="k rv"><span class="marker">5</span>Physical + Digital Synergy</div>
    <h2 class="rv" style="--d:1">Pack-to-game rewards.<br><span class="y">Zero microtransactions.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Crack the pack. Redeem a single-use cosmetic voucher. Every sealed Terraria TCG Booster Pack connects tabletop play to Re-Logic's PC and console worlds with zero microtransactions and zero mandatory accounts.</p>

    <div class="unlock-grid">
      <div class="insert rv">
        <div class="k" style="color:var(--y)">Physical Pack Insert (Proposed)</div>
        <h3>Terraria Cosmetic Voucher</h3>
        <div class="ib"><img src="assets/cards_v8/card-digital-code.png" alt="Terraria TCG Cosmetic Voucher sample insert card" loading="lazy"></div>
        <div class="code">TRR-0000 &middot; Sample only, no reward</div>
        <p style="color:var(--mute);font-size:14px;margin:14px 0 0">100% Cosmetic &middot; Zero Pay-to-Win &middot; Zero Always-Online DRM. Redeemable via Steam/console DLC keys or lightweight web portal, subject to Re-Logic approval.</p>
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

    <h3 class="rv" style="margin-top:64px;font-size:clamp(26px,3.2vw,40px)">A two-way <span class="y">Terraria flywheel.</span></h3>
    <div class="wheel">
      <div class="rv"><h3>Physical Packs</h3><p>Boosters, Starter Decks, and Collector Boxes drive fresh engagement back into Re-Logic's PC and console worlds.</p></div>
      <div class="rv" style="--d:1"><h3>Re-Logic Ecosystem</h3><p>Steam News, Discord, and social co-marketing introduce millions of active Terraria fans to the physical TCG at launch.</p></div>
      <div class="rv" style="--d:2"><h3>LGS Biome Nights</h3><p>Weekly local game store tournaments turn digital Terraria players into thriving real-world tabletop communities.</p></div>
      <div class="rv" style="--d:3"><h3>Collector Chase</h3><p>Foil, Full Art, Etched Gold, Serialized /100, and retro pixel-tribute chase cards reward collectors across every set release.</p></div>
    </div>
  </div>
</section>

<section class="s" id="roadmap">
  <div class="wrap">
    <div class="k rv"><span class="marker">6</span>Go-To-Market &amp; Expansion Roadmap</div>
    <h2 class="rv" style="--d:1">Kickstarter first.<br><span class="y">Global hobby retail forever.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">A disciplined three-stage commercial launch that validates demand before full print commitment, transitions seamlessly into worldwide hobby distribution, and sustains momentum with 2 to 3 expansions per year.</p>

    <div class="gtm-band">
      <div class="gtm-col rv">
        <small>STAGE 01 &middot; DEMAND VALIDATION</small>
        <h3>Kickstarter Launch Event</h3>
        <p>Validates global demand before full print commitment, backed by our in-house pre-launch ad and creator seeding engine, 3-beat Re-Logic co-marketing, and a Verified Retailer tier. Our team has run 6 successful Kickstarter campaigns for Alpha Clash.</p>
      </div>
      <div class="gtm-col rv" style="--d:1">
        <small>STAGE 02 &middot; POST-KS DISTRIBUTION</small>
        <h3>Global Hobby Retail</h3>
        <p>Immediate rollout to hundreds of local game stores across North America, Europe, Asia, LATAM, and Australia through Tier-1 hobby distributors at 40% of MSRP wholesale, supported by store demo kits and release events.</p>
      </div>
      <div class="gtm-col rv" style="--d:2">
        <small>STAGE 03 &middot; EVERGREEN CADENCE</small>
        <h3>2 to 3 Sets Per Year + OP</h3>
        <p>Continual expansion releases timed with Organized Play seasons, backed by our team's proven track record running premier tabletop events up to 8,000 players.</p>
      </div>
    </div>

    <div class="k rv">Multi-Set Expansion Cadence (Proposed)</div>
    <div class="road">
      <div style="--t:var(--g)"><small>SET 1 &middot; LAUNCH</small><h3>Beneath the World</h3><p>120-card Pre-Hardmode core anchoring Depth 1 to 4, Day/Night Boss Encounters, Glowing Mushroom, Eye of Cthulhu, Queen Bee, Skeletron, Eater of Worlds, and Wall of Flesh.</p></div>
      <div style="--t:var(--y)"><small>SET 2 &middot; EXPANSION 2</small><h3>Spirits of Light &amp; Dark</h3><p>Hardmode awakens. Introduces The Hallow, Mechanical Bosses, Hardmode Ore veins, and expanded biome tug-of-war synergies.</p></div>
      <div style="--t:var(--t)"><small>SET 3 &middot; EXPANSION 3</small><h3>Celestial Pillars</h3><p>Endgame escalation featuring Lunatic Cultist, Pillar invasions, Moon Lord climax encounters, and high-tier endgame weaponry.</p></div>
      <div style="--t:var(--ep)"><small>SET 4 &middot; EXPANSION 4</small><h3>Journey's End &amp; Raids</h3><p>Cooperative multiplayer Boss Raid store kits, seasonal biome formats, and community-driven local game store league play.</p></div>
    </div>

    <div class="k rv">Global Organized Play Ladder</div>
    <div class="op-strip rv">
      <div class="op-step"><small>TIER 01 &middot; WEEKLY</small><b>Weekly Biome Nights</b><span>Store promo cards, league participation kits, and beginner learn-to-play nights.</span></div>
      <div class="op-step"><small>TIER 02 &middot; SEASONAL</small><b>Store Championships</b><span>Exclusive champion playmats, alternate-art promos, and regional qualifier points.</span></div>
      <div class="op-step"><small>TIER 03 &middot; PREMIER</small><b>Regionals &amp; Nationals</b><span>Major travel events, collector showcases, and invitations to Worlds.</span></div>
      <div class="op-step"><small>TIER 04 &middot; ANNUAL</small><b>Terraria TCG Worlds</b><span>Annual global championship celebrating competitive play and community creators.</span></div>
    </div>
    <p class="cap">Organized Play season dates will be announced in upcoming releases.</p>
  </div>
</section>

<section class="s alt" id="terms">
  <div class="wrap">
    <div class="k rv"><span class="marker">7</span>Commercial Framework (For Discussion)</div>
    <h2 class="rv" style="--d:1">Clean, aligned <span class="y">deal terms.</span></h2>
    <div class="tape"></div>
    <p class="lead rv">Structured to align long-term royalties across every channel while giving Re-Logic 100% creative approval and explicit protection for existing Terraria licensees.</p>

    <div class="terms-grid rv">
      <div class="term-list">
        <div class="term-row"><b>Contracting Entity</b><span>Royal Authority Games LLC (Wyoming LLC)</span></div>
        <div class="term-row"><b>Royalty Rate</b><span>10.0% flat royalty on net sales across all channels (Kickstarter, direct-to-consumer, and 40% of MSRP hobby wholesale post-Kickstarter)</span></div>
        <div class="term-row"><b>Minimum Guarantee</b><span>Structured recoupable Minimum Guarantee (25% to 35% signing advance with production and launch milestones, for discussion)</span></div>
        <div class="term-row"><b>Territory &amp; Scope</b><span>Worldwide exclusive Trading Card Game rights, with explicit carve-out preserving Paper Fort Games' Terraria: The Board Game</span></div>
      </div>
      <div class="term-list">
        <div class="term-row"><b>Initial Term</b><span>3-year initial term with 2-year mutual renewal option, targeting 2 to 3 expansion sets per year</span></div>
        <div class="term-row"><b>Approvals &amp; SLA</b><span>100% Re-Logic creative sign-off on all artwork, lore, packaging, and digital vouchers with a 10-business-day approval SLA</span></div>
        <div class="term-row"><b>Art &amp; Print Quality</b><span>100% human-commissioned artwork (zero AI-generated art) printed on 330 gsm black-core tournament card stock</span></div>
        <div class="term-row"><b>Reporting &amp; Sell-Off</b><span>Quarterly royalty statements with standard audit rights and a 180-day post-term sell-off period</span></div>
      </div>
    </div>
  </div>
</section>

<section class="s" id="track-record">
  <div class="wrap">
    <div class="k rv"><span class="marker">8</span>Track Record &amp; Leadership</div>
    <h2 class="rv" style="--d:1;margin-bottom:32px">Built from design <span class="y">to shelf.</span></h2>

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
          <li><b>Licensing &amp; Commercial Partnerships.</b> Directs licensor relations, commercial deal structure, and partner execution across Royal Authority Games' licensed TCG slate.</li>
          <li><b>Turnkey Partner Alignment.</b> Unites commercial leadership with Alexander Alexopoulos's global retail and organized play operations and Ridge Kiley's creative game design for Re-Logic.</li>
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
          <li><b>Creator of Alpha Clash.</b> Creator of Alpha Clash, Rising Empire Studios' original hero-based TCG, and CEO of Rising Empire Studios.</li>
          <li><b>Game Design &amp; Set Architecture.</b> Leads core TCG engine design, set mechanics, rarity curves, and collector chase architecture across Royal Authority Games' original and licensed TCG slate.</li>
          <li><b>Global Retail &amp; Distribution Track Record.</b> Proven execution taking an original TCG through 6 successful Kickstarter campaigns, 11 sets released since 2023, and hundreds of local game stores across 5 continents.</li>
          <li><b>Complete Design-to-Shelf Leadership.</b> Paired with Garett's commercial execution and Alex's retail and organized play leadership, Re-Logic gets a single turnkey partner from game design to weekly store play.</li>
        </ul>
      </div>
    </div>

    <div class="proof-banner rv">
      <div>
        <div class="k" style="margin-bottom:8px">Proven Shipped TCG Execution</div>
        <h3>11 TCG Sets Shipped. 6 Kickstarters Funded. 8,000-Player Events.</h3>
        <p>Our leadership team has designed, printed, distributed, and supported physical trading card games across hundreds of local game stores in North America, Europe, Asia, LATAM, and Australia, combining Rising Empire Studios' Alpha Clash original TCG track record with decades of licensed TCG and organized play leadership.</p>
        <div class="proof-pills">
          <span class="pill hot">6 Funded Kickstarters</span>
          <span class="pill elx">11 Sets Released Since 2023</span>
          <span class="pill">8,000-Player Premier Events</span>
          <span class="pill">5-Continent Hobby Distribution</span>
        </div>
      </div>
      <div class="proof-boxes">
        <img src="assets/rag/box_nexus.png" alt="Alpha Clash Awakening booster display box shipped by Rising Empire Studios" loading="lazy">
        <img src="assets/rag/box_eoe.png" alt="Alpha Clash Eye of the Storm booster display box shipped by Rising Empire Studios" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="contact" id="contact">
  <div class="wrap">
    <div class="k rv" style="justify-content:center">Next Step</div>
    <h2 class="rv" style="--d:1">Ready to bring <span class="y">Terraria</span><br>to every game store table?</h2>
    <p class="lead rv" style="margin:18px auto 0;text-align:center">Let's schedule a 20-minute introductory call with Re-Logic and Bits + Pixels to walk through the Set 1 prototype, art direction, and licensing terms.</p>
    <div class="who rv" style="--d:2">
      <img src="assets/rag/royal-authority-logo.png" alt="Royal Authority Games logo">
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
  <b>Confidential Licensing Concept Proposal &middot; Prepared for Re-Logic &amp; Bits + Pixels</b>
  Concept products, gameplay mechanics, and sample cards are illustrative and subject to license agreement and Re-Logic brand approval. Terraria and all related logos, characters, artwork, and marks are trademarks of Re-Logic and belong to their respective owner. Paper Fort Games' Terraria: The Board Game is explicitly carved out of this TCG-only proposal. Alpha Clash, My Hero Academia, Disney Lorcana, Bandai, and other referenced marks belong to their respective owners.<br>
  &copy; 2026 Royal Authority Games LLC
</footer>

<script src="main.js"></script>
</body>
</html>
"""

(ROOT / "style.css").write_text(CSS)
(ROOT / "main.js").write_text(JS)
(ROOT / "index.html").write_text(HTML)
print("Wrote Terraria v8 interactive microsite:",
      f"index.html ({len(HTML)//1024}KB), style.css ({len(CSS)//1024}KB), main.js ({len(JS)//1024}KB)")
