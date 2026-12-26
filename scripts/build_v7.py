import re

with open("/workspace/terraria-tcg-pitch-deck/index.html", "r") as f:
    html = f.read()

# Global asset folder switch: cards_v6 -> cards_v7, packaging_v6 -> packaging_v7
html = html.replace("assets/cards_v6/", "assets/cards_v7/")
html = html.replace("assets/packaging_v6/", "assets/packaging_v7/")
html = html.replace("card-glowing-cavern.png", "card-glowing-mushroom.png")
html = html.replace("Glowing Cavern", "Glowing Mushroom")
html = html.replace("180-Card", "120-Card")
html = html.replace("180-card", "120-card")

# ---- SLIDE 01: Title + drop "Official" on unapproved concept + Painterly Hero Trio (zero pixel sprites!) ----
html = html.replace(
    "<title>Terraria: Trading Card Game | Official Licensor Pitch Deck</title>",
    "<title>Terraria: Trading Card Game | Licensor Pitch Deck</title>"
)
html = html.replace(
    "Official Licensor Pitch Presented to Re-Logic &amp; Bits + Pixels · Confidential Concept",
    "Licensor Proposal Presented to Re-Logic &amp; Bits + Pixels · Confidential Concept"
)
old_s1_fan = '''          <div class="s1-fan anim-scale d3">
            <img class="s1-card s1-c1 float-slow" src="assets/cards_v7/card-solar-vanguard.png" alt="Solar Vanguard Hero Card" />
            <div class="s1-card s1-c2 foil-wrap float-med">
              <img style="width:100%;display:block;" src="assets/cards_v7/tier-6-vg-altart.png" alt="Moon Lord Video Game Alternate Art Card" />
            </div>
            <img class="s1-card s1-c3 float-slow" src="assets/cards_v7/tier-4-gold.png" alt="Queen Bee Gold Foil Card" />
          </div>'''
new_s1_fan = '''          <div class="s1-fan anim-scale d3">
            <img class="s1-card s1-c1 float-slow" src="assets/cards_v7/card-solar-vanguard.png" alt="Solar Vanguard Hero Card" />
            <div class="s1-card s1-c2 foil-wrap float-med">
              <img style="width:100%;display:block;" src="assets/cards_v7/tier-4-gold.png" alt="Queen Bee Gold Foil Card" />
            </div>
            <img class="s1-card s1-c3 float-slow" src="assets/cards_v7/tier-3-fullart.png" alt="Eater of Worlds Full Art Card" />
          </div>'''
assert old_s1_fan in html, "s1_fan mismatch"
html = html.replace(old_s1_fan, new_s1_fan)

# ---- SLIDE 02: Mark 10.0% royalty as Proposed, clean 120-Card Base Set ----
html = html.replace("10.0% Minimum Royalty", "Proposed 10.0% Flat Royalty")
html = html.replace("10.0% minimum royalty", "proposed 10.0% flat royalty")

# ---- SLIDE 03: Remove floating Empress of Light sprite cutout + add 2026 15th Anniversary proof + source footnote ----
html = re.sub(r'<img[^>]*sprite-empress-of-light\.png[^>]*>', '', html, count=1)
html = html.replace(
    '<span>ROYAL AUTHORITY GAMES LLC · 03 / 15</span>',
    '<span class="src-note">Sources: Re-Logic official milestones (70M+ copies); SteamDB (489,886 peak CCU; 97% positive across 1M+ reviews); 2026 15th Anniversary era.</span><span>ROYAL AUTHORITY GAMES LLC · 03 / 15</span>'
)

# ---- SLIDE 05: Depth 4 canonical Wall of Flesh -> Hardmode trigger ----
html = re.sub(
    r'(<div class="s5-dnum">DEPTH 04[^<]*</div>\s*<h4>[^<]*</h4>\s*<p>)[^<]*(</p>)',
    r'\1Descend to the Underworld, equip endgame Pre-Hardmode relics, and unleash the Wall of Flesh to trigger Hardmode.\2',
    html
)

# ---- SLIDE 06: Top-down stitched neoprene playmat + Shadow Seeker Hero (cuts Solar Vanguard reuse) + Box 4 Day/Night & Victory ----
old_s6_pm = '<div class="playmat anim-scale d2">'
new_s6_pm = '''<div class="playmat s6-playmat-v7 anim-scale d2">
              <div class="pm-topbar">
                <span class="pm-badge">DEPTH DIAL: 1 · SURFACE &rarr; 2 · CAVERN &rarr; 3 · DUNGEON &rarr; 4 · UNDERWORLD</span>
                <span class="pm-cycle">DAY / NIGHT CYCLE: NIGHTFALL ACTIVE</span>
              </div>
              <div class="pm-grid">'''
assert old_s6_pm in html, "s6_playmat mismatch"
html = html.replace(old_s6_pm, new_s6_pm, 1)

html = html.replace(
    '<img class="pm-card" src="assets/cards_v7/card-solar-vanguard.png" alt="Solar Vanguard Active Hero" />\n                <div class="pm-caption"><strong>Solar Vanguard</strong>Starts on the playmat with 20 HP and anchors your class synergy.</div>',
    '<img class="pm-card" src="assets/cards_v7/card-shadow-seeker.png" alt="Shadow Seeker Active Hero" />\n                <div class="pm-caption"><strong>Shadow Seeker</strong>Starts on the playmat with 18 HP and anchors ranged &amp; magic synergy.</div>'
)

old_s6_close = '''                <div class="pm-caption"><strong>Eye of Cthulhu (5/9)</strong>High-impact Boss threat triggering Phase II Frenzy at 4 HP or less.</div>
              </div>
            </div>'''
new_s6_close = '''                <div class="pm-caption"><strong>Eye of Cthulhu (5/9)</strong>High-impact Boss threat triggering Phase II Frenzy at 4 HP or less.</div>
              </div>
              </div>
            </div>'''
assert old_s6_close in html, "s6_close mismatch"
html = html.replace(old_s6_close, new_s6_close, 1)

old_s6_box4 = '''              <div class="s6-rule-card anim-up d5" style="border-left-color:var(--gold-bright);">
                <h4>4. PLAYMAT ACCESSORIES</h4>
                <p>Branded neoprene playmats, Ore counters, and Depth Dial tokens ship as high-margin hobby accessories.</p>
              </div>'''
new_s6_box4 = '''              <div class="s6-rule-card anim-up d5" style="border-left-color:var(--gold-bright);">
                <h4>4. DAY / NIGHT &amp; VICTORY</h4>
                <p>Turns alternate between Day (excavate, craft, recruit NPCs) and Night (ambush Boss summons). Drop the opposing Hero to 0 HP to win.</p>
              </div>'''
assert old_s6_box4 in html, "s6_box4 mismatch"
html = html.replace(old_s6_box4, new_s6_box4)

# ---- SLIDE 07: Rename to CARD ARCHITECTURE & TYPES, reduce Solar Vanguard reuse ----
html = html.replace('data-title="Card Architecture &amp; Classes"', 'data-title="Card Architecture &amp; Types"')
html = html.replace('Five Core Card Classes', 'Five Core Card Types')
html = html.replace('CARD ARCHITECTURE <span class="gold">&amp; CLASSES</span>', 'CARD ARCHITECTURE <span class="gold">&amp; TYPES</span>')
html = html.replace(
    'Upper-right Ore cost to summon, or starting HP shield on Hero cards.',
    'Upper-right Ore cost to summon, or Hero Class emblem on Terrarian Hero cards.'
)
html = html.replace(
    '<img src="assets/cards_v7/card-solar-vanguard.png" alt="Terrarian Hero" />',
    '<img src="assets/cards_v7/card-shadow-seeker.png" alt="Terrarian Hero" />'
)

# ---- SLIDE 08: Tier 06 Optional 16-bit Skeletron Tribute ----
html = html.replace(
    "Coveted 16-bit in-game pixel sprite tribute variant honoring Terraria's iconic retro heritage.",
    "Optional 16-bit in-game pixel sprite chase tribute (pending Re-Logic approval) honoring Terraria's retro heritage."
)

# ---- SLIDE 10: Re-Logic-native DRM-free Physical-to-Digital Loop ----
old_s10_sub = "Unique redemption code cards inside physical Terraria TCG packs unlock exclusive in-game vanity items, turning every pack into a bridge back to Terraria."
new_s10_sub = "Every physical Booster Pack includes a unique cosmetic voucher code (redeemed via Steam/Console DLC key or lightweight web portal) with zero microtransactions and zero always-online DRM."
assert old_s10_sub in html, "s10_sub mismatch"
html = html.replace(old_s10_sub, new_s10_sub)

html = html.replace("<span>REDEEM<br/>IN-GAME</span>", "<span>STEAM / CONSOLE<br/>OR WEB PORTAL</span>")
html = html.replace("Zero Pay-to-Win · 100% Cosmetic", "Zero Microtransactions · Zero DRM")
html = html.replace(
    "Physical TCG buyers redeem codes directly inside Terraria, reactivating lapsed players and lifting Steam and console engagement.",
    "Physical TCG buyers claim free cosmetic DLC vouchers via Steam, console store, or web portal, respecting Terraria's DRM-free architecture."
)
html = html.replace(
    "Cosmetic digital unlocks add unmistakable pack-opening excitement and box sell-through at near-zero marginal production cost.",
    "Proposed for Re-Logic approval: 100% player-first cosmetic bonuses drive pack-opening excitement at near-zero marginal production cost."
)

# ---- SLIDE 11: Co-Marketing + Verified Retailer KS tier + drop "100% Fulfilled" + source footnotes ----
html = html.replace(
    '<li><strong>Owned-Channel Buzz:</strong> Turns pack reveals, boss spoilers, and digital code previews into a 30-day global marketing event.</li>',
    '<li><strong>Pre-Launch Growth Engine:</strong> In-house paid acquisition, creator seeding, and a zero-cash 3-beat Re-Logic co-marketing cadence.</li>'
)
html = html.replace(
    '<li><strong>Distributor Leverage:</strong> Blockbuster crowdfunding velocity gives hobby distributors concrete proof to stock Set 1 heavily.</li>',
    '<li><strong>Verified Retailer Tier:</strong> Dedicated brick-and-mortar LGS pledge tier locks in day-one store adoption alongside hobby distributors.</li>'
)
html = html.replace(
    '<div class="s11-foot">Outcome: Hundreds of Active Local Game Stores</div>',
    '<div class="s11-foot">Outcome: Global Hobby Distribution &amp; Weekly Reorders</div>'
)
old_s11_stat3 = '''            <div class="s11-stat">
              <div class="v">100%</div>
              <div class="l">Fulfilled Physical<br/>Demand Proof</div>
            </div>'''
new_s11_stat3 = '''            <div class="s11-stat">
              <div class="v">ZERO</div>
              <div class="l">Active Official<br/>Terraria TCG Today</div>
            </div>'''
assert old_s11_stat3 in html, "s11_stat3 mismatch"
html = html.replace(old_s11_stat3, new_s11_stat3)

html = html.replace(
    '<span>ROYAL AUTHORITY GAMES LLC · 11 / 15</span>',
    '<span class="src-note">Sources: Kickstarter verified campaign data (Paper Fort Games Terraria: The Board Game, £1.63M / ~$2.08M, 15,237 backers; cited strictly as physical tabletop demand validation).</span><span>ROYAL AUTHORITY GAMES LLC · 11 / 15</span>'
)

# ---- SLIDE 12: Set 1 canonical roster + OP timing compliance ----
html = html.replace(
    "Pre-Hardmode foundation: Surface Forest, Corruption, Jungle Hive, Glowing Mushroom, Eye of Cthulhu, Queen Bee, and Wall of Flesh.",
    "120-Card Pre-Hardmode foundation: Forest, Corruption, Jungle Hive, Glowing Mushroom, Eye of Cthulhu, Eater of Worlds, Skeletron, Queen Bee, and Wall of Flesh."
)
html = html.replace(
    '<span>ROYAL AUTHORITY GAMES LLC · 12 / 15</span>',
    '<span class="src-note">Initial Organized Play season dates and store kit windows will be announced in upcoming releases.</span><span>ROYAL AUTHORITY GAMES LLC · 12 / 15</span>'
)

# ---- SLIDE 13: Fix Alpha Clash factual error + embed real shipped Alpha Clash booster box photo ----
old_s13_brand = '''              <div class="s13-footprint">
                <strong>ACTIVE GLOBAL LGS FOOTPRINT</strong>
                <p>North America · Europe · Asia · LATAM · Australia<br/>Active across hundreds of Local Game Stores today.</p>
              </div>'''
new_s13_brand = '''              <div class="s13-proof-box">
                <img src="assets/alpha-clash-nexus-box.png" alt="Shipped Alpha Clash Booster Box Proof" />
                <div>
                  <strong>SHIPPED TCG PROOF</strong>
                  <span>Alpha Clash (Rising Empire Studios' original TCG), live in hundreds of local game stores across North America, Europe, Asia, LATAM, and Australia.</span>
                </div>
              </div>'''
assert old_s13_brand in html, "s13_brand mismatch"
html = html.replace(old_s13_brand, new_s13_brand)

old_s13_c2 = '''                  <div class="ey">02 · INDUSTRY PEDIGREE</div>
                  <h3>Licensed TCG Veterans</h3>
                  <p>Members of our team bring hands-on licensed TCG design, organized play, and hobby publishing experience across Pokémon, Bandai, Disney Lorcana, UniVersus, and Alpha Clash.</p>'''
new_s13_c2 = '''                  <div class="ey">02 · PROVEN TCG OPERATORS</div>
                  <h3>Original &amp; Licensed Pedigree</h3>
                  <p>Built by the operators behind Alpha Clash (Rising Empire Studios' original TCG) alongside team veterans with design, OP, and publishing experience across Pokémon, Bandai, Disney Lorcana, and UniVersus.</p>'''
assert old_s13_c2 in html, "s13_c2 mismatch"
html = html.replace(old_s13_c2, new_s13_c2)

old_s13_c1 = '''                  <p>Hands-on operational leadership overseeing licensor communication, production scheduling, global distributor allocations, and community tournament integrity from day one.</p>'''
new_s13_c1 = '''                  <p>Founder &amp; CEO of Royal Authority Games LLC and Co-Founder of Rising Empire Studios. Oversees licensor stewardship, print scheduling, global distributor allocations, and multi-million-dollar partner execution.</p>'''
assert old_s13_c1 in html, "s13_c1 mismatch"
html = html.replace(old_s13_c1, new_s13_c1)

# ---- SLIDE 14: Exact Deal & Finance Architect locked commercial copy + Illustrative Upside strip ----
s14_start = html.index('<div class="s14-grid">')
s14_end = html.index('        <div class="slide-footer">\n          <span>© RE-LOGIC · SAMPLE · NOT FOR COMMERCIAL USE</span>\n          <span>ROYAL AUTHORITY GAMES LLC · 14 / 15</span>')
new_s14_grid = '''<div class="s14-grid">
            <div class="s14-col anim-up d2">
              <div class="s14-col-hdr">PROPOSED COMMERCIAL FRAMEWORK (FOR DISCUSSION)</div>
              <div class="s14-row">
                <div class="rk">Royalty Rate</div>
                <div class="rv"><strong>10.0% Flat Royalty</strong> on net sales across all channels (Kickstarter, Direct-to-Consumer, and <strong>40% MSRP hobby wholesale</strong> post-Kickstarter) covering all sets, starters, and accessories.</div>
              </div>
              <div class="s14-row">
                <div class="rk">Minimum Guarantee</div>
                <div class="rv"><strong>Structured Recoupable MG</strong> with a standard 25% to 35% signing advance and milestone tranches tied to Final Art Approval, Mass Production, and Launch (for discussion).</div>
              </div>
              <div class="s14-row">
                <div class="rk">Category &amp; Territory</div>
                <div class="rv"><strong>Worldwide Exclusive TCG Rights</strong> (physical TCG category only, with an explicit carve-out preserving Paper Fort's existing <em>Terraria: The Board Game</em> rights).</div>
              </div>
              <div class="s14-row">
                <div class="rk">Term &amp; Cadence</div>
                <div class="rv"><strong>3-Year Initial Term</strong> (with 2-year performance renewal), <strong>2 to 3 Expansion Sets Per Year</strong>, and a standard <strong>180-Day Sell-Off Period</strong>.</div>
              </div>
              <div class="s14-row">
                <div class="rk">Reporting &amp; Audits</div>
                <div class="rv"><strong>Quarterly Royalty Statements</strong> with transparent SKU-level reporting and standard licensor audit rights.</div>
              </div>
            </div>

            <div class="s14-col anim-up d3">
              <div class="s14-col-hdr">RE-LOGIC STEWARDSHIP &amp; CREATIVE CONTROL</div>
              <div class="s14-row">
                <div class="rk">100% Creative Sign-Off</div>
                <div class="rv">Re-Logic holds <strong>final written approval</strong> on all lore text, card mechanics, character depictions, packaging, and marketing, backed by a streamlined <strong>10-Business-Day Approval SLA</strong>.</div>
              </div>
              <div class="s14-row">
                <div class="rk">Zero AI Artwork</div>
                <div class="rv">Strict contractual commitment to <strong>100% human-illustrated, original fantasy art</strong> commissioned under license.</div>
              </div>
              <div class="s14-row">
                <div class="rk">Tournament Print Quality</div>
                <div class="rv">330 gsm black-core cardstock, precision foil registration, and collector-grade open-tray hobby packaging.</div>
              </div>
              <div class="s14-row">
                <div class="rk">Community First</div>
                <div class="rv">Fair pack pull rates, accessible learn-to-play Starter Decks, and 100% cosmetic digital unlocks (proposed for Re-Logic approval).</div>
              </div>
              <div class="s14-row">
                <div class="rk">Dedicated Review Portal</div>
                <div class="rv">Streamlined digital asset review portal so Re-Logic and Bits + Pixels approve card batches with minimal overhead.</div>
              </div>
            </div>
          </div>

          <div class="s14-upside anim-up d4">
            <strong>ILLUSTRATIVE LICENSOR UPSIDE (PLANNING MODEL, FOR DISCUSSION):</strong> 3-Set 24-Month Rollout (Kickstarter + DTC + 40% MSRP Global Hobby Retail) designed to compound recurring royalties at <strong>6x to 10x+ MG</strong> over the initial term. <em>(Illustrative planning assumptions, not guarantees.)</em>
          </div>

          <div class="s14-notice anim-up d5">
            <strong>Concept Art Disclosure:</strong> Concept mockups use verified Re-Logic promotional key art and sprites solely to illustrate product vision. Upon license execution, 100% of published TCG art will be originally commissioned human artwork approved by Re-Logic.
          </div>
        </div>
'''
html = html[:s14_start] + new_s14_grid + html[s14_end:]

# Final safety scrub of any em-dashes in HTML text
html = html.replace("—", ", ")

with open("/workspace/terraria-tcg-pitch-deck/index.html", "w") as f:
    f.write(html)
print("Updated index.html for v7 successfully!")

v7_css = """
/* ==================== v7 POLISH & SEAMLESS VISUAL UPGRADES ==================== */
.s9-hero-wrap {
  background: radial-gradient(ellipse at 50% 62%, rgba(72, 229, 194, 0.10) 0%, rgba(248, 216, 120, 0.06) 35%, rgba(11, 16, 28, 0) 72%) !important;
  border: none !important;
  box-shadow: none !important;
  padding: 0 !important;
}
.s9-hero-wrap img {
  max-height: 410px !important;
  filter: drop-shadow(0 22px 28px rgba(0, 0, 0, 0.55));
}

.s6-playmat-v7 {
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
  background:
    radial-gradient(circle at 50% 35%, rgba(72, 229, 194, 0.09), transparent 62%),
    linear-gradient(160deg, #10192b 0%, #0b1220 100%) !important;
  border: 2px solid rgba(248, 216, 120, 0.45) !important;
  box-shadow: inset 0 0 0 6px rgba(13, 21, 38, 0.9), inset 0 0 0 7px rgba(248, 216, 120, 0.22), 0 18px 40px rgba(0,0,0,0.45) !important;
  padding: 16px 18px !important;
  border-radius: 16px !important;
}
.pm-topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 7px 12px;
  border-radius: 8px;
  background: rgba(7, 12, 22, 0.78);
  border: 1px solid rgba(248, 216, 120, 0.28);
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.04em;
}
.pm-badge { color: #f8d878; }
.pm-cycle { color: #48e5c2; }
.pm-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  flex: 1;
}
.s6-playmat-v7 .pm-zone {
  border-style: solid !important;
  border-color: rgba(248, 216, 120, 0.22) !important;
  background: rgba(8, 13, 24, 0.62) !important;
}

.s13-proof-box {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-top: 14px;
  padding: 12px 14px;
  border-radius: 12px;
  background: #0d1526;
  border: 1.5px solid #d6b157;
  color: #f4efe3;
}
.s13-proof-box img {
  width: 82px;
  height: auto;
  border-radius: 6px;
  flex-shrink: 0;
  filter: drop-shadow(0 6px 14px rgba(0,0,0,0.45));
}
.s13-proof-box strong {
  display: block;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  color: #f8d878;
  margin-bottom: 4px;
}
.s13-proof-box span {
  display: block;
  font-size: 12px;
  line-height: 1.38;
  color: #dce3f0;
}

.s14-upside {
  margin-top: 10px;
  padding: 10px 16px;
  border-radius: 10px;
  background: linear-gradient(90deg, rgba(248, 216, 120, 0.14), rgba(72, 229, 194, 0.10));
  border: 1px solid rgba(248, 216, 120, 0.42);
  font-size: 12.5px;
  line-height: 1.4;
  color: #f6efe0;
}
.s14-upside strong { color: #f8d878; }
.s14-notice { margin-top: 8px !important; padding: 8px 14px !important; font-size: 11.5px !important; }

.src-note {
  font-size: 9.5px;
  opacity: 0.85;
  max-width: 740px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
"""
with open("/workspace/terraria-tcg-pitch-deck/styles.css", "r") as f:
    css = f.read()
if "v7 POLISH & SEAMLESS VISUAL UPGRADES" not in css:
    with open("/workspace/terraria-tcg-pitch-deck/styles.css", "a") as f:
        f.write(v7_css)
print("Updated styles.css for v7 successfully!")

with open("/workspace/terraria-tcg-pitch-deck/scripts/render_qa_and_pdf.py", "r") as f:
    rq = f.read()
rq = rq.replace("v6-slide-", "v7-slide-").replace("Pitch_Deck_v6.pdf", "Pitch_Deck_v7.pdf")
with open("/workspace/terraria-tcg-pitch-deck/scripts/render_qa_and_pdf.py", "w") as f:
    f.write(rq)
print("Updated render_qa_and_pdf.py for v7!")
