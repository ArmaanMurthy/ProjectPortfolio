"""Text and media for each project page. Edit here, then run:  python3 scripts/build_pages.py

Section bodies are HTML. These placeholders are swapped for media:
  GALLERY        the project's "gallery" list
  GALLERY:key    the project's "gallery_key" list
  DOCS           the project's documents, embedded
Any section that contains media is laid out full width.
"""

PROJECTS = [
    # ------------------------------------------------------------------ OCCA
    {
        "slug": "occa",
        "name": "OCCA",
        "title": "OCCA: occupancy-controlled cooling",
        "dates": "Jun–Nov 2026",
        "thumb": "occa/device-v2.jpg",
        "thumb_alt": "OCCA Version 2 mounted on a wall, its display showing the head count and AC setting",
        "one_line": "A ₹3,500 device that counts the people in a room and sets an ordinary air conditioner to match.",
        "home_facts": [("Dates", "Jun–Nov 2026"), ("Result", "Up to 36% less AC energy, validated by AC manufacturer Blue Star"), ("Recognition", "Silver medal, IRIS National Fair")],
        "summary": (
            "An offline device that cuts the energy an ordinary air conditioner wastes by setting it to match the "
            "number of people in the room. It switches the AC off when the room is empty, lowers the set temperature "
            "as more people arrive, and switches to dry mode when the air gets humid. In tests at Blue Star, an Indian "
            "AC manufacturer, it cut the AC's energy use by up to 36%. It talks to the AC by infrared, the way the "
            "AC's own remote does, so nothing on the AC has to be rewired or replaced."
        ),
        "hero": {"src": "occa/iris-presentation.mp4", "poster": "occa/iris-presentation.jpg",
                 "label": "OCCA project video made for IRIS National Fair",
                 "caption": "The video I made for IRIS National Fair 2026–27.", "autoview": True},
        "facts": [
            ("Dates", "June–November 2026"),
            ("Cost", "₹3,514 (Version 2)"),
            ("Built with", "Raspberry Pi Zero 2 W, wide-angle camera, DHT11, OLED, IR LEDs"),
            ("Recognition", "Silver medal, IRIS National Fair 2026–27"),
        ],
        "sections": [
            ("Abstract", """
<div class="abstract">
<p>Summers are getting hotter and the number of air conditioners in India is expected to rise sharply, yet most room ACs run at one fixed setting whether the room is full or empty. OCCA is a ₹3,514 offline retrofit device that makes an ordinary AC respond to the people in the room. A wide-angle camera on a Raspberry Pi Zero 2 W counts heads on the device itself, so no images are stored or sent, and a DHT11 sensor measures humidity. The Pi controls the AC by infrared, the same way its own remote does, so nothing on the AC is rewired or replaced.</p>
<p>The AC switches off once the room has been empty for 3 minutes. As more people arrive, the target temperature is lowered from a seasonal comfort temperature, taken from the India Model for Adaptive Comfort, and then corrected using the measured room temperature. The AC switches to dry mode when the air stays humid.</p>
<p>I tested two versions at Blue Star, an Indian air-conditioner manufacturer, on an inverter split AC with a calibrated energy meter. Version 1 cut the AC's energy use from 4.78 kWh to 3.04 kWh over 4 hours with the same pattern of people in the room, a 36.4% saving. Version 2 used 1.67 kWh over 4.5 hours against an estimated 2.24 kWh without it, a 25.6% saving, and cost 39% less to build. The device itself uses less than 1% of the energy the AC does and pays back its cost in about 360 days.</p>
</div>
<p class="src">Based on the abstract of my research paper and the pitch I gave at IRIS National Fair.</p>"""),
            ("Why I built it", """
<p>Summers are getting hotter, so more people are buying air conditioners. More ACs use more energy, which adds to the rising temperatures, and hotter summers lead to even more ACs being bought. I realised that to break this cycle, ACs had to become more efficient.</p>
<p>At a family gathering the living room kept filling up and then emptying out, and the AC stayed on the same setting all evening. It was stuffy when the room was packed and still running after everyone had left. I talked to engineers at Blue Star, the AC manufacturer, and they told me that cooling based on how many people are in the room was one way to cut the energy ACs use. I built OCCA to test that.</p>"""),
            ("Demo", """
GALLERY:demo"""),
            ("How it works", """
<p>A wide-angle camera on a Raspberry Pi Zero 2 W counts the faces in the room. The detection runs on the Pi itself, so no images are stored or sent anywhere and no internet is needed. A DHT11 sensor measures humidity.</p>
<p>The Pi decides what the AC should be doing (next section) and sends it one complete infrared command, built from the manufacturer's protocol with its checksum. A BC547 transistor drives two IR LEDs in series so the signal reaches the AC from across the room. The device uses less than 1% of the energy the AC does.</p>"""),
            ("Control algorithm", """
<p>Every few seconds OCCA looks at the room and decides whether the AC needs a new command. It works from four inputs: the head count, the month, and the room temperature and humidity from the DHT11.</p>
<ol class="steps">
  <li><b>Smooth the head count.</b> The raw count jumps when people look down or walk behind each other. OCCA takes the median of the last three frames to remove one-off errors, then the 80th percentile of the last minute, so anyone visible for about a fifth of that minute still counts.</li>
  <li><b>Switch off an empty room.</b> After 3 minutes with nobody counted, the AC goes off. It comes back on as soon as people are counted again.</li>
  <li><b>Set a comfort temperature for the season.</b> The India Model for Adaptive Comfort (Manu et al., 2016) gives <span class="formula">comfort = 0.28 × T<sub>month</sub> + 17.87</span>, where T<sub>month</sub> is the month's average outdoor temperature. People who have lived through a hot month are comfortable at a warmer indoor temperature, so the room can sit warmer in summer.</li>
  <li><b>Lower the target for a busy room.</b> Each seated person gives off about 70–75 W of heat, so the target sent to the AC falls in a straight line from the comfort temperature for 1 person to 18 °C for 20 people, the room's capacity. It always stays between 18 °C and 28 °C.</li>
  <li><b>Correct it with the measured temperature.</b> The formula can't know the room's size, the sun or the AC's power. After 15 minutes of cooling, OCCA checks the room temperature every 10 minutes and moves the target 1 °C if the room is more than 1.5 °C off comfort, up to 2 °C either way. The head count lets it react within minutes of people arriving; this correction fixes what the estimate got wrong.</li>
  <li><b>Don't change too often.</b> The setting only changes when the target is at least 0.75 °C from the current one. Colder changes wait at least 5 minutes and warmer ones 10, in case people come back.</li>
  <li><b>Dry mode for humid air.</b> At 65% humidity or more for 10 minutes, with the room no more than 1 °C above comfort, the AC switches to dry mode. It goes back to cooling at 55% or less, or if the room gets more than 2 °C above comfort. 65% is the upper limit in ASHRAE Standard 62.1.</li>
</ol>"""),
            ("Challenges", """
<dl class="learn">
  <dt>Counting, not just presence</dt><dd>My first prototype used a radar presence sensor. It could tell someone was in the room but not how many, and the temperature rule needs a count. I switched to a camera.</dd>
  <dt>People "disappearing"</dt><dd>The camera only counts faces turned towards it, so someone looking down at their phone dropped out of the count and the AC clicked off and on. The controller now smooths the count over the last minute and waits for the room to stay empty for 3 minutes before switching off.</dd>
  <dt>Faulty remote codes</dt><dd>I first recorded IR codes from the AC's remote. Decoding them against the manufacturer's protocol sheet showed four faults, including an "energy saver" button that actually sent sleep mode. Now every command is generated from the specification.</dd>
  <dt>Camera view</dt><dd>Version 1's AI camera only saw an 85° cone up to about 3 m, so people at the sides of the room were missed. Version 2 uses a wide-angle camera on a Raspberry Pi, which sees the whole seating area.</dd>
  <dt>IR range</dt><dd>In Version 1 the IR LEDs ran straight off a GPIO pin, which limited how far the signal reached. Version 2 drives them through a BC547 transistor.</dd>
  <dt>Cost</dt><dd>Version 1 cost ₹5,753, mostly because of the CO₂ sensor. Swapping it for a DHT11 humidity sensor brought Version 2 down to ₹3,514.</dd>
</dl>"""),
            ("Testing", """
<p>I tested both versions at Blue Star, on an inverter split AC in a closed room. A Masibus energy meter, with a current transformer clamped around the AC's supply wire, measured how much energy the AC used.</p>
<p>In the Version 1 test, OCCA controlled the AC for four hours while I changed the number of people in the room, including a full hour with nobody there. Then the AC ran for four hours at a fixed 23 °C with the same pattern of people, the way a normal user would run it. Every 15 minutes I wrote down the number of people, the set temperature, the AC's state and the meter reading. For Version 2, OCCA ran the AC for 4.5 hours with a similar pattern of people, and I checked the head count against the room on a live camera view in a phone browser.</p>
GALLERY:testing"""),
            ("Results", """
<div class="split">
<div>
<table>
  <thead><tr><th>Test</th><th>Without OCCA</th><th>With OCCA</th><th>Saved</th></tr></thead>
  <tbody>
    <tr><td>Version 1, 24 Sep 2026, 4 h</td><td>4.78 kWh</td><td>3.04 kWh</td><td class="big">36.4%</td></tr>
    <tr><td>Version 2, 20 Nov 2026, 4.5 h</td><td>2.24 kWh*</td><td>1.67 kWh</td><td class="big">25.6%</td></tr>
  </tbody>
</table>
<p class="src">The R&amp;D team at Blue Star, the air-conditioner manufacturer, validated the results in the letter shown here. At these savings the device pays back its cost in about 360 days. *Only a 30-minute run without the device was possible for Version 2, so its baseline is estimated and the two savings can't be compared directly.</p>
</div>
<figure class="letter"><button class="zoom" type="button" aria-label="Enlarge the validation letter from AC manufacturer Blue Star"><img src="../assets/media/occa/blue-star-letter.jpg" alt="Validation letter from Blue Star's R&amp;D team" loading="lazy"></button><figcaption>Validation letter from AC manufacturer Blue Star. Click to enlarge.</figcaption></figure>
</div>"""),
            ("Versions 1 and 2", "GALLERY"),
            ("IRIS National Fair", "GALLERY:iris"),
            ("What I learned", """
<dl class="learn">
  <dt>Embedded programming</dt><dd>Programming the ESP32 in the Arduino IDE: several I²C devices on one bus, non-blocking code with timers, FreeRTOS tasks and a small web dashboard.</dd>
  <dt>Infrared protocols</dt><dd>Decoding the remote's signals bit by bit against the protocol sheet, including the carrier, timing and checksum, and building correct packets from the specification.</dd>
  <dt>CAD and 3D printing</dt><dd>Designing both enclosures in Onshape with openings for the camera, sensor, display and IR LEDs, then printing them.</dd>
  <dt>Electronics</dt><dd>Designing the circuit and soldering it onto a Zero PCB, including the transistor driver for the IR LEDs.</dd>
  <dt>Testing</dt><dd>Planning a controlled comparison with a calibrated energy meter, recording readings every 15 minutes and working out the savings.</dd>
</dl>"""),
            ("Documents", "DOCS"),
        ],
        "gallery_demo": [
            ("video", "occa/demo.mp4", "Demo shown at IRIS National Fair: the AC turns on when someone is detected and switches off after the room has been empty.", "wide"),
        ],
        "gallery_testing": [
            ("img", "occa/detect-two.jpg", "Live camera view during the Version 2 test: two people counted, AC cooling at 24 °C", ""),
            ("img", "occa/detect-three.jpg", "Three people counted, including two looking down at their phones", ""),
        ],
        "gallery": [
            ("img", "occa/device-v2.jpg", "Version 2 on the wall. The display shows the head count, temperature, humidity and the setting sent to the AC.", "tall"),
            ("img", "occa/device-v1.jpg", "Version 1, next to the AC remote it replaces", "tall"),
            ("img", "occa/cad-v2.jpg", "Version 2 enclosure, modelled in Onshape", "wide contain"),
        ],
        "gallery_iris": [
            ("img", "occa/iris-medal.jpg", "With the silver medal", "tall"),
            ("img", "occa/iris-booth.jpg", "My booth", "tall"),
            ("img", "occa/iris-medalists.jpg", "Silver medal winners at IRIS National Fair 2026–27", "wide"),
        ],
        "docs": [
            ("Validation letter from AC manufacturer Blue Star", "occa/Blue-Star-validation-letter.pdf", "1 page", "short"),
            ("Research paper", "occa/OCCA-report.pdf", "33 pages", ""),
        ],
    },
    # ------------------------------------------------------------------ Helping Hand
    {
        "slug": "helping-hand",
        "name": "Helping Hand",
        "title": "Helping Hand",
        "dates": "Jun 2025–Jun 2026",
        "thumb": "helping-hand/device-flat.jpg",
        "thumb_alt": "The Helping Hand arm laid flat, with its gripper, aluminium links and the electronics on the mounting plate",
        "thumb_pos": "center 50%",
        "one_line": "A voice-controlled robotic arm, worn on the back, for people with essential tremor or Parkinson's disease.",
        "home_facts": [("Dates", "Jun 2025–Jun 2026"), ("Result", "Lifts 0.5 kg, voice to motion in under 2 s"), ("Recognition", "Silver, INSEF Regional Fair; CREST Gold Award")],
        "summary": (
            "A robotic arm worn on a backpack frame, for people with essential tremor or Parkinson's disease. "
            "The user says what they want, the arm finds the object and picks it up, so nobody has to hold a "
            "joystick with shaking hands. It won silver at the INSEF Regional Fair 2025–26 and a CREST Gold Award."
        ),
        "hero": {"src": "helping-hand/iris-presentation.mp4", "poster": "helping-hand/iris-presentation.jpg",
                 "label": "Helping Hand project video made for IRIS National Fair",
                 "caption": "The video I made for IRIS National Fair, showing Version 2.", "autoview": True},
        "facts": [
            ("Dates", "June 2025–June 2026"),
            ("Built with", "ESP32, Raspberry Pi 5, iPhone LiDAR, 3 mm aluminium, 80 kg·cm servos"),
            ("Performance", "0.5 kg payload, about 1.5 hours per charge"),
            ("Recognition", "Silver, INSEF Regional Fair 2025–26; CREST Gold Award (British Science Association)"),
        ],
        "sections": [
            ("Abstract", """
<div class="abstract">
<p>Helping Hand is a portable, voice-controlled robotic arm that helps people with essential tremor and Parkinson's disease do everyday upper-limb tasks on their own, without relying on medication. Tremors make drinking, eating and picking things up difficult, unsafe and often embarrassing. Current options (beta blockers and anticonvulsants, weighted utensils, tremor-cancelling gloves and surgery) have significant side effects, cost too much, or help with only a few activities.</p>
<p>After a review of medical and engineering work and interviews with patients, I designed a 5-DOF arm in CAD, choosing the link shape and material (3 mm aluminium with triangular cut-outs) with static torque calculations and finite-element analysis. High-torque servos and an 8 Ah, 14.8 V Li-Po battery were chosen from measured current draw, and the control electronics are built around an ESP32. Vosk speech recognition on a Raspberry Pi 5 picks the object's name out of the command and sends it to a LiDAR-equipped phone running YOLOv8. A Python inverse-kinematics solver turns the object's 3-D position into joint angles, which go over Wi-Fi to the ESP32.</p>
<p>I tested the arm on a table mount first for safety, then tested manual control while wearing it. It lifts 0.5 kg, runs for about 1.3–1.5 hours under heavy use, keeps a structural safety factor above 3, and usually moves within 2 seconds of a voice command.</p>
</div>
<p class="src">Adapted from the abstract of my research report (below).</p>"""),
            ("Why I built it", """
<p>My great-uncle has had essential tremor for 34 years. I watched him spill water and drop his phone, and the medication that calms the tremor leaves him dizzy and tired. The portable robotic arm I found in my research is controlled with a joystick, which is exactly what someone with a tremor can't use.</p>"""),
            ("Demos", "GALLERY:demos"),
            ("How it works", """
<p>Speech recognition (Vosk) on a Raspberry Pi 5 picks the object out of the command. An iPhone running YOLOv8 finds the object and its LiDAR measures where it is. A Python inverse-kinematics solver turns that position into joint angles and sends them over Wi-Fi to the ESP32 that drives the servos.</p>"""),
            ("Results", """
<table>
  <thead><tr><th>Target</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td>Payload of at least 0.5 kg</td><td class="big">0.5 kg</td></tr>
    <tr><td>Runtime of at least 1 hour</td><td class="big">about 1.5 h</td></tr>
    <tr><td>Voice to motion under 3 s</td><td class="big">usually under 2 s</td></tr>
    <tr><td>Safety factor above 2</td><td class="big">3.58 and 7.98</td></tr>
  </tbody>
</table>
<p class="src">Safety factors are from FEA of the two arm links. Voice and positioning accuracy haven't been measured with numbers yet.</p>"""),
            ("Awards", """
<p>Helping Hand won silver at the Indian Science and Engineering Fair (INSEF) Regional Fair 2025–26, and a Gold CREST Award, which the British Science Association gives for extended research and engineering projects.</p>
GALLERY:awards"""),
            ("Challenges", """
<dl class="learn">
  <dt>Too heavy to wear</dt><dd>I first chose 8 mm polycarbonate, but the torque calculations showed the shoulder and elbow would need 150 kg·cm motors I couldn't afford. 3 mm aluminium brought that down to about 100 kg·cm, and triangular cut-outs brought it within the 80 kg·cm motors. FEA showed the cut-outs kept the safety factor above the margin I needed.</dd>
  <dt>Burnt-out wrist motors</dt><dd>The 20 kg·cm wrist and gripper motors couldn't lift 0.5 kg with the arm fully extended and burned out in testing. Their ratings didn't account for the load at full extension. I upgraded them to 25 kg·cm and partly redesigned the gripper housing to fit.</dd>
  <dt>Arm moving the wrong way</dt><dd>The phone measured the right coordinates but the arm moved the opposite way. Some servos were mounted the other way round from what the IK solver assumed. I fixed it in firmware by sending 180° − θ to those motors.</dd>
  <dt>Voice control</dt><dd>A microphone on the ESP32 didn't have enough computing power. Spoken step-by-step instructions like "motor 1, up" worked but were too tiring to use. The final version runs speech recognition on a Raspberry Pi and takes commands like "Target bottle".</dd>
</dl>"""),
            ("The arm", "GALLERY"),
            ("Version 1", """
<p>Before the wearable version, I built the arm on a table mount to test voice control safely.</p>
GALLERY:walk"""),
            ("Next steps", """
<dl class="learn">
  <dt>More commands</dt><dd>Commands like "Bring me the banana" or "Place it on the table", which need the arm to understand intent and plan several moves.</dd>
  <dt>Better gripper</dt><dd>Soft fingers with force sensing, so it can hold irregular and fragile objects.</dd>
  <dt>Its own depth camera</dt><dd>A Luxonis OAK-D SR in place of the iPhone, so users don't need a phone with LiDAR.</dd>
  <dt>Testing with patients</dt><dd>Supervised trials with people who have essential tremor, after ethics review, measuring task completion and time against doing the task unassisted.</dd>
</dl>"""),
            ("What I learned", """
<dl class="learn">
  <dt>Calculate before buying</dt><dd>Working through the torque equations before ordering parts is what showed polycarbonate and 150 kg·cm motors would make the arm too heavy to wear.</dd>
  <dt>Datasheets aren't the whole story</dt><dd>The wrist motors met their rating on paper and still burned out, so I now leave margin for the loads a part actually sees.</dd>
  <dt>Debugging step by step</dt><dd>The reversed servos looked like a hardware fault. Tracing the symptom found a mismatch between the solver and how the motors were mounted, and the fix was three lines of firmware.</dd>
  <dt>New tools</dt><dd>I learnt Fusion 360 and SolidWorks, ESP32 servo control, inverse kinematics, FEA and the basics of Xcode for this project.</dd>
  <dt>What I'd change</dt><dd>Next time I'd test the voice-to-arm pipeline with a cheap servo before the full build, and write the test plan at the start.</dd>
</dl>"""),
            ("Documents", "DOCS"),
        ],
        "gallery_demos": [
            ("video", "helping-hand/voice-demo.mp4", "Voice control test with the arm mounted on a table (sped up)", ""),
            ("video", "helping-hand/cork-demo.mp4", "Worn on the back, picking up a cork (manual control)", "tall"),
            ("video", "helping-hand/ball-demo.mp4", "Picking up a ball from a table (manual control)", "tall"),
        ],
        "gallery": [
            ("img", "helping-hand/worn-cork.jpg", "Wearing the arm and picking up a cork", "tall"),
            ("img", "helping-hand/components.jpg", "Arm and electronics assembled on the mounting plate", "tall"),
            ("img", "helping-hand/back.jpg", "Backpack frame and arm", "tall"),
            ("img", "helping-hand/with-arm.jpg", "Wearing the arm on its backpack frame", "tall"),
        ],
        "gallery_awards": [
            ("img", "helping-hand/insef-silver.jpg", "INSEF Regional Fair 2025–26 certificate, Silver", "wide"),
            ("img", "helping-hand/crest-gold.jpg", "Gold CREST Award certificate", "tall"),
        ],
        "gallery_walk": [
            ("video", "helping-hand/v1-explanation.mp4", "Version 1, table-mounted: explaining voice control", "wide"),
        ],
        "docs": [
            ("Research report", "helping-hand/Helping-Hand-report.pdf", "30 pages", ""),
        ],
    },
    # ------------------------------------------------------------------ Lightning Spear
    {
        "slug": "lightning-spear",
        "name": "Lightning Spear",
        "title": "Lightning Spear",
        "dates": "May–Jul 2026",
        "thumb": "lightning-spear/spear.jpg",
        "thumb_alt": "The Lightning Spear mounted on a wall, with its two electrodes at the top",
        "thumb_pos": "center 20%",
        "one_line": "A handheld spear that makes a high-voltage plasma arc between two electrodes at its tip.",
        "home_facts": [("Dates", "May–Jul 2026")],
        "summary": (
            "A handheld spear that makes a high-voltage plasma arc between two electrodes at its tip. "
            "A battery powers a ZVS driver, which drives a flyback transformer to step the voltage up."
        ),
        "hero": {"src": "lightning-spear/demo.mp4", "poster": "lightning-spear/demo.jpg",
                 "label": "The Lightning Spear producing an arc",
                 "caption": "Switching the spear on and producing an arc."},
        "facts": [
            ("Dates", "May–July 2026"),
            ("Built with", "ZVS driver, flyback transformer, battery, two electrodes"),
        ],
        "sections": [
            ("Why I built it", """
<p>A fascination with lightning led me to study plasma and how it forms. To understand it properly I wanted to make it myself, so I set out to build a handheld device that produces a plasma arc.</p>
<p>I chose the form of a spear because it reflects the two sides of lightning. Lightning is beautiful and also terrifyingly dangerous, just as a spear can be an ornament on a wall or a weapon.</p>"""),
            ("How it works", """
<p>The battery and power switch sit at the bottom of the shaft. The ZVS driver turns the battery's DC into a high-frequency current for the flyback transformer, and the transformer's high-voltage output goes to the two electrodes at the top, where the arc forms.</p>"""),
            ("Walkthrough", "GALLERY"),
            ("What I learned", """
<p>I built the spear to learn high-voltage electronics. I learnt how a ZVS driver and a flyback transformer work together to step a battery's voltage up far enough to make an arc, and how to wire and fit them into a handheld shaft.</p>"""),
        ],
        "gallery": [
            ("video", "lightning-spear/explanation.mp4", "Walking through the parts, then the arc in the dark", "wide"),
            ("img", "lightning-spear/spear.jpg", "The finished spear", "tall"),
        ],
        "docs": [],
    },
    # ------------------------------------------------------------------ Mech Suit
    {
        "slug": "mech-suit",
        "name": "Mech Suit",
        "title": "Mech Suit",
        "dates": "Jul 2025–present",
        "thumb": "mech-suit/prototype.jpg",
        "thumb_alt": "Armaan sitting in the mech suit frame with the cannon mounted on its side",
        "thumb_pos": "center 35%",
        "one_line": "A wooden frame I can sit in and drive, built on an electric wheelchair, with a cannon on one side.",
        "home_facts": [("Dates", "Jul 2025–present"), ("Status", "Frame, door and cannon done; saw arm next")],
        "summary": (
            "A frame I can sit in and drive, built on an electric wheelchair base. The cannon is mounted on one "
            "side, a door is fitted, and a saw arm is going on the other side."
        ),
        "hero": {"src": "mech-suit/moving.mp4", "poster": "mech-suit/moving.jpg",
                 "label": "Armaan driving the mech suit forwards and backwards",
                 "caption": "First drive test: forwards, backwards and turning.", "muted": True},
        "facts": [
            ("Dates", "July 2025–present"),
            ("Base", "Electric wheelchair"),
            ("Frame", "Wood, bolted to the chair"),
            ("Status", "Saw arm and walls next"),
        ],
        "sections": [
            ("Why I built it", """
<p>After watching Iron Man, the Hulkbuster suit became my favourite piece of superhero gear, and I wanted to build one for myself. I had no engineering knowledge when I started, so I couldn't build legs and arms. Instead I stripped the idea down to what I saw as the core of a mech suit: a machine the user operates from inside, which moves them around and has offensive capability. The combustion cannon I had already built was the natural choice for one of its arms.</p>
<p>For mobility I first tried electric skateboards under a platform. Then I saw my grandfather's old electric wheelchair and realised it would work better, since it was already built to carry a seated person and drive. I removed parts of it and fixed a wooden frame to it so I could build on top.</p>"""),
            ("Current build", """
<p>The frame, the cannon and a door are done. Next I'm adding a saw arm on the side opposite the cannon. The saw itself is already built. After that I plan to add walls around the frame.</p>
GALLERY"""),
            ("Plan and first build", """
<p>I started with three sketches: a seat inside a frame of beams, wheels or treads driven by a motor, a claw arm on one side and a cannon with a loader on the other. The first build added wooden panels to the back and sides of the wheelchair.</p>
GALLERY:plan"""),
            ("What I learned", """
<p>The Mech Suit was my first major project and how I learnt woodworking. I planned all of it myself, and the design went through many redesigns before the frame you see here. Along the way I learnt to use drills, routers and power saws.</p>"""),
        ],
        "gallery": [
            ("img", "mech-suit/prototype.jpg", "Latest prototype, with the cannon mounted on the right", "tall"),
            ("img", "mech-suit/in-suit.jpg", "Sitting in the frame", "tall"),
            ("video", "mech-suit/saw.mp4", "Testing the saw for the arm", "wide"),
        ],
        "gallery_plan": [
            ("video", "mech-suit/plan.mp4", "Explaining the plan for the frame", "wide"),
            ("img", "mech-suit/drawing-front.jpg", "Sketch: front view", "wide contain"),
            ("img", "mech-suit/drawing-left.jpg", "Sketch: left view", "contain"),
            ("img", "mech-suit/drawing-right.jpg", "Sketch: right view", "contain"),
            ("img", "mech-suit/early-build.jpg", "First wooden panels on the wheelchair", "tall"),
        ],
        "docs": [],
    },
    # ------------------------------------------------------------------ Cannon
    {
        "slug": "cannon",
        "name": "Cannon",
        "title": "Cannon",
        "dates": "Jun–Nov 2024",
        "thumb": "cannon/close-up.jpg",
        "thumb_alt": "The PVC combustion cannon on a table",
        "one_line": "A combustion cannon made from PVC pipe, lit by a spark from a grill igniter wired into the chamber.",
        "home_facts": [("Dates", "Jun–Nov 2024")],
        "summary": (
            "A combustion cannon made from PVC pipe. Fuel goes into the chamber, a spark between two screws inside it ignites it, "
            "and the pressure can only escape down the barrel, taking the projectile with it."
        ),
        "hero": {"src": "cannon/demo.mp4", "poster": "cannon/demo.jpg",
                 "label": "The cannon firing",
                 "caption": "Firing the second version."},
        "facts": [
            ("Dates", "June–November 2024"),
            ("Built with", "PVC pipe and fittings, end cap with a nozzle, grill igniter wired to two screws"),
        ],
        "sections": [
            ("Why I built it", """
<p>Iron Man was the inspiration, in particular the repulsors built into his suit. I wanted to build my own device that could launch a projectile with real force, and a combustion cannon was a version I could make from PVC pipe. It later became one of the arms of my Mech Suit.</p>"""),
            ("How it works", """
<p>A nozzle in the end cap lets fuel into the combustion chamber. To light it, I took apart a grill igniter, drilled two screws into the combustion chamber and attached the igniter's wires to them. Pressing the igniter makes a spark jump between the screws inside the chamber, which ignites the fuel, and the pressure from the burning fuel pushes the projectile out of the barrel.</p>"""),
            ("Close-up and design", "GALLERY"),
            ("What I learned", """
<p>The cannon is my earliest project here. Building it taught me how burning fuel in a closed chamber builds pressure, and how to cut and fit PVC so the pressure only has one way out.</p>"""),
        ],
        "gallery": [
            ("video", "cannon/close-up.mp4", "Firing, close up", "wide"),
            ("video", "cannon/description.mp4", "Explaining the design before the build", "wide"),
        ],
        "docs": [],
    },
]
