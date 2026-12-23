# -*- coding: utf-8 -*-
# Page content. Executed inside build.py (page, faq_ld, dl, BASE available).
urls = []

# ---------------------------------------------------------------- HOME
home_qas = [
 ("What does Fawoo Nanotech make?",
  "Inline nanobubble generators. Water and a gas (CO2, O2, ozone, air, N2 or H2) flow through a patented tube in which friction against the channel wall splits the gas into nanobubbles, so the gas dissolves into the flowing water instead of rising out of it. The tube has no moving parts."),
 ("What has been measured in the field?",
  "At Hanwha TotalEnergies' Daesan site in Korea (19 November 2025), CO2 alone took live spent caustic from pH 12.77 to 8.88 without sulfuric acid, measured 15 s after CO2 injection, on a 7 L/min test unit."),
]
urls.append(page('index.html',
 'Fawoo Nanotech: friction-based nanobubble generators for dissolving CO2 and O2 in water',
 'Fawoo Nanotech (화우나노텍, Korea) makes inline friction nanobubble generators. Measured results: spent caustic pH 12.77 to 8.88 with CO2 and no acid; concrete 28-day strength 110.5% with 3% less cement; tap water DO 8.9 to 36.8 mg/L.',
 f"""
<p class="lead">Fawoo Nanotech (화우나노텍, Bucheon, Korea, founded 2020) makes inline nanobubble generators. Water and gas pass through a patented flow-path tube. Friction against the channel wall stretches and splits the gas into nanobubbles averaging 84.3 nm, so the gas dissolves into the water that is already flowing instead of rising out as large bubbles. The tube has no moving parts.</p>

<div class="cards">
 <div class="card"><div class="fig">12.77 → 8.88</div><h3>Spent caustic pH, CO₂ only</h3><p>Live spent caustic at Hanwha TotalEnergies' Daesan site, no sulfuric acid. 19 Nov 2025, 7 L/min test unit, measured 15 s after CO₂ injection. <a href="spent-caustic-co2-neutralization.html">Details</a></p></div>
 <div class="card"><div class="fig">110.5%</div><h3>Concrete, 28 days, 3% less cement</h3><p>KOLAS-accredited test (report R-25-009, Aug 2025): 35.9 vs 32.5 MPa with CO₂ dissolved in the mixing water. <a href="concrete-co2-mixing-water.html">Details</a></p></div>
 <div class="card"><div class="fig">+31%</div><h3>1-day strength, working pile plant</h3><p>80 MPa PHC pile mix, only the batch water changed: 65.9 → 86.5 MPa. Cast at Sungwon Pile, tested by KCL, 2 cylinders per condition, interim result.</p></div>
 <div class="card"><div class="fig">8.9 → 36.8</div><h3>Dissolved oxygen, mg/L</h3><p>Tap water, XM1 unit, pure O₂ at 2 L/min, 19.5 °C. <a href="oxygen-ozone-water.html">Oxygen and ozone data</a></p></div>
</div>

<h2>What the technology is used for</h2>
<table>
<tr><th>Application</th><th>Gas</th><th>What it replaces or adds</th><th>Evidence level</th></tr>
<tr><td><a href="spent-caustic-co2-neutralization.html">Spent caustic and high-pH wastewater neutralization</a></td><td>CO₂</td><td>Sulfuric acid dosing</td><td>Field test (Daesan, 2025)</td></tr>
<tr><td><a href="concrete-co2-mixing-water.html">Concrete mixing water</a></td><td>CO₂</td><td>Part of the cement, for the same strength</td><td>Accredited lab test + plant-cast cylinders</td></tr>
<tr><td><a href="oxygen-ozone-water.html">Oxygen water for irrigation, aquaculture and aeration</a></td><td>O₂</td><td>Raises dissolved oxygen</td><td>Supply-side measurements</td></tr>
<tr><td><a href="oxygen-ozone-water.html#ozone">Ozone water for disinfection</a></td><td>O₃</td><td>Chemical disinfectants in some uses</td><td>Lab measurements, preprint</td></tr>
<tr><td><a href="technology.html#other">Degassing, hydrogen water</a></td><td>N₂, H₂</td><td>Removes or adds dissolved gas</td><td>Lab measurements</td></tr>
</table>
<p class="note">Evidence level tells you what has been measured where. Supply-side measurements show how much gas the unit puts into the water, not the downstream effect (crop yield, treatment efficiency). Those effects are tested with the user, on site.</p>

<h2>Company facts</h2>
<ul>
<li><a href="patents.html">69 granted patents in 39 countries</a>, from three PCT families, including the United States (US 12,042,771; US 12,611,636), Saudi Arabia (SA22271), the EU unitary patent, Japan, Canada, China, India and Australia.</li>
<li>CES Innovation Awards Honoree 2025 (Sustainability & Energy/Power) and 2026 (Human Security for All).</li>
<li>Field and supply sites include Hanwha TotalEnergies, POSCO Plantec and Hyundai Steel in Korea; KAUST in Saudi Arabia uses Fawoo units in CO₂ research. Units have also gone to India and to pilots in Colombia.</li>
<li>Exhibiting at World of Concrete 2027, Las Vegas Convention Center, 19 to 21 January 2027, booth N369.</li>
</ul>

<h2>How to work with us</h2>
<p>We supply the unit and support it remotely in writing: set-up videos, a written guide and answers by email. A first trial is usually run on the customer's own stream or mix, side by side with the current method, with acceptance criteria agreed in writing beforehand. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""", extra_ld=[faq_ld(home_qas)],
 h1='Friction-based nanobubble generators that dissolve CO₂ and O₂ into flowing water'))

# ---------------------------------------------------------------- TECHNOLOGY
tech_qas = [
 ("How does a friction nanobubble generator work?",
  "Water and gas enter a flow-path member together. As they pass through the channel, friction against the channel surface stretches each bubble until it splits, and the split bubbles are stretched and split again. Repeated splitting leaves nanobubbles at the outlet. Fawoo's core patent for this flow path is PCT/KR2020/004646."),
 ("How is it different from a sparger or diffuser?",
  "A sparger or diffuser blows large bubbles into a tank; they rise and much of the gas leaves at the surface. The friction tube sits on the pipe and breaks the gas down inside the flowing water, so the gas is dissolved where the water already flows, without an extra contact tank."),
 ("What size are Fawoo nanobubbles?",
  "Mean 84.3 nm after two passes of ultrapure water through the device, with 4.40 x 10^8 bubbles per mL, measured by nanoparticle tracking analysis (NanoSight NS300) at the Korea Brain Research Institute. Typical concentration is 2 to 6 x 10^8 per mL."),
]
urls.append(page('technology.html',
 'How friction nanobubble generation works, and what has been measured',
 'Fawoo Nanotech generates nanobubbles by surface friction in a flow-path tube (PCT/KR2020/004646). NTA measurement: mean 84.3 nm, 4.40 x 10^8 per mL after two passes. How to read nanobubble size and count claims.',
 """
<p class="lead">Most nanobubble generators either dissolve gas under pressure and release it through a nozzle, shear it with a high-speed jet or a rotor, or push it through a porous membrane. Fawoo's generator does it with friction: the gas is split by the channel wall of a tube that water is already flowing through.</p>

<h2>How it works</h2>
<ol>
<li><strong>Gas and water enter together.</strong> The gas (CO₂, O₂, O₃, air, N₂ or H₂) joins the water line upstream of the tube.</li>
<li><strong>Surface-friction flow path.</strong> Inside the flow-path member, friction against the channel surface stretches each bubble.</li>
<li><strong>Splitting and refining.</strong> A stretched bubble splits; the pieces are stretched and split again.</li>
<li><strong>Nanobubbles form.</strong> Repeated splitting leaves nanobubbles at the outlet, dissolved in the flowing water.</li>
</ol>
<p>The core patent for the flow path is PCT/KR2020/004646. The tube has no moving parts. Capacity grows by running units in parallel, and water can be passed through more than once to raise the bubble count. See <a href="patents.html">patents</a>.</p>

<div class="box"><p><strong>Why "dissolved in the flowing water" matters.</strong> Large bubbles rise and leave at the surface, taking gas with them. When the gas is broken down inside the pipe, it stays in the water that is going to the process: the batch water of a concrete plant, a wastewater line, an irrigation line.</p></div>

<h2>Measured bubble size and count</h2>
<table>
<tr><th>Test</th><th>Result</th><th>Instrument and condition</th></tr>
<tr><td>Ultrapure water (Type 1), before the device</td><td>0 particles/mL, DO 3.5 ppm</td><td>NanoSight NS300 (NTA)</td></tr>
<tr><td>Same water, 1 pass, no gas added</td><td>Mean 84.8 nm, 2.81 × 10⁸ /mL</td><td>NanoSight NS300 (NTA)</td></tr>
<tr><td>Same water, 2 passes, no gas added</td><td>Mean 84.3 nm, 4.40 × 10⁸ /mL (+57%)</td><td>NanoSight NS300 (NTA), Korea Brain Research Institute</td></tr>
<tr><td>Typical output</td><td>2 to 6 × 10⁸ /mL</td><td>Company pamphlet</td></tr>
</table>
<p class="note">NTA: nanoparticle tracking analysis, which counts individual particles. Bubble size and count change with the water, temperature, gas and number of passes. These are single test conditions, not guaranteed specifications.</p>

<h2 id="other">Other gases</h2>
<table>
<tr><th>Gas</th><th>Result</th><th>Condition</th></tr>
<tr><td>O₂</td><td>DO 8.9 → 36.8 mg/L</td><td>Tap water, XM1 unit, O₂ 2 L/min, 350 W pump, 19.5 °C</td></tr>
<tr><td>N₂ (degassing)</td><td>DO 8.4 → 0.8 mg/L, 1 pass</td><td>Tap water</td></tr>
<tr><td>H₂</td><td>2.5 ppm</td><td>Room temperature, 1 atm, reagent drop method</td></tr>
<tr><td>O₃</td><td>≥ 6.5 ppm generated; ≥ 2.5 ppm after 7 h</td><td>Generated at 10 °C, rapidly cooled, stored refrigerated (arXiv 2311.06943)</td></tr>
</table>
<p>CO₂ results are on the <a href="spent-caustic-co2-neutralization.html">spent caustic</a> and <a href="concrete-co2-mixing-water.html">concrete</a> pages; oxygen and ozone on the <a href="oxygen-ozone-water.html">oxygen and ozone</a> page.</p>

<h2>How to read any nanobubble claim</h2>
<p>A size or count means little without its conditions. Before comparing figures from any supplier, including ours, check:</p>
<ol>
<li><strong>Instrument.</strong> NTA counts individual particles. Dynamic light scattering (DLS) gives an average size, not a count.</li>
<li><strong>Dilution.</strong> If a sample was diluted and the reading multiplied back, the result is an estimate.</li>
<li><strong>Baseline.</strong> The same instrument run on the water before treatment. Tap water contains particles too.</li>
<li><strong>Statistic.</strong> Mean, mode and median (D50) differ.</li>
<li><strong>Time after generation.</strong> Measured at once, or after hours or days.</li>
<li><strong>Gas and temperature.</strong> Results change with both.</li>
</ol>
""", extra_ld=[faq_ld(tech_qas)], h1='How friction nanobubble generation works'))

# ---------------------------------------------------------------- SPENT CAUSTIC
sc_qas = [
 ("Can CO2 replace sulfuric acid to neutralize spent caustic?",
  "For the neutralization step, yes. In a field test at Hanwha TotalEnergies' Daesan site (19 November 2025), CO2 dissolved by a Fawoo nanobubble unit took live spent caustic from pH 12.77 to 8.88 with no sulfuric acid. Four repeated 5-minute runs ended between pH 8.58 and 9.17. Sulfide-rich caustic must be oxidized first, because CO2 added to raw sulfidic caustic releases H2S."),
 ("Why does CO2 neutralization stop near pH 8.3?",
  "CO2 forms carbonic acid in water. It converts sodium hydroxide to sodium carbonate and then to sodium bicarbonate, and bicarbonate buffers the solution near pH 8.3. In the Daesan test, raising CO2 flow by 50% (40 to 60 L/min) lowered pH from 10.40 to 8.30 and no further. Over-dosing CO2 does not drive the water acidic the way excess sulfuric acid can."),
 ("How much CO2 does it take?",
  "About 13.8 kg of CO2 per tonne of spent caustic in the Daesan test. The figure depends on the caustic strength of each stream."),
 ("Can the same unit oxidize sulfides with oxygen?",
  "The same unit dissolves O2 if the gas is switched. It can support an oxidation step or polish residual sulfide and COD after neutralization. Fawoo has no oxygen data on spent caustic yet, and the unit is not a stand-alone oxidizer for high-sulfide raw caustic, where the heat of oxidation is large. Oxygen use is offered as an optional test on the customer's own stream."),
]
urls.append(page('spent-caustic-co2-neutralization.html',
 'Spent caustic neutralization with CO2 nanobubbles instead of sulfuric acid',
 'Field test at Hanwha TotalEnergies Daesan, 19 Nov 2025: CO2 nanobubbles took live spent caustic from pH 12.77 to 8.88 without sulfuric acid. Bicarbonate buffering stops pH near 8.3. About 13.8 kg CO2 per tonne. Oxidize sulfides first.',
 """
<p class="lead">Ethylene plants wash acid gases out of cracked gas with sodium hydroxide. The used solution, spent caustic, leaves at pH 12 to 14 and is usually neutralized with sulfuric acid. Fawoo's units dissolve CO₂ into the stream instead, so the neutralizing acid is carbonic acid made in the pipe.</p>

<h2>Field test at Daesan</h2>
<table>
<tr><th>Item</th><th>Value</th></tr>
<tr><td>Site and date</td><td>Hanwha TotalEnergies, Daesan, Korea; 19 November 2025</td></tr>
<tr><td>Stream</td><td>Live spent caustic, pH 12.77, about 30 °C</td></tr>
<tr><td>Test unit flow</td><td>7 L/min of caustic, taken from the line that was going to sulfuric acid neutralization</td></tr>
<tr><td>CO₂ flow</td><td>50 to 55 L/min</td></tr>
<tr><td>Result, 4 repeated 5-minute runs</td><td>pH 8.58, 9.17, 8.97, 8.88 (8.88 at 53 L/min, measured 15 s after CO₂ injection)</td></tr>
<tr><td>Acid used</td><td>None</td></tr>
<tr><td>CO₂ consumed</td><td>About 13.8 kg per tonne of caustic</td></tr>
</table>

<h3>CO₂ flow and final pH</h3>
<table>
<tr><th>CO₂ flow (L/min)</th><th class="n">40</th><th class="n">46</th><th class="n">50</th><th class="n">60</th></tr>
<tr><td>pH</td><td class="n">10.40</td><td class="n">9.40</td><td class="n">9.14</td><td class="n">8.30</td></tr>
</table>
<p class="note">Raising CO₂ by 50% did not take the pH below 8.3. That is bicarbonate buffering, and it is the main safety difference from acid dosing: an over-dose of CO₂ does not make the water acidic.</p>

<h2>The chemistry in three lines</h2>
<ol>
<li>CO₂ + H₂O → H₂CO₃ (carbonic acid)</li>
<li>2 NaOH + CO₂ → Na₂CO₃ + H₂O, then Na₂CO₃ + CO₂ + H₂O → 2 NaHCO₃</li>
<li>Sodium bicarbonate holds the pH near 8.3. No sulfate is added to the water.</li>
</ol>

<h2>Oxidation first: a safety rule</h2>
<div class="box">
<p><strong>CO₂ must not go into raw sulfide-bearing caustic.</strong> Lowering the pH of sulfidic caustic releases H₂S (hydrogen sulfide). Sulfides are oxidized first, then the oxidized stream is neutralized with CO₂.</p>
<p>For high-sulfide caustic the heat of oxidation is large. A Fawoo unit is not a stand-alone oxidizer for that raw stream at ambient conditions; the oxidation step needs its own reactor and heat control.</p>
</div>

<h3>Where oxygen can help</h3>
<p>The same unit dissolves O₂ when the gas is switched. Two places it may help: supplying oxygen to an existing oxidation step, and polishing residual sulfide and COD after neutralization. We have no oxygen data on spent caustic yet, so oxygen is offered as an optional test on the customer's own stream, with no performance promise.</p>

<h3>Heat</h3>
<p>Neutralization itself releases heat, and gases dissolve less as water warms. A trial records inlet and outlet temperature, and cooling is planned for warm streams.</p>

<h2>Separate lab result: calcium hydroxide</h2>
<p>Ca(OH)₂ solution, start pH 12.50 at 18.3 °C, CO₂ at 4 bar through the generator (company technical brochure):</p>
<table>
<tr><th>CO₂ flow (L/min)</th><th class="n">3.3</th><th class="n">7.2</th><th class="n">10</th><th class="n">22</th><th class="n">30</th></tr>
<tr><td>Final pH</td><td class="n">7.96</td><td class="n">6.54</td><td class="n">5.93</td><td class="n">5.55</td><td class="n">5.05</td></tr>
</table>
<p class="note">This is a different solution from spent caustic; calcium carbonate precipitates and the buffering differs. It is shown separately from the field test on purpose.</p>

<h2>Equipment and trials</h2>
<p>Units for strongly alkaline streams are packaged as pump, gas stage and nanobubble tube, without a fine filter, which would not survive the alkalinity (XM-S300, XM-S700, XM-S1000; CO₂ supply at 5.5 bar). A trial is run on the customer's oxidized stream with the target pH agreed in writing beforehand, recording pH, temperature, flow and CO₂ used per tonne. See <a href="products.html">products</a>.</p>
""", extra_ld=[faq_ld(sc_qas)], h1='Spent caustic neutralization with CO₂ instead of sulfuric acid'))

# ---------------------------------------------------------------- CONCRETE
cc_qas = [
 ("Does CO2 dissolved in mixing water make concrete stronger?",
  "In Fawoo's tests it has. A KOLAS-accredited 28-day test (report R-25-009, August 2025) gave 35.9 MPa against 32.5 MPa for the control, 110.5%, with 3% less cement. On a working PHC pile plant's own 80 MPa mix (Sungwon Pile, Korea), changing only the batch water raised 1-day strength from 65.9 to 86.5 MPa (+31%), tested by KCL with two cylinders per condition, an interim result."),
 ("How is this different from injecting CO2 into the concrete mixer?",
  "The CO2 is dissolved into the batch water before the mixer, by an inline tube on the water line. It reaches the cement with the water rather than having to work its way into a stiff paste. No direct side-by-side comparison with mixer-injection methods has been run, so no ranking is claimed."),
 ("How much carbon does it save?",
  "The CO2 dissolved in the water ends up as calcium carbonate in the concrete, but that amount is small. The larger gain is the cement the extra strength lets a producer take out. On Fawoo's own estimate, 3% less cement saves about 7.5 kg of CO2 per cubic metre (7.20 kg from cement not made, 0.32 kg fixed directly). Cement cuts of 5 to 20% are being tested with KCL."),
 ("Is more dissolved CO2 better?",
  "No. In the pile plant mix the target was 600 mg/L of dissolved CO2 (635 mg/L measured in the batch water). At 600 mg/L the 1-day strength was 131% of the control; at 800 mg/L it was 125%. The right dose is found by test for each mix."),
]
urls.append(page('concrete-co2-mixing-water.html',
 'CO2 nanobubble mixing water for concrete: 28-day 110.5% with 3% less cement, 1-day +31%',
 'CO2 dissolved into concrete batch water before the mixer. KOLAS-accredited 28-day test: 35.9 vs 32.5 MPa (110.5%) with 3% less cement. Working PHC pile plant 80 MPa mix: 1-day 65.9 to 86.5 MPa (+31%), tested by KCL.',
 """
<p class="lead">Concrete plants already run water into every batch. Fawoo puts a tube on that water line and dissolves CO₂ into the batch water before it reaches the mixer. Nothing else in the mix changes.</p>

<h2>Results</h2>
<table>
<tr><th>Test</th><th>Result</th><th>Conditions</th></tr>
<tr><td>28-day compressive strength, accredited lab</td><td><strong>35.9 vs 32.5 MPa = 110.5%</strong> of control, with 3% less cement</td><td>KOLAS-accredited test, report R-25-009 (August 2025), KS F 2405. Lab mix.</td></tr>
<tr><td>1-day compressive strength, working plant mix</td><td><strong>65.9 → 86.5 MPa (+31%)</strong>; 9,560 → 12,540 psi</td><td>The plant's own 80 MPa PHC pile mix. Cylinders cast at Sungwon Pile (PHC pile plant, Korea), tested by KCL (Korea Conformity Laboratories). Two cylinders per condition; interim result, full report due in 2027.</td></tr>
<tr><td>Dose response, same plant mix</td><td>600 mg/L dissolved CO₂: 131% of control at 1 day; 800 mg/L: 125%</td><td>Batch water measured at 635 mg/L against a 600 mg/L target</td></tr>
</table>
<p class="note">Not every mix has responded the same way. In ordinary-strength cement mixes, the best conditions are still being worked out and 1-day gains have not yet been shown. We publish the mixes where it worked and say where it has not yet.</p>

<h2>How it differs from other CO₂ routes</h2>
<p>Methods that inject CO₂ into the mixer add the gas while the concrete is being mixed. Here the CO₂ is dissolved into the batch water first, on the water line, by an inline tube with no moving parts and no extra tank. The CO₂ arrives with the water, wherever the water goes. CO₂ does not dissolve much in water at atmospheric pressure and escapes when pressure drops; breaking it into nanobubbles inside the flowing water is how the unit keeps it there. We have not run a side-by-side test against mixer injection, so we describe a different route, not a better one.</p>

<h2>Carbon: where the reduction comes from</h2>
<div class="box">
<p>The CO₂ dissolved in the water ends up locked in the concrete as calcium carbonate, but that amount is small. The bigger carbon gain comes from what the extra strength allows: on our own estimate, 3% less cement cuts about 7.5 kg of CO₂ per cubic metre, and we are testing 5 to 20% cement cuts with KCL.</p>
</div>
<table>
<tr><th>Component (per m³, Fawoo estimate)</th><th class="n">kg CO₂</th></tr>
<tr><td>Cement not produced (3% of 400 kg/m³ = 12 kg, at about 0.6 t CO₂ per t cement, world-average estimate)</td><td class="n">7.20</td></tr>
<tr><td>CO₂ fixed directly from the mixing water</td><td class="n">0.32</td></tr>
<tr><td><strong>Total</strong></td><td class="n"><strong>7.52</strong></td></tr>
</table>
<p class="note">The 400 kg/m³ cement content and 0.6 t/t emission factor are assumptions for the estimate. A plant's own mix and cement supplier give its own figure.</p>

<h2>What has not been measured yet</h2>
<ul>
<li>Durability: chloride penetration, freeze-thaw, shrinkage</li>
<li>Carbonation depth over time</li>
<li>28-day strength on the plant's high-strength mix (the 1-day result above is interim)</li>
<li>Behaviour under steam curing cycles at other plants</li>
<li>A full life-cycle assessment (in progress)</li>
</ul>

<h2>How a plant trial works</h2>
<ol>
<li>We ship a unit sized for the plant's batch water, with set-up videos and a written guide. The plant connects it to the water line and a CO₂ supply.</li>
<li>The plant casts its own mix two ways, with and without CO₂ in the water, and breaks the cylinders in its own lab at the ages it uses.</li>
<li>Slump and setting time are checked alongside strength.</li>
<li>Acceptance criteria and data sharing are agreed in writing before the trial.</li>
</ol>
<p>Meet us at <strong>World of Concrete 2027</strong>, Las Vegas Convention Center, 19 to 21 January 2027, <strong>booth N369</strong>. Bring one mix design and we will sketch how a side-by-side would run at your plant.</p>
""", extra_ld=[faq_ld(cc_qas)], h1='CO₂ in the mixing water: stronger concrete, less cement'))

# ---------------------------------------------------------------- OXYGEN & OZONE
ox_qas = [
 ("How much dissolved oxygen can a Fawoo unit reach?",
  "In tap water, an XM1 unit with pure O2 at 2 L/min (350 W pump, 19.5 C) raised dissolved oxygen from 8.9 to 36.8 mg/L. In clean water at about 9 C, a single pass through a larger unit (2.9 kW pump at 4.4 bar, 15 m3/h, 98% O2 at 20 L/min) raised it from about 11 to 50 mg/L. In company tests DO went above 50 mg/L and stayed above 30 mg/L after 15 days."),
 ("How long does ozone nanobubble water keep its ozone?",
  "Ozone water generated at 10 C, cooled rapidly and stored refrigerated held at least 2.5 ppm seven hours after being made at 6.5 ppm or more (arXiv 2311.06943). At room temperature, and in alkaline water, ozone breaks down much faster."),
]
urls.append(page('oxygen-ozone-water.html',
 'Oxygen and ozone nanobubble water: measured dissolved oxygen and ozone levels',
 'Fawoo nanobubble units dissolve O2 and O3 into flowing water. Tap water DO 8.9 to 36.8 mg/L (XM1, O2 2 L/min). Clean water single pass DO about 11 to 50 mg/L. Ozone at least 2.5 ppm after 7 h under refrigerated conditions.',
 """
<p class="lead">The same tube that dissolves CO₂ dissolves oxygen or ozone when the gas is switched. These pages report what the unit puts into the water. Effects further downstream, such as crop growth, fish health or treatment efficiency, depend on the site and are measured with the user.</p>

<h2>Oxygen</h2>
<table>
<tr><th>Test</th><th>Result</th><th>Condition</th></tr>
<tr><td>Bench unit (XM1)</td><td>DO 8.9 → 36.8 mg/L</td><td>Tap water, pure O₂ 2 L/min, 350 W pump, 19.5 °C</td></tr>
<tr><td>Larger unit, single pass</td><td>DO about 11 → 50 mg/L</td><td>Clean water about 9 °C, 2.9 kW pump at 4.4 bar, 15 m³/h, 98% O₂ at 20 L/min</td></tr>
<tr><td>Holding</td><td>Above 50 mg/L; still above 30 mg/L after 15 days</td><td>Company test</td></tr>
</table>
<p class="note">These are clean-water results. Wastewater, seawater and warm water hold less oxygen; a site test is the way to know.</p>

<h3>Where oxygen water is used</h3>
<ul>
<li><strong>Irrigation and hydroponics.</strong> Raising dissolved oxygen at the root zone.</li>
<li><strong>Aquaculture.</strong> Oxygen supply to ponds and tanks without large surface aerators.</li>
<li><strong>Wastewater aeration.</strong> Oxygen supply to biological treatment, alongside or in place of diffusers, tested site by site.</li>
<li><strong>Spent caustic.</strong> Support for an oxidation step, or polishing after CO₂ neutralization (optional test; see <a href="spent-caustic-co2-neutralization.html">spent caustic</a>).</li>
</ul>

<h2 id="ozone">Ozone</h2>
<table>
<tr><th>Test</th><th>Result</th><th>Condition</th></tr>
<tr><td>Ozone nanobubble water</td><td>≥ 6.5 ppm generated; ≥ 2.5 ppm after 7 h</td><td>Generated at 10 °C, rapidly cooled, stored refrigerated (arXiv 2311.06943, with a virus inactivation test)</td></tr>
<tr><td>Mine water metal removal</td><td>Fe 20 → 0.92 mg/L, Mn 3.1 → 0.4 mg/L at 1:1 mixing</td><td>Acidic mine water (pH 2.56) mixed with ozone nanobubble water; company technical brochure</td></tr>
</table>
<p class="note">Ozone breaks down quickly at room temperature and faster still in alkaline water. Holding times depend strongly on temperature.</p>
""", extra_ld=[faq_ld(ox_qas)], h1='Oxygen and ozone nanobubble water'))

# ---------------------------------------------------------------- PRODUCTS
urls.append(page('products.html',
 'Fawoo nanobubble generator line-up: XM1, XM2, XM3 and XM-P, XM-Q, XM-S',
 'Fawoo Nanotech nanobubble generators: bench and inline modules XM2 (7.2 t/day), XM1 (25 t/day), XM3 (50 t/day); vertical industrial units XM-Q (150 t/day), XM-P (250 t/day), XM-S (400 t/day); packages for strongly alkaline water.',
 """
<p class="lead">All units use the same friction flow-path principle. Small modules sit on an existing water line and run on the line's own pump flow; industrial units are vertical modules that run in parallel for more capacity.</p>

<h2>Modules</h2>
<table>
<tr><th>Model</th><th>Type</th><th class="n">Capacity (t/day)</th><th>Notes</th></tr>
<tr><td>XM2</td><td>Bench-top</td><td class="n">7.2</td><td>5 L/min, diaphragm pump, 6 kg</td></tr>
<tr><td>XM1</td><td>Standard inline</td><td class="n">25</td><td>Recommended pump 350 W or more, 13 kg, sanitary 1.5S</td></tr>
<tr><td>XM3</td><td>High-flow inline</td><td class="n">50</td><td>Recommended pump 750 W or more, 20 kg</td></tr>
</table>

<h2>Industrial vertical units</h2>
<table>
<tr><th>Model</th><th class="n">Capacity (t/day)</th><th>Size and weight</th><th>Pump</th></tr>
<tr><td>XM-Q</td><td class="n">150</td><td>390 × 390 mm footprint, H 1,370 mm, 40 kg, 1.5S</td><td>1.5 kW or more</td></tr>
<tr><td>XM-P</td><td class="n">250</td><td>390 × 390 mm, H 1,370 mm, 50 kg, 2S</td><td>2.9 kW</td></tr>
<tr><td>XM-S</td><td class="n">400</td><td>390 × 390 mm, H 1,370 mm, 60 kg, 2.5S</td><td>3.7 kW or more (2 bar at the inlet)</td></tr>
</table>
<p class="note">Material SUS304. Units run in parallel for larger flows. Capacities are nominal; actual throughput depends on the gas, the dose and the water.</p>

<h2>Water treatment packages</h2>
<table>
<tr><th>Package</th><th>Configuration</th><th>Gas supply</th></tr>
<tr><td>Strongly alkaline water: XM-S300, XM-S700, XM-S1000</td><td>Pump, gas stage and nanobubble tube; no fine filter (it would not survive the alkalinity); recirculation for high CO₂ doses</td><td>5.5 bar</td></tr>
<tr><td>General water treatment: XM-S400, XM-S400L, XM-S800, XM-S1200</td><td>Pump, #20 filter, gas stage and nanobubble tube</td><td>5 bar</td></tr>
</table>
<p>Packages are assembled by Fawoo with simple electrical panels. Supply is equipment plus written remote support. Ask for a configuration at <a href="mailto:kkw@fawoonanotech.com">kkw@fawoonanotech.com</a>.</p>
""", h1='Product line-up'))

# ---------------------------------------------------------------- PATENTS
pat_qas = [
 ("How many patents does Fawoo Nanotech hold?",
  "69 granted patents in 39 countries, from three PCT families, counting each country in which a patent is registered (EU unitary patent counted per state)."),
 ("Does Fawoo have US patents?",
  "Yes. US 12,042,771 (friction nanobubble generation system, granted 23 July 2024) and US 12,611,636 (flow-path member for generating fine bubbles, granted 28 April 2026). A third, US 18/290,443, is under examination."),
]
urls.append(page('patents.html',
 'Fawoo Nanotech patents: 69 granted in 39 countries, including US 12,042,771 and US 12,611,636',
 'Fawoo Nanotech holds 69 granted nanobubble patents in 39 countries from three PCT families (PCT/KR2020/004646, PCT/KR2020/010033, PCT/KR2021/009628), including the US, Saudi Arabia, the EU unitary patent, Japan, Canada, China, India and Australia.',
 """
<p class="lead">Fawoo's patents cover the friction flow path that generates the bubbles, the system built around it, and a large-capacity insert. As of December 2026 they add up to 69 registrations in 39 countries.</p>

<table>
<tr><th>Family</th><th>Subject</th><th>Selected registrations</th></tr>
<tr><td>PCT/KR2020/004646</td><td>Flow-path member for generating fine bubbles (core patent: surface-friction flow path)</td><td>US 12,611,636 (28 Apr 2026); EU unitary patent (18 states); Japan; Canada; China; India; Australia</td></tr>
<tr><td>PCT/KR2020/010033</td><td>Nanobubble generation system using friction</td><td>US 12,042,771 (23 Jul 2024)</td></tr>
<tr><td>PCT/KR2021/009628</td><td>Surface-friction insert for large capacity</td><td>Saudi Arabia SA22271 (10 Nov 2025); US 18/290,443 under examination</td></tr>
</table>
<p class="note">Count method: one registration per country per patent; the EU unitary patent is counted per participating state. Korean registrations are included. Source: company patent register (4 Nov 2026) and one later grant.</p>
""", extra_ld=[faq_ld(pat_qas)], h1='Patents'))

# ---------------------------------------------------------------- FAQ
all_qas = home_qas + tech_qas + sc_qas + cc_qas + ox_qas + pat_qas + [
 ("Does the unit need a separate contact tank?",
  "No. The tube sits on the water line and dissolves the gas into the water already flowing to the process."),
 ("Does Fawoo install on site?",
  "Overseas, Fawoo supplies the unit with written remote support: set-up videos, a written guide and answers by email. Trials are designed so the customer's own team can run and measure them."),
 ("Where can I see Fawoo in person?",
  "World of Concrete 2027, Las Vegas Convention Center, 19 to 21 January 2027, booth N369."),
]
urls.append(page('faq.html',
 'Frequently asked questions about Fawoo friction nanobubble generators',
 'Answers on friction nanobubble generation, CO2 neutralization of spent caustic without acid, CO2 mixing water for concrete, oxygen and ozone water, patents and trials.',
 dl(all_qas), extra_ld=[faq_ld(all_qas)], h1='Frequently asked questions'))

# ---------------------------------------------------------------- EVIDENCE
urls.append(page('evidence.html',
 'Sources, test records and publications behind Fawoo Nanotech figures',
 'Where each Fawoo Nanotech figure comes from: field test records, KOLAS report R-25-009, KCL testing, NTA measurement, arXiv and Research Square preprints, and the company patent register.',
 """
<p class="lead">Every figure on this site comes from one of the records below. Where a figure is our own estimate, the page says so.</p>

<h2>Test records</h2>
<table>
<tr><th>Figure</th><th>Record</th></tr>
<tr><td>Spent caustic pH 12.77 → 8.88, 4 runs 8.58 to 9.17, 13.8 kg CO₂/t</td><td>Field test, Hanwha TotalEnergies Daesan, 19 Nov 2025 (company test record)</td></tr>
<tr><td>Concrete 28-day 110.5%, 3% less cement</td><td>KOLAS-accredited test report R-25-009, August 2025, KS F 2405</td></tr>
<tr><td>Concrete 1-day +31%, 80 MPa pile mix</td><td>Cylinders cast at Sungwon Pile; compressive strength tested by KCL (Korea Conformity Laboratories); interim, two cylinders per condition</td></tr>
<tr><td>Mean 84.3 nm, 4.40 × 10⁸ /mL</td><td>NanoSight NS300 (NTA), Korea Brain Research Institute</td></tr>
<tr><td>DO 8.9 → 36.8 mg/L</td><td>Company test, XM1 unit</td></tr>
<tr><td>Carbon 7.5 kg CO₂/m³</td><td>Fawoo estimate (assumptions stated on the concrete page)</td></tr>
<tr><td>69 patents in 39 countries</td><td>Company patent register, 4 Nov 2026, plus one later grant</td></tr>
</table>

<h2>Publications</h2>
<p>These are preprints, not peer-reviewed journal articles.</p>
<ul>
<li>Nanobubble generation by friction and methods to raise bubble concentration. arXiv: <a href="https://doi.org/10.48550/arXiv.2310.16151">10.48550/arXiv.2310.16151</a></li>
<li>Extending the half-life of friction-generated nanobubble ozone water, with a virus inactivation test. arXiv: <a href="https://doi.org/10.48550/arXiv.2311.06943">10.48550/arXiv.2311.06943</a></li>
<li>Research Square preprints on CO₂ dissolution, N₂ degassing and H₂ water: <a href="https://doi.org/10.21203/rs.3.rs-3836511/v1">rs-3836511</a>, <a href="https://doi.org/10.21203/rs.3.rs-3846725/v1">rs-3846725</a>, <a href="https://doi.org/10.21203/rs.3.rs-3835918/v1">rs-3835918</a></li>
</ul>

<h2>Recognition</h2>
<ul>
<li>CES Innovation Awards 2025 Honoree, Sustainability & Energy/Power: nanobubble generator for real-time CO₂ dissolution</li>
<li>CES Innovation Awards 2026 Honoree, Human Security for All: modular nanobubble generator</li>
<li>K-water (Korea Water Resources Corporation) partner start-up, October 2023</li>
</ul>

<h2>Where units are used</h2>
<p>In Korea: Hanwha TotalEnergies (spent caustic field test), POSCO Plantec, Hyundai Steel, Sungwon Pile (concrete). Abroad: KAUST (Saudi Arabia, CO₂ research), a sewage treatment unit in India, two IDB Lab pilot projects in Colombia, and the Black Sea Agricultural Research Institute in Türkiye.</p>

<h2>Corrections policy</h2>
<p>Figures change only when a dated measurement is published. Earlier English summaries of Fawoo technology are replaced by this site; where they differ, this site is current.</p>
""", h1='Sources and test records'))

# ---------------------------------------------------------------- llms.txt, robots, sitemap
llms = f"""# Fawoo Nanotech (화우나노텍)

> Korean maker (Bucheon, founded 2020) of friction-based inline nanobubble generators. Water and gas pass through a patented flow-path tube; friction against the channel wall splits the gas into nanobubbles (mean 84.3 nm by NTA), so CO2, O2, O3, N2 or H2 dissolves into water that is already flowing. No moving parts in the tube. 69 granted patents in 39 countries, including US 12,042,771 and US 12,611,636. CES Innovation Awards Honoree 2025 and 2026.

Key measured results (each with conditions on the linked page):
- Spent caustic neutralization with CO2 and no sulfuric acid: pH 12.77 to 8.88, Hanwha TotalEnergies Daesan field test, 19 Nov 2025, 7 L/min test unit, measured 15 s after CO2 injection; 4 runs ended at pH 8.58 to 9.17; about 13.8 kg CO2 per tonne. Bicarbonate buffering stops pH near 8.3. Sulfidic caustic must be oxidized first (H2S).
- Concrete: CO2 dissolved in batch water before the mixer. KOLAS-accredited 28-day test (R-25-009): 35.9 vs 32.5 MPa (110.5%) with 3% less cement. Working PHC pile plant 80 MPa mix (Sungwon Pile, tested by KCL): 1-day 65.9 to 86.5 MPa (+31%), 2 cylinders per condition, interim.
- Carbon: direct CO2 fixation is small; Fawoo estimate about 7.5 kg CO2 per m3 for 3% less cement.
- Oxygen: tap water DO 8.9 to 36.8 mg/L (XM1, O2 2 L/min, 19.5 C).

## Pages
- [Technology]({BASE}/technology.html): how friction generation works, NTA results, how to read nanobubble claims
- [Spent caustic CO2 neutralization]({BASE}/spent-caustic-co2-neutralization.html): Daesan field test, chemistry, safety
- [Concrete CO2 mixing water]({BASE}/concrete-co2-mixing-water.html): results, carbon estimate, plant trials
- [Oxygen and ozone water]({BASE}/oxygen-ozone-water.html): dissolved oxygen and ozone data
- [Products]({BASE}/products.html): XM1, XM2, XM3, XM-Q, XM-P, XM-S
- [Patents]({BASE}/patents.html): families and registrations
- [FAQ]({BASE}/faq.html)
- [Sources]({BASE}/evidence.html): test records and preprints

## Contact
- {EMAIL}, +82 32 323 8101, Bucheon, Gyeonggi-do, Republic of Korea
- World of Concrete 2027, Las Vegas, 19 to 21 January 2027, booth N369
"""
open(os.path.join(OUT, 'llms.txt'), 'w', encoding='utf8').write(llms)
open(os.path.join(OUT, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
sm = ''.join(f"<url><loc>{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
print('pages', len(urls))
