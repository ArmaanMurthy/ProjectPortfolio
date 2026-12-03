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
        "home_facts": [("Dates", "Jun–Nov 2026"), ("Result", "Up to 36% less AC energy, validated by Blue Star R&amp;D"), ("Recognition", "Silver medal, IRIS National Fair")],
        "summary": (
            "An offline device that counts the people in a room and sets an ordinary air conditioner to match. "
            "It switches the AC off when the room is empty, lowers the set temperature as more people arrive, and "
            "switches to dry mode when the air gets humid. It talks to the AC by infrared, the way the AC's own "
            "remote does, so nothing on the AC has to be rewired or replaced."
        ),
        "hero": {"src": "occa/iris-presentation.mp4", "poster": "occa/iris-presentation.jpg",
                 "label": "OCCA project video made for IRIS National Fair",
                 "caption": "The video I made for IRIS National Fair 2026–27."},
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
<p>The AC switches off once the room has been empty for 3 minutes. As more people arrive, the set temperature drops in steps from a comfort base taken from the India Model for Adaptive Comfort, and the AC switches to dry mode when the air stays humid.</p>
<p>I tested two versions at Blue Star on an inverter split AC with a calibrated energy meter. Version 1 cut the AC's energy use from 4.78 kWh to 3.04 kWh over 4 hours with the same pattern of people in the room, a 36.4% saving. Version 2 used 1.67 kWh over 4.5 hours against an estimated 2.24 kWh without it, a 25.6% saving, and cost 39% less to build. The device itself uses less than 1% of the energy the AC does and pays back its cost in about 360 days.</p>
</div>
<p class="src">Based on the abstract of my project report and the pitch I gave at IRIS National Fair.</p>"""),
            ("Why I built it", """
<p>At a family gathering the living room kept filling up and then emptying out, and the AC stayed on the same setting all evening. It was stuffy when the room was packed and still running after everyone had left.</p>
<p>Summers are getting hotter and more ACs are being bought every year. I talked to engineers at Blue Star, the AC maker, and they told me cooling based on how many people are in the room was one way to cut the energy ACs use. I built OCCA to test that.</p>"""),
            ("Demo", """
GALLERY:demo"""),
            ("How it works", """
<p>A wide-angle camera on a Raspberry Pi Zero 2 W counts the faces in the room. The detection runs on the Pi itself, so no images are stored or sent anywhere and no internet is needed. A DHT11 sensor measures humidity.</p>
<p>The Pi decides what the AC should be doing (next section) and sends it one complete infrared command, built from the manufacturer's protocol with its checksum. A BC547 transistor drives two IR LEDs in series so the signal reaches the AC from across the room. The device uses less than 1% of the energy the AC does.</p>"""),
            ("Control algorithm", """
<p>The Pi runs these steps in a continuous loop. Each rule only acts once its condition has held for a set time, because real sensor readings jump around.</p>
<div class="two">
<ol class="steps">
  <li><b>Count the people.</b> The Pi runs face detection on each camera frame. It holds the highest count from the last 30 seconds, so someone who looks down at their phone doesn't drop out of the count.</li>
  <li><b>Check for an empty room.</b> If the count has been 0 for 3 minutes, OCCA switches the AC off. The delay means it doesn't switch off when someone just steps out.</li>
  <li><b>Work out the base temperature.</b> The base comes from the India Model for Adaptive Comfort (Manu et al., 2016): <span class="formula">T<sub>base</sub> = 0.28 × T<sub>out</sub> + 17.87</span>, where T<sub>out</sub> is the mean outdoor temperature for the current month, kept within 13–38.5 °C, the range the model was built on. People in India get used to the season, so a slightly warmer setting stays comfortable in hot months and saves energy.</li>
  <li><b>Lower it as more people arrive.</b> More people means more body heat, so the set temperature drops in steps (see the table). Automatic settings always stay between 18 °C and 28 °C.</li>
  <li><b>Check the humidity.</b> If humidity has been at or above 65% for 10 minutes, the AC switches to dry mode to take moisture out of the air.</li>
  <li><b>Send one complete command.</b> If the new setting is different and at least 2 minutes have passed since the last change, OCCA builds a full infrared packet and sends it. The 2-minute gap stops the AC beeping every few seconds.</li>
</ol>
<table class="rules">
  <thead><tr><th>People in the room</th><th>What OCCA does</th></tr></thead>
  <tbody>
    <tr><td>0, for 3 minutes</td><td>Switches the AC off</td></tr>
    <tr><td>1</td><td>Cools at the base temperature</td></tr>
    <tr><td>2–3</td><td>Base − 1 °C</td></tr>
    <tr><td>4–5</td><td>Base − 2 °C</td></tr>
    <tr><td>6 or more</td><td>Base − 3 °C</td></tr>
    <tr><td>Humidity ≥ 65% for 10 min</td><td>Switches to dry mode</td></tr>
  </tbody>
</table>
</div>
<div class="two even">
<div>
<h3>The rule in code</h3>
<p>The temperature rule from the Version 1 firmware (C++ on the ESP32). Version 2 uses the same rule.</p>
<pre class="code"><code>uint8_t occupancyTargetTemperature(uint8_t people) {
    int16_t target = adaptiveBaseTemperature(); // IMAC base
    if (people >= 6)      target -= 3;
    else if (people >= 4) target -= 2;
    else if (people >= 2) target -= 1;
    if (target < 18) target = 18; // safe limits
    if (target > 28) target = 28;
    return target;
}</code></pre>
</div>
<div>
<h3>The infrared packet</h3>
<p>The AC's protocol carries its whole state (power, mode, fan and temperature) in every packet, so sending a temperature change and then a separate fan change could undo the first. OCCA always sends one complete packet per decision. Each packet is 10 bytes, sent most significant bit first on a 38 kHz carrier. A 0 is a 1.03 ms pulse and a 0.544 ms gap; a 1 is a 1.03 ms pulse and a 2.56 ms gap.</p>
<table class="rules">
  <thead><tr><th>Byte</th><th>What it holds</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Start frame, 0x33</td></tr>
    <tr><td>2</td><td>Fan speed and mode</td></tr>
    <tr><td>3</td><td>Power, sleep, turbo, swing</td></tr>
    <tr><td>4</td><td>Temperature, 16–30 °C</td></tr>
    <tr><td>5–9</td><td>Clock and timer</td></tr>
    <tr><td>10</td><td>Checksum: NOT(B1 + … + B9)</td></tr>
  </tbody>
</table>
</div>
</div>
<p class="src">Version 1 also had a CO₂ sensor. At 1,500 ppm or more for 2 minutes it switched the AC to fan mode, and back to cooling once CO₂ stayed below 1,200 ppm for 5 minutes. Version 2 replaced the CO₂ sensor with the much cheaper DHT11, so that rule was dropped.</p>"""),
            ("Challenges", """
<dl class="learn">
  <dt>Counting, not just presence</dt><dd>My first prototype used a radar presence sensor. It could tell someone was in the room but not how many, and the temperature rule needs a count. I switched to a camera.</dd>
  <dt>People "disappearing"</dt><dd>The camera only counts faces turned towards it, so someone looking down at their phone dropped out of the count and the AC clicked off and on. The controller now holds the highest count for 30 seconds and waits for the room to stay empty before switching off.</dd>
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
<p class="src">Blue Star's R&amp;D team validated the results in the letter shown here. At these savings the device pays back its cost in about 360 days. *Only a 30-minute run without the device was possible for Version 2, so its baseline is estimated and the two savings can't be compared directly.</p>
</div>
<figure class="letter"><button class="zoom" type="button" aria-label="Enlarge the Blue Star validation letter"><img src="../assets/media/occa/blue-star-letter.jpg" alt="Validation letter from Blue Star's R&amp;D team" loading="lazy"></button><figcaption>Blue Star's validation letter. Click to enlarge.</figcaption></figure>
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
            ("Blue Star validation letter", "occa/Blue-Star-validation-letter.pdf", "1 page", "short"),
            ("Project report", "occa/OCCA-report.pdf", "33 pages", ""),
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
        "home_facts": [("Dates", "Jun 2025–Jun 2026"), ("Result", "Lifts 0.5 kg, voice to motion in under 2 s"), ("Recognition", "Silver medal, INSEF")],
        "summary": (
            "A robotic arm worn on a backpack frame, for people with essential tremor or Parkinson's disease. "
            "The user says what they want, the arm finds the object and picks it up, so nobody has to hold a "
            "joystick with shaking hands. It won a silver medal at INSEF."
        ),
        "hero": {"src": "helping-hand/iris-presentation.mp4", "poster": "helping-hand/iris-presentation.jpg",
                 "label": "Helping Hand project video made for IRIS National Fair",
                 "caption": "The video I made for IRIS National Fair, showing Version 2."},
        "facts": [
            ("Dates", "June 2025–June 2026"),
            ("Built with", "ESP32, Raspberry Pi 5, iPhone LiDAR, 3 mm aluminium, 80 kg·cm servos"),
            ("Performance", "0.5 kg payload, about 1.5 hours per charge"),
            ("Recognition", "Silver medal, INSEF"),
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
        "one_line": "A combustion cannon made from PVC pipe, fired by a lighter's spark.",
        "home_facts": [("Dates", "Jun–Nov 2024")],
        "summary": (
            "A combustion cannon made from PVC pipe. Fuel goes into the chamber, a spark from a lighter ignites it, "
            "and the pressure can only escape down the barrel, taking the projectile with it."
        ),
        "hero": {"src": "cannon/demo.mp4", "poster": "cannon/demo.jpg",
                 "label": "The cannon firing",
                 "caption": "Firing the second version."},
        "facts": [
            ("Dates", "June–November 2024"),
            ("Built with", "PVC pipe and fittings, end cap with a nozzle, lighter igniter"),
        ],
        "sections": [
            ("How it works", """
<p>A nozzle in the end cap lets fuel into the combustion chamber. A lighter fitted through a hole in the chamber makes the spark that ignites it, and the pressure from the burning fuel pushes the projectile out of the barrel.</p>"""),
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
