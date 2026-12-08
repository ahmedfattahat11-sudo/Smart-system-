import streamlit as st

st.set_page_config(
    page_title="4-Level Automated Smart Parking System (48 Slides)",
    page_icon="🅿️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM DARK / RED INDUSTRIAL THEME ---
st.markdown("""
<style>
    .stApp {
        background-color: #0B0C0E;
        color: #F4F4F5;
    }
    section[data-testid="stSidebar"] {
        background-color: #121316;
        border-right: 1px solid #27272A;
    }
    .slide-container {
        background: linear-gradient(145deg, #16181D 0%, #111216 100%);
        border: 1px solid #27272A;
        border-left: 6px solid #E50914;
        border-radius: 14px;
        padding: 38px 46px;
        min-height: 520px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.55);
    }
    .section-divider {
        background: linear-gradient(135deg, #1C0A0D 0%, #141519 100%);
        border: 1px solid #450A0A;
        border-left: 8px solid #E50914;
        border-radius: 14px;
        padding: 72px 56px;
        min-height: 520px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .sec-tag {
        color: #EF4444;
        font-size: 0.92rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .slide-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.2;
        margin-bottom: 16px;
    }
    .divider-title {
        font-size: 2.75rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.15;
        margin-bottom: 18px;
    }
    .slide-lead {
        font-size: 1.1rem;
        color: #D4D4D8;
        line-height: 1.65;
        margin-bottom: 20px;
        background-color: #1E2028;
        padding: 14px 18px;
        border-radius: 8px;
        border-left: 3px solid #EF4444;
    }
    .bullet-list {
        list-style-type: none;
        padding-left: 0;
        margin-top: 8px;
    }
    .bullet-list li {
        font-size: 1.06rem;
        line-height: 1.65;
        color: #E4E4E7;
        margin-bottom: 13px;
        padding-left: 22px;
        position: relative;
    }
    .bullet-list li::before {
        content: "▸";
        color: #EF4444;
        font-weight: bold;
        position: absolute;
        left: 0;
    }
    .bullet-list strong {
        color: #FFFFFF;
    }
    .badge-row {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin-top: 24px;
    }
    .badge {
        background-color: #1F222A;
        border: 1px solid #3F3F46;
        color: #F4F4F5;
        padding: 8px 14px;
        border-radius: 6px;
        font-size: 0.92rem;
        font-weight: 600;
    }
    .footer-note {
        margin-top: 18px;
        padding: 12px 16px;
        background-color: #18181B;
        border: 1px solid #27272A;
        border-radius: 8px;
        color: #FCA5A5;
        font-weight: 600;
        font-size: 0.98rem;
    }
    table.custom-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 10px;
        font-size: 0.96rem;
    }
    table.custom-table th {
        background-color: #7F1D1D;
        color: #FFFFFF;
        text-align: left;
        padding: 11px 13px;
        border: 1px solid #3F3F46;
    }
    table.custom-table td {
        background-color: #18191E;
        color: #E4E4E7;
        padding: 10px 13px;
        border: 1px solid #27272A;
        vertical-align: top;
    }
    table.custom-table tr:nth-child(even) td {
        background-color: #131418;
    }
</style>
""", unsafe_allow_html=True)

# --- SVG DIAGRAMS FOR SLIDES 5 & 10 ---
TOWER_SVG = """
<div style="display:flex; gap:24px; align-items:center; flex-wrap:wrap; margin-top:8px;">
  <div style="flex:1.4; min-width:340px; background:#121318; border:1px solid #27272A; border-radius:10px; padding:16px;">
    <svg viewBox="0 0 540 360" width="100%" xmlns="http://www.w3.org/2000/svg">
      <rect x="30" y="315" width="480" height="22" rx="3" fill="#334155" stroke="#94A3B8" stroke-width="1.5"/>
      <text x="270" y="330" fill="#F8FAFC" font-size="12" font-weight="bold" text-anchor="middle">5mm MDF Base Plate (40 cm × 25 cm)</text>

      <rect x="65" y="255" width="8" height="60" fill="#EF4444"/>
      <line x1="69" y1="258" x2="105" y2="232" stroke="#FCA5A5" stroke-width="3"/>
      <text x="68" y="222" fill="#FCA5A5" font-size="11" font-weight="bold" text-anchor="middle">HC-SR04 &amp; SG90</text>

      <rect x="115" y="45" width="10" height="270" fill="#475569"/>
      <rect x="255" y="45" width="10" height="270" fill="#475569"/>
      <rect x="445" y="45" width="10" height="270" fill="#475569"/>

      <rect x="105" y="35" width="170" height="12" fill="#334155"/>
      <rect x="165" y="8" width="50" height="27" rx="3" fill="#E50914"/>
      <text x="190" y="25" fill="#FFFFFF" font-size="11" font-weight="bold" text-anchor="middle">NEMA 17</text>

      <line x1="190" y1="47" x2="190" y2="315" stroke="#94A3B8" stroke-width="4" stroke-dasharray="5,4"/>

      <rect x="132" y="205" width="116" height="14" rx="2" fill="#CBD5E1"/>
      <rect x="150" y="187" width="80" height="18" rx="2" fill="#DC2626"/>
      <text x="190" y="199" fill="#FFFFFF" font-size="10" font-weight="bold" text-anchor="middle">Hydraulic Shuttle</text>
      <text x="190" y="233" fill="#E2E8F0" font-size="11" font-weight="bold" text-anchor="middle">Lift Deck (10×20 cm) + IR #1</text>

      <rect x="265" y="90" width="180" height="9" fill="#64748B"/>
      <text x="355" y="82" fill="#F8FAFC" font-size="12" font-weight="bold" text-anchor="middle">Level 4 Bay + IR #5</text>

      <rect x="265" y="148" width="180" height="9" fill="#64748B"/>
      <text x="355" y="140" fill="#F8FAFC" font-size="12" font-weight="bold" text-anchor="middle">Level 3 Bay + IR #4</text>

      <rect x="265" y="206" width="180" height="9" fill="#64748B"/>
      <text x="355" y="198" fill="#F8FAFC" font-size="12" font-weight="bold" text-anchor="middle">Level 2 Bay + IR #3</text>

      <rect x="265" y="264" width="180" height="9" fill="#64748B"/>
      <text x="355" y="256" fill="#F8FAFC" font-size="12" font-weight="bold" text-anchor="middle">Level 1 Bay + IR #2</text>
    </svg>
  </div>
  <div style="flex:1; min-width:260px; background:#181920; border:1px solid #3F3F46; border-radius:10px; padding:18px;">
    <div style="background:#7F1D1D; color:#FFF; padding:10px 14px; border-radius:6px; font-weight:700; margin-bottom:14px;">
      Hybrid Control &amp; Power Cabinet
    </div>
    <ul class="bullet-list" style="margin:0;">
      <li><strong>Industrial PLC:</strong> 24V Master</li>
      <li><strong>Arduino Uno:</strong> 5V Motion Co-Processor</li>
      <li><strong>DRV8825:</strong> Stepper Driver</li>
      <li><strong>16x2 I2C LCD &amp; Active Buzzer:</strong> Telemetry &amp; Alerts</li>
      <li><strong>12V PSU:</strong> Stepper / Hydraulic Rail</li>
      <li><strong>5V PSU:</strong> Logic &amp; Servo Rail</li>
      <li><strong>Protection:</strong> Limit Switch &amp; Opto-Isolators</li>
    </ul>
  </div>
</div>
"""

MDF_SVG = """
<div style="background:#121318; border:1px solid #27272A; border-radius:10px; padding:18px; margin-top:8px;">
  <svg viewBox="0 0 760 280" width="100%" xmlns="http://www.w3.org/2000/svg">
    <rect x="20" y="20" width="220" height="138" rx="4" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>
    <text x="130" y="82" fill="#FFFFFF" font-size="13" font-weight="bold" text-anchor="middle">Base Plate (Qty: 1)</text>
    <text x="130" y="102" fill="#94A3B8" font-size="12" text-anchor="middle">40 cm × 25 cm</text>

    <rect x="265" y="20" width="175" height="118" rx="4" fill="#1E293B" stroke="#94A3B8" stroke-width="2"/>
    <text x="352" y="72" fill="#FFFFFF" font-size="13" font-weight="bold" text-anchor="middle">Tower Walls (Qty: 3)</text>
    <text x="352" y="92" fill="#94A3B8" font-size="12" text-anchor="middle">30 cm × 20 cm</text>

    <rect x="465" y="20" width="125" height="118" rx="4" fill="#1E293B" stroke="#94A3B8" stroke-width="2"/>
    <text x="527" y="72" fill="#FFFFFF" font-size="13" font-weight="bold" text-anchor="middle">Bay Decks (Qty: 2)</text>
    <text x="527" y="92" fill="#94A3B8" font-size="12" text-anchor="middle">20 cm × 20 cm</text>

    <rect x="615" y="20" width="95" height="95" rx="4" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>
    <circle cx="662" cy="67" r="16" fill="#0B0C0E" stroke="#F8FAFC" stroke-width="2"/>
    <text x="662" y="133" fill="#FFFFFF" font-size="12" font-weight="bold" text-anchor="middle">Motor Plate (Qty: 1)</text>
    <text x="662" y="150" fill="#94A3B8" font-size="11" text-anchor="middle">9.5 cm × 9.5 cm</text>

    <rect x="265" y="165" width="175" height="90" rx="4" fill="#334155" stroke="#EF4444" stroke-width="2"/>
    <text x="352" y="204" fill="#FFFFFF" font-size="13" font-weight="bold" text-anchor="middle">Elevator Carriage (Qty: 1)</text>
    <text x="352" y="224" fill="#CBD5E1" font-size="11" text-anchor="middle">10 cm × 20 cm (T8 Nut &amp; Shuttle)</text>

    <rect x="465" y="165" width="275" height="90" rx="4" fill="#18181B" stroke="#3F3F46" stroke-width="1.5"/>
    <text x="602" y="190" fill="#FCA5A5" font-size="13" font-weight="bold" text-anchor="middle">Structural Alignment Notes</text>
    <text x="480" y="213" fill="#E4E4E7" font-size="11.5">• 10×20 cm lift clears 20×20 cm bay edge</text>
    <text x="480" y="234" fill="#E4E4E7" font-size="11.5">• 9.5×9.5 cm plate centers NEMA 17 shaft</text>
  </svg>
</div>
"""

# --- ALL 48 SLIDES ---
SLIDES = [
    {
        "type": "cover",
        "section": "MECHATRONICS & INDUSTRIAL AUTOMATION PRESENTATION",
        "title": "4-Level Automated Smart Parking System",
        "lead": "PLC-Arduino Hybrid Control Architecture with Precision Lead-Screw Vertical Lift, Hydraulic Push-Pull Transfer, and Multi-Zone Sensor Feedback",
        "badges": [
            "4 Vertical Parking Levels",
            "5mm MDF Chassis",
            "NEMA 17 & T8 Lead Screw",
            "Multi-Component Hydraulic Shuttle",
            "5 IR Sensors, Ultrasonic & Audible Alarm"
        ]
    },
    {
        "type": "table",
        "section": "OVERVIEW",
        "title": "Presentation Contents & Engineering Scope",
        "headers": ["Section", "Engineering Domain", "Key Topics Covered"],
        "rows": [
            ["Section 01", "Introduction & System Workflow", "Urban space optimization, 4-level tower layout, and 6-stage operating cycle."],
            ["Section 02", "Mechanical Structure & MDF Cuts", "5mm MDF chassis, exact panel dimensions, T8 lead screw, and shaft coupler."],
            ["Section 03", "Control, Power & Interfaces", "Industrial PLC, Arduino Uno, 16x2 I2C LCD, breadboard, and 12V/5V supplies."],
            ["Section 04", "Actuators & Hydraulic Transfer", "NEMA 17 stepper, DRV8825 driver, hydraulic push-pull system, MG90S, and SG90."],
            ["Section 05", "Sensors, Feedback & Buzzer Alert", "HC-SR04 ultrasonic, 5x IR obstacle sensors, limit switch, and audible buzzer."],
            ["Section 06", "Safety, Human Control & Conclusion", "Electromechanical interlocks, autonomous vs. human boundaries, and summary."]
        ]
    },
    {
        "type": "divider",
        "section": "SECTION 01",
        "title": "Introduction & System Overview",
        "lead": "Addressing urban parking congestion through vertical Automated Storage and Retrieval System (AS/RS) engineering."
    },
    {
        "type": "standard",
        "section": "01 INTRODUCTION",
        "title": "Project Motivation & Core Objectives",
        "lead": "Conventional surface parking facilities waste valuable urban land on wide driving ramps, maneuvering lanes, and manual vehicle positioning. An automated vertical tower eliminates human driving inside the storage structure.",
        "bullets": [
            ("4x Vertical Capacity Multiplication:", "Stacks four independent parking bays vertically above a single ground-level entrance footprint."),
            ("Zero-Emission Indoor Handling:", "Vehicles switch off engines at the entry gate and travel via electric and hydraulic actuation."),
            ("Deterministic Automation:", "Combines industrial PLC safety logic with microcontroller motion precision for repeatable bay alignment."),
            ("Bidirectional Vehicle Transfer:", "Executes both automated storage (push-in) and automated retrieval (pull-out) across all four floors.")
        ]
    },
    {
        "type": "html",
        "section": "01 INTRODUCTION",
        "title": "System Architecture & Tower Elevation",
        "html": TOWER_SVG
    },
    {
        "type": "table",
        "section": "01 INTRODUCTION",
        "title": "End-to-End Storage & Retrieval Workflow",
        "headers": ["Stage", "Operational Event", "Sensor & Actuator Execution"],
        "rows": [
            ["Phase 1", "Entrance Detection", "HC-SR04 Ultrasonic detects arriving vehicle; buzzer chimes; SG90 raises barrier arm."],
            ["Phase 2", "Platform Boarding", "Car drives onto elevator deck; IR Sensor #1 confirms centered position; SG90 closes gate."],
            ["Phase 3", "Vertical Indexing", "PLC checks IR #2–#5 for lowest free level; NEMA 17 rotates T8 lead screw to target floor."],
            ["Phase 4", "Hydraulic Push-In", "Double-acting hydraulic cylinder extends to slide vehicle smoothly into the parking bay."],
            ["Phase 5", "Hydraulic Pull-Out", "On retrieval request, MG90S latches onto chassis and hydraulic cylinder retracts car onto lift."],
            ["Phase 6", "Ground Exit", "Elevator returns to bottom limit switch; SG90 opens exit barrier for driver departure."]
        ]
    },
    {
        "type": "divider",
        "section": "SECTION 02",
        "title": "Mechanical Design & Chassis Geometry",
        "lead": "Structural engineering using 5mm MDF wood sheets, exact cut dimensions, T8 lead screw, and flexible shaft coupler."
    },
    {
        "type": "standard",
        "section": "02 MECHANICAL DESIGN",
        "title": "5mm MDF Wood Sheets — Structural Material",
        "lead": "Medium-Density Fiberboard (5mm thickness) forms the primary load-bearing skeleton, parking decks, motor mount, and elevator platform of the 4-level tower.",
        "bullets": [
            ("What It Is Used For:", "Builds the rigid vertical shaft walls, 4-level storage decks, motor flange, and foundation base plate."),
            ("Why We Used It:", "Combines high compressive rigidity with low deadweight so the NEMA 17 motor lifts smoothly without stalling."),
            ("Vibration Damping:", "Dense wood fibers absorb stepper micro-stepping vibrations better than brittle acrylic sheets.")
        ],
        "footer": "5mm High-Density MDF — 8 Precision-Cut Structural Panels (5mm MDF Structural Sheet Stock)"
    },
    {
        "type": "table",
        "section": "02 MECHANICAL DESIGN",
        "title": "5mm MDF Structural Cut Measurements",
        "headers": ["Quantity", "Dimensions (L × W)", "Component Assignment", "Engineering Function"],
        "rows": [
            ["3 Pieces", "30 cm × 20 cm", "Vertical Tower Walls & Dividers", "Forms the vertical shaft walls supporting the 4 levels and guide tracks."],
            ["2 Pieces", "20 cm × 20 cm", "Square Parking Bay Decks", "Provides flat horizontal storage platforms for parked vehicles."],
            ["1 Piece", "40 cm × 25 cm", "Main Foundation Base Plate", "Wide footprint prevents tipping under off-center hydraulic push/pull loads."],
            ["1 Piece", "10 cm × 20 cm", "Elevator Carriage Platform", "Moving lift deck carrying the vehicle, IR #1, and hydraulic shuttle."],
            ["1 Piece", "9.5 cm × 9.5 cm", "Stepper Top Mounting Plate", "Rigid upper cap securing the NEMA 17 motor and lead screw bearing."]
        ],
        "footer": "Total Panel Count: 8 precision-cut 5mm MDF panels assembled into a rigid vertical tower on a 40 cm × 25 cm base."
    },
    {
        "type": "html",
        "section": "02 MECHANICAL DESIGN",
        "title": "MDF Panel Layout & Dimensional Blueprint",
        "html": MDF_SVG
    },
    {
        "type": "standard",
        "section": "02 MECHANICAL DESIGN",
        "title": "T8 Lead Screw with Brass Nut",
        "lead": "An 8mm diameter trapezoidal stainless-steel lead screw paired with a flanged brass nut drives the 10 cm × 20 cm elevator platform vertically.",
        "bullets": [
            ("What It Is Used For:", "Converts rotary shaft motion from the NEMA 17 stepper motor into linear vertical elevation across Levels 1–4."),
            ("Why We Used It:", "Trapezoidal thread friction provides self-locking holding force, preventing the carriage from dropping if power fails."),
            ("Brass Nut Advantage:", "Low-friction brass-on-steel sliding threads minimize wear and bolt directly to the elevator deck via M3 screws.")
        ],
        "footer": "T8 Trapezoidal Lead Screw & Brass Flange Nut"
    },
    {
        "type": "standard",
        "section": "02 MECHANICAL DESIGN",
        "title": "Flexible Shaft Coupler (5mm to 8mm)",
        "lead": "A helical aluminum flexible shaft coupler joins the 5mm output shaft of the NEMA 17 stepper motor to the 8mm T8 trapezoidal lead screw.",
        "bullets": [
            ("What It Is Used For:", "Clamps onto both shafts via four M4 set screws to transmit rotational lifting torque from the stepper motor to the lead screw."),
            ("Why We Used It:", "Spiral spring-relief cuts absorb minor angular and radial misalignment from the 9.5 cm × 9.5 cm MDF top mounting plate."),
            ("Motor Bearing Protection:", "Prevents shaft binding, wobbling, and premature wear on the NEMA 17 internal bearings during vertical elevator travel.")
        ],
        "footer": "Aluminum Helical Flexible Shaft Coupler"
    },
    {
        "type": "divider",
        "section": "SECTION 03",
        "title": "Control, Power & Interface Electronics",
        "lead": "Detailed analysis of the Industrial PLC, Arduino Uno microcontroller, 16x2 I2C LCD display, breadboard, and dual 12V/5V power supplies."
    },
    {
        "type": "standard",
        "section": "03 CONTROL & POWER",
        "title": "Programmable Logic Controller (PLC) — Master Brain",
        "lead": "An industrial 24V DC PLC acts as the supervisory master controller governing level allocation, safety interlocks, and hydraulic valve switching.",
        "bullets": [
            ("What It Is Used For:", "Monitors bay occupancy (IR #1–#5), selects the lowest empty floor, and energizes the hydraulic push/pull solenoids."),
            ("Why We Used It:", "Provides industrial-grade noise immunity against inductive hydraulic relay spikes and deterministic real-time scan cycles."),
            ("Hardware Interlock Control:", "Guarantees the hydraulic cylinder cannot extend while the vertical elevator stepper is running.")
        ],
        "footer": "24V INDUSTRIAL PLC | DI: IR1-5 | LIMIT | READY • RUN / ERR / I/O STATUS • DO: HYD PUSH/PULL | FLOOR"
    },
    {
        "type": "standard",
        "section": "03 CONTROL & POWER",
        "title": "Arduino Uno R3 Real-Time Motion Co-Processor",
        "lead": "The Arduino Uno (ATmega328P, 16 MHz, 5V logic) serves as the dedicated motion-control and peripheral interface board under PLC supervision.",
        "bullets": [
            ("What It Is Used For:", "Generates high-speed STEP/DIR pulses for the DRV8825 stepper driver, PWM signals for the SG90/MG90S servos, microsecond timing for the HC-SR04 sensor, audible buzzer alerts, and I2C updates for the 16x2 LCD."),
            ("Why We Used It:", "Standard PLCs lack built-in I2C display libraries and microsecond ultrasonic pulse timing; pairing an Arduino Uno keeps motion ramping smooth, modular, and cost-effective."),
            ("PLC Handshake:", "Receives floor target commands via optocouplers and returns an IN_POSITION signal when aligned.")
        ],
        "footer": "Arduino Uno R3 Microcontroller Board (ATmega328P)"
    },
    {
        "type": "table",
        "section": "03 CONTROL & POWER",
        "title": "Arduino Uno I/O Pinout & PLC Handshake Map",
        "headers": ["Arduino Pin(s)", "Connected Component", "Signal Type", "Operational Role"],
        "rows": [
            ["D2, D3", "DRV8825 Stepper Driver", "Digital Out", "STEP pulse train and DIR direction control."],
            ["D4, D5", "HC-SR04 Ultrasonic", "Trigger / Echo", "Measures ground entrance vehicle distance in cm."],
            ["D6, D7", "SG90 & MG90S Servos", "50 Hz PWM", "Controls entry gate arm (D6) and retrieval latch (D7)."],
            ["D8, D13", "Limit Switch & Buzzer", "In / Digital Out", "Ground homing switch (D8) and audible warning buzzer (D13)."],
            ["D9–D11", "PLC Optocoupler Link", "Isolated Digital", "Receives target floor bits and sends IN_POSITION."],
            ["A0–A3, D12", "5x IR Obstacle Sensors", "Digital In", "Reads elevator deck (#1) and Levels 1–4 (#2–#5)."],
            ["A4 (SDA), A5 (SCL)", "16x2 I2C LCD Display", "I2C Serial Bus", "Displays active floor, free slots, and fault codes."]
        ]
    },
    {
        "type": "standard",
        "section": "03 CONTROL & POWER",
        "title": "16x2 I2C LCD Display — Real-Time System Telemetry",
        "lead": "A 16-character by 2-line backlit LCD module fitted with a PCF8574 I2C serial interface acts as the live information screen that tells operators everything happening inside the parking system.",
        "bullets": [
            ("What It Is Used For:", "Broadcasts real-time system status at every stage—including available parking slot counts, exact empty/occupied bay numbers (L1–L4), active elevator floor position, hydraulic push-in/pull-out cycle progress, and instant fault or full-capacity warnings."),
            ("Why We Used It:", "The I2C serial backpack reduces wiring from 12 parallel lines down to just 2 data pins (A4 SDA and A5 SCL), leaving ample Arduino I/O pins for sensors, servos, and stepper control."),
            ("Complete System Visibility:", "Gives drivers and operators immediate confirmation of vehicle entry, floor allocation, and retrieval readiness without needing a connected computer.")
        ],
        "footer": "16x2 I2C Character LCD Display Module (PCF8574)"
    },
    {
        "type": "standard",
        "section": "03 CONTROL & POWER",
        "title": "Solderless Breadboard & Jumper Wires",
        "lead": "An 830-tie-point solderless breadboard paired with male-to-male and male-to-female Dupont jumper wires forms the central 5V signal distribution bus.",
        "bullets": [
            ("What It Is Used For:", "Houses the DRV8825 stepper driver module, 100µF decoupling capacitor, optocoupler isolators, and 5V/GND power rails for all sensors, buzzer, and servos."),
            ("Why We Used It:", "Enables rapid, modular prototyping, clean common-ground star connections, and effortless replacement of drivers or sensors during testing."),
            ("Color-Coded Harnessing:", "Separates 12V motor power lines from 5V logic wires to minimize crosstalk.")
        ],
        "footer": "Solderless Breadboard Bus & Jumper Wires"
    },
    {
        "type": "standard",
        "section": "03 CONTROL & POWER",
        "title": "Dual Power Supply Architecture (12V & 5V Rails)",
        "lead": "Two dedicated DC power rails isolate high-current electromechanical actuators from sensitive 5V digital logic.",
        "bullets": [
            ("What Each Rail Is Used For:", "The 12V DC supply powers the NEMA 17 stepper coils and micro-hydraulic pump; the 5V DC supply powers the Arduino Uno, MG90S/SG90 servos, 5 IR sensors, HC-SR04, buzzer, and I2C LCD."),
            ("Why We Used Dual Supplies:", "High inductive current surges from stepper coils and hydraulic pumps cause voltage dips that would otherwise reset the Arduino Uno."),
            ("Mandatory Common Ground:", "Both negative terminals (12V GND and 5V GND) connect together so all PWM and STEP signals share an exact 0V reference.")
        ],
        "footer": "Isolated 12V & 5V Power Rails (+12V VMOT | COMMON GND | +5V VCC)"
    },
    {
        "type": "divider",
        "section": "SECTION 04",
        "title": "Actuators & Hydraulic Transfer System",
        "lead": "Complete breakdown of the NEMA 17 stepper drive, DRV8825 driver, MG90S/SG90 servos, and every hydraulic pump, valve, cylinder, hose, and relay component."
    },
    {
        "type": "standard",
        "section": "04 ACTUATORS",
        "title": "NEMA 17 Stepper Motor (17HS4401)",
        "lead": "The 17HS4401 is a bipolar 2-phase hybrid stepper motor mounted on the 9.5 cm × 9.5 cm MDF top plate to drive the vertical lift.",
        "bullets": [
            ("What It Is Used For:", "Rotates the T8 lead screw in exact 1.8° step increments to align the elevator carriage flush with Levels 1, 2, 3, and 4."),
            ("Why We Used It:", "Generates 40 N·cm (0.4 N·m) of holding torque at 1.7A, effortlessly lifting the carriage, hydraulic shuttle, and vehicle payload."),
            ("Magnetic Holding Lock:", "Holds rotor position rigidly during horizontal hydraulic transfers so the lift deck never sags.")
        ],
        "footer": "NEMA 17 Bipolar Stepper Motor (17HS4401)"
    },
    {
        "type": "standard",
        "section": "04 ACTUATORS",
        "title": "DRV8825 Stepper Motor Driver Module",
        "lead": "The DRV8825 is a high-current microstepping bipolar driver bridging the 5V Arduino control signals and the 12V NEMA 17 windings.",
        "bullets": [
            ("What It Is Used For:", "Translates STEP and DIR digital pulses from the Arduino Uno into regulated PWM coil currents up to 2.2A per phase."),
            ("Why We Used It:", "Supports up to 1/32 microstepping (configured at 1/8 for smooth torque), eliminating mechanical vibration on the 5mm MDF structure."),
            ("Thermal & Current Safety:", "Onboard trimmer potentiometer sets Vref (~0.75V) to prevent motor overheating, assisted by an aluminum heatsink.")
        ],
        "footer": "DRV8825 Stepper Motor Driver Module"
    },
    {
        "type": "table",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Hydraulic Push-Pull System — Circuit Overview",
        "headers": ["Hydraulic Stage", "Installed Components", "Functional Role in Vehicle Transfer"],
        "rows": [
            ["1. Electrical Switching", "2-Channel Opto-Relay Module", "Isolates logic signals and switches 12V/24V power to pump and valves."],
            ["2. Pressure Generation", "Hydraulic Gear Pump & 12V Mini Pump", "Draws fluid from reservoir and pressurizes the supply manifold."],
            ["3. Flow Direction Control", "5/2 Solenoid Valve & Manual Lever Valve", "Routes fluid to Extend Port (push car in) or Retract Port (pull car out)."],
            ["4. Fluid Transmission", "Braided Flexible Hydraulic Hose", "Carries pressurized fluid safely up the moving vertical elevator shaft."],
            ["5. Linear Actuation", "Double-Acting Tie-Rod & Round Cylinders", "Converts fluid pressure into smooth bidirectional shuttle strokes."]
        ]
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Double-Acting Tie-Rod Hydraulic Cylinder",
        "lead": "A heavy-duty double-acting tie-rod cylinder with dual fluid ports and steel tie-rod end caps drives the main shuttle platform.",
        "bullets": [
            ("What It Is Used For:", "Pressurizing the rear port extends the piston rod to push the car into a parking bay; pressurizing the front rod-end port retracts the piston to pull the car back onto the elevator."),
            ("Why We Used It:", "Four external steel tie-rods prevent barrel expansion under pressure, while flange/clevis mounts bolt rigidly to the 5mm MDF carriage."),
            ("True Bidirectional Force:", "Unlike single-acting spring cylinders, hydraulic pressure powers both extension and retraction strokes equally.")
        ],
        "footer": "Double-Acting Tie-Rod Cylinder (Push & Pull)"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Compact Aluminum Profile Double-Acting Cylinder",
        "lead": "An extruded aluminum profile double-acting linear actuator provides low-profile guided stroke alignment on the 10 cm × 20 cm elevator deck.",
        "bullets": [
            ("What It Is Used For:", "Guides the linear shuttle tray smoothly along the elevator deck without piston rod rotation during horizontal transfers."),
            ("Why We Used It:", "Lightweight anodized aluminum body reduces moving elevator mass, protecting the NEMA 17 stepper motor from overload."),
            ("Threaded Rod End:", "Allows direct mechanical attachment to the MG90S retrieval latch assembly.")
        ],
        "footer": "Aluminum Profile Double-Acting Cylinder"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Round-Body Mini Double-Acting Cylinder (MAL Series)",
        "lead": "A compact stainless-steel round-body double-acting cylinder (MAL 16×25) with threaded nose and rear mounting collars.",
        "bullets": [
            ("What It Is Used For:", "Actuates secondary locking pins or compact shuttle stroke positioning within tight bay clearances."),
            ("Why We Used It:", "Front hex jam-nut mounting installs cleanly through a single drilled hole in the 5mm MDF panel without bulky brackets."),
            ("Corrosion-Resistant Barrel:", "Smooth stainless steel tube ensures low-friction seal travel over thousands of cycles.")
        ],
        "footer": "Round-Body Mini Cylinder (MAL Series — MAL 16×25)"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Positive-Displacement Hydraulic Gear Pump",
        "lead": "A precision-machined aluminum external gear pump mounted on the stationary 40 cm × 25 cm foundation base plate.",
        "bullets": [
            ("What It Is Used For:", "Converts rotary motor shaft power into steady, pressurized hydraulic fluid flow to drive the push-pull cylinders."),
            ("Why We Used It:", "Positive-displacement meshing gears deliver consistent pressure and smooth linear cylinder velocity independent of vehicle weight variations."),
            ("Base-Mounted Weight Relief:", "Keeping the pump at the tower base avoids adding heavy motor weight onto the vertical elevator lift.")
        ],
        "footer": "Aluminum Hydraulic External Gear Pump"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "12V DC Micro Fluid / Pressure Pump (VN-C1)",
        "lead": "A compact 12V DC (10W) diaphragm pump equipped with a steel base bracket and dual inlet/outlet barbed ports.",
        "bullets": [
            ("What It Is Used For:", "Provides low-pressure fluid circulation and priming for the lightweight prototype actuator circuit directly from the 12V power rail."),
            ("Why We Used It:", "Operates directly on 12V DC with low current draw (<1A), making it safe to switch via the 2-channel relay module without overloading the PSU."),
            ("Self-Priming Operation:", "Quickly builds working pressure up to 80 kPa (15 L/min flow, -80 kPa vacuum rating) for rapid benchtop testing and demonstration cycles.")
        ],
        "footer": "12V DC Micro Diaphragm Pump (Model: VN-C1 | 12V | 10W | 15L/min)"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "12V DC 5/2 Solenoid Directional Control Valve",
        "lead": "An electrically actuated 5-port, 2-position solenoid spool valve (4V110-06, 12V DC coil) that reverses fluid flow automatically.",
        "bullets": [
            ("What It Is Used For:", "Directs pressurized fluid to Port A (cylinder extends to push car in) when de-energized, and switches flow to Port B (cylinder retracts to pull car out) when energized by the PLC/relay."),
            ("Why We Used It:", "Enables 100% automated, hands-free reversal of cylinder direction without stopping or reversing the pump motor."),
            ("Manual Override Button:", "Built-in top test button allows technicians to jog the cylinder manually during calibration.")
        ],
        "footer": "12V DC 5/2 Solenoid Directional Valve (4V110-06 | DC12V 2.5W)"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Manual Lever Directional Control Valve (4WMM6)",
        "lead": "An industrial Rexroth-style 4/3 hand-lever directional spool valve installed as a manual maintenance and emergency override control.",
        "bullets": [
            ("What It Is Used For:", "Allows a human technician to manually extend, hold (center-locked), or retract the hydraulic shuttle during maintenance, air bleeding, or power outages."),
            ("Why We Used It:", "Provides a physical, zero-electricity safety override to retrieve a stranded vehicle if the PLC or solenoid coil loses power."),
            ("Positive Center Detent:", "Locks fluid ports in the neutral center position to prevent accidental shuttle drift.")
        ],
        "footer": "Manual Lever Directional Spool Valve (4WMM6)"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC SYSTEM",
        "title": "Steel-Braided Flexible Hydraulic Hose",
        "lead": "High-pressure synthetic rubber tubing reinforced with a woven wire braid and crimped swivel hex fittings.",
        "bullets": [
            ("What It Is Used For:", "Connects the stationary base pump and directional valve assembly to the moving double-acting cylinder mounted on the vertical elevator carriage."),
            ("Why We Used It:", "Unlike rigid metal pipes, flexible braided hose bends smoothly as the elevator travels between Ground and Level 4 without kinking or bursting under pressure."),
            ("Leak-Free Swivel Couplings:", "Crimped metal hex fittings ensure tight, drip-free seals over the 5mm MDF structure.")
        ],
        "footer": "Braided Flexible Hydraulic Hose & Fittings"
    },
    {
        "type": "standard",
        "section": "04 HYDRAULIC CONTROL INTERFACE",
        "title": "2-Channel Opto-Isolated Relay Module (HL-52S)",
        "lead": "A dual-channel 5V electromechanical relay board (Songle SRD-05VDC-SL-C, rated 10A) with built-in optocoupler isolation.",
        "bullets": [
            ("What It Is Used For:", "Channel 1 switches power to the hydraulic pump motor; Channel 2 energizes the 12V solenoid directional valve to toggle between Push-In and Pull-Out modes."),
            ("Why We Used It:", "Arduino and PLC logic pins cannot drive inductive pump and solenoid coils directly; the relay module provides galvanic opto-isolation and 10A screw-terminal switching."),
            ("Status LEDs:", "Onboard red/green indicator LEDs show real-time pump and valve activation states.")
        ],
        "footer": "2-Channel Opto-Isolated Relay Module (HL-52S V1.0 | Songle SRD-05VDC-SL-C)"
    },
    {
        "type": "standard",
        "section": "04 ACTUATORS",
        "title": "MG90S Metal Gear Servo — Retrieval Latch",
        "lead": "The MG90S micro servo features internal metal gears and mounts at the tip of the hydraulic shuttle arm.",
        "bullets": [
            ("What It Is Used For:", "Actuates a mechanical hook/latch downward to grip the vehicle chassis before the hydraulic cylinder retracts to pull the car out."),
            ("Why We Used It:", "Delivers higher stall torque (~2.2 kg·cm at 5V) and rugged metal gear teeth that withstand tensile pulling loads without stripping."),
            ("Clean Release:", "Rotates upward to disengage the vehicle once it rests centered over IR Sensor #1 on the elevator deck.")
        ],
        "footer": "MG90S Metal Gear Micro Servo Motor"
    },
    {
        "type": "standard",
        "section": "04 ACTUATORS",
        "title": "SG90 Micro Servo — Entrance Barrier Gate",
        "lead": "The lightweight SG90 9-gram micro servo operates the ground-level entrance and exit traffic barrier arm.",
        "bullets": [
            ("What It Is Used For:", "Sweeps 90 degrees to open the entrance gate when the ultrasonic sensor detects an arriving car, and closes the gate once loaded."),
            ("Why We Used It:", "Lifting a lightweight barrier arm requires minimal torque, making the low-cost, low-current SG90 ideal for access gating."),
            ("Shaft Safety Interlock:", "Keeps the ground entrance physically blocked whenever the elevator carriage is elevated on upper levels.")
        ],
        "footer": "SG90 9g Micro Servo Motor"
    },
    {
        "type": "table",
        "section": "04 ACTUATORS",
        "title": "Complete Actuator & Hydraulic Summary",
        "headers": ["Component", "Rating", "Functional Role", "Engineering Justification"],
        "rows": [
            ["NEMA 17 & DRV8825", "12V DC", "Vertical Lift (Z-Axis)", "High holding torque and smooth microstep floor indexing."],
            ["Hydraulic Cylinders", "Double-Acting", "Horizontal Shuttle (X-Axis)", "Bidirectional push-in and pull-out transfer across all 4 levels."],
            ["Gear & 12V Pumps", "12V / Pressurized", "Fluid Power Source", "Steady pressure generation mounted on the stationary base."],
            ["Solenoid & Lever Valves", "5/2 & 4/3 Spool", "Flow Direction & Override", "Automated push/pull reversal plus manual maintenance control."],
            ["2-Ch Relay & Servos", "5V / 10A", "Switching, Latch & Gate", "Isolated pump/valve switching, metal-gear hook, and entry arm."]
        ]
    },
    {
        "type": "divider",
        "section": "SECTION 05",
        "title": "Sensors, Feedback & Audible Alert",
        "lead": "Detailed breakdown of the HC-SR04 ultrasonic sensor, 5x IR obstacle sensors, mechanical limit switch, and active buzzer."
    },
    {
        "type": "standard",
        "section": "05 SENSORS",
        "title": "HC-SR04 Ultrasonic Distance Sensor",
        "lead": "Mounted at the ground-floor entrance lane, the HC-SR04 acoustic sonar sensor measures vehicle distance via 40 kHz sound waves.",
        "bullets": [
            ("What It Is Used For:", "Detects approaching vehicles at the entry gate (triggering the SG90 barrier to open) and confirms vehicle departure during exit."),
            ("Why We Used It:", "Ultrasonic time-of-flight ranging works reliably regardless of car paint color, dark surfaces, or ambient sunlight glare."),
            ("Zone Filtering:", "Triggers entry only within a calibrated 5–15 cm detection window, ignoring distant ambient movement.")
        ],
        "footer": "HC-SR04 Ultrasonic Distance Sensor"
    },
    {
        "type": "standard",
        "section": "05 SENSORS",
        "title": "5x Infrared (IR) Obstacle Avoidance Sensors",
        "lead": "Five active IR emitter-receiver modules provide binary occupancy verification across the elevator carriage and all four parking bays.",
        "bullets": [
            ("What They Are Used For:", "IR #1 sits on the elevator platform to confirm the car is fully aboard before lifting; IR #2, #3, #4, and #5 sit inside Levels 1–4 to detect empty vs. occupied slots."),
            ("Why We Used 5 Sensors:", "Gives the PLC exact bay-by-bay occupancy awareness, preventing collisions from pushing into an occupied level."),
            ("Adjustable Sensitivity:", "Onboard potentiometers tune detection range (2–10 cm) to avoid false reflections from opposite MDF walls.")
        ],
        "footer": "IR Obstacle Avoidance Sensor (Qty: 5)"
    },
    {
        "type": "table",
        "section": "05 SENSORS",
        "title": "5x IR Sensor Zone Assignment & Decision Logic",
        "headers": ["Sensor ID", "Mounting Location", "Active State (LOW)", "Controller Action"],
        "rows": [
            ["IR Sensor #1", "Elevator Deck (10×20 cm)", "Vehicle centered on lift", "Closes SG90 entry gate and enables Z-axis lift."],
            ["IR Sensor #2", "Level 1 Parking Bay", "Level 1 is occupied", "Marks Bay 1 full; skips to Level 2 if vacant."],
            ["IR Sensor #3", "Level 2 Parking Bay", "Level 2 is occupied", "Marks Bay 2 full; routes incoming car to Level 3."],
            ["IR Sensor #4", "Level 3 Parking Bay", "Level 3 is occupied", "Marks Bay 3 full; routes incoming car to Level 4."],
            ["IR Sensor #5", "Level 4 Parking Bay", "Level 4 is occupied", "Displays PARKING FULL & sounds buzzer when all 4 active."]
        ]
    },
    {
        "type": "standard",
        "section": "05 SENSORS",
        "title": "Mechanical Limit Switch — Homing & Over-Travel",
        "lead": "A micro-roller lever limit switch is mounted at the bottom base of the elevator tower to define the ground-level zero datum.",
        "bullets": [
            ("What It Is Used For:", "Detects physical contact when the elevator platform reaches the bottom ground station (Z = 0mm) during startup homing and car unloading."),
            ("Why We Used It:", "Stepper motors run open-loop and lose step position after power cycles; physical homing guarantees exact floor alignment every time."),
            ("Hard Crash Stop:", "Immediately halts downward motor pulses if over-travel occurs, protecting the MDF base plate.")
        ],
        "footer": "Micro Lever Limit Switch (Homing & Stop)"
    },
    {
        "type": "standard",
        "section": "05 FEEDBACK & ALERT",
        "title": "Active Piezo Buzzer — Audible Status & Fault Alert",
        "lead": "A 5V active piezoelectric buzzer driven by Arduino digital output provides immediate acoustic feedback for drivers and operators.",
        "bullets": [
            ("What It Is Used For:", "Emits a short confirmation chime when the entry gate opens, a periodic warning beep while the elevator or hydraulic shuttle is moving, and a continuous alarm if all 4 levels are full or a safety interlock trips."),
            ("Why We Used It:", "Active buzzers include an internal oscillator, requiring only a single 5V HIGH signal without consuming Arduino timer interrupts needed for stepper pulses."),
            ("Human-Machine Clarity:", "Alerts nearby users to stand clear of moving mechanical parts during automated transfers.")
        ],
        "footer": "5V Active Piezo Buzzer Module"
    },
    {
        "type": "divider",
        "section": "SECTION 06",
        "title": "System Safety & Human Control Boundaries",
        "lead": "Electromechanical interlocks, electrical protection, and defining when the system operates autonomously versus when human control is required."
    },
    {
        "type": "standard",
        "section": "06 SAFETY",
        "title": "Mechanical & Motion Safety Interlocks",
        "lead": "Because vertical lifting and horizontal hydraulic transfer intersect across four levels, hardware and PLC software interlocks prevent structural collisions.",
        "bullets": [
            ("Lift-Shuttle Mutual Exclusion:", "PLC ladder logic blocks stepper movement unless the hydraulic cylinder is confirmed fully retracted."),
            ("Ground Shaft Gate Lockout:", "The SG90 barrier remains locked down whenever the elevator carriage is above the bottom limit switch, preventing vehicles from entering an open shaft."),
            ("Bay Occupancy Verification:", "Hydraulic push-in is inhibited if the target floor's IR sensor already reports an occupied bay."),
            ("Self-Locking Lead Screw & Center-Locked Manual Valve:", "Trapezoidal T8 thread pitch holds the carriage static during power loss, while the manual lever valve allows safe hydraulic pressure relief.")
        ]
    },
    {
        "type": "table",
        "section": "06 SAFETY",
        "title": "Electrical Protection & Voltage Isolation",
        "headers": ["Protection Device", "Circuit Location", "Electrical Fault Prevented"],
        "rows": [
            ["2-Channel Opto-Relay", "Between 5V logic & 12V pump/valve", "Galvanic opto-isolation blocks inductive pump/solenoid surges from resetting Arduino."],
            ["PC817 Optocouplers", "Between 24V PLC & 5V Arduino", "Prevents 24V industrial signals from destroying 5V microcontroller pins."],
            ["100µF Electrolytic Capacitor", "Across DRV8825 VMOT & GND", "Absorbs LC voltage spikes when switching on the 12V stepper power supply."],
            ["1N4007 Flyback Diodes", "Across hydraulic solenoid coils", "Clamps reverse inductive EMF surges when hydraulic valves de-energize."]
        ]
    },
    {
        "type": "standard",
        "section": "06 HUMAN CONTROL",
        "title": "When No Human Control Is Needed (Autonomous Mode)",
        "lead": "During normal daily parking and retrieval cycles, the PLC-Arduino system runs 100% autonomously without human intervention:",
        "bullets": [
            ("Arrival Sensing & Gate Control:", "HC-SR04 detects the vehicle and triggers the SG90 servo to open and close the barrier automatically."),
            ("Dynamic Level Allocation:", "The PLC scans IR Sensors #2–#5 and automatically selects the lowest available floor (Levels 1–4)."),
            ("Precision Lifting & Hydraulic Transfer:", "The Arduino drives the NEMA 17 lift to the exact step count, and the relay-switched hydraulic pump and 5/2 solenoid valve execute the push-in or MG90S-latched pull-out cycle."),
            ("Status Broadcasting:", "The 16x2 I2C LCD and active buzzer report vacant bay counts and active floor motion continuously in real time.")
        ]
    },
    {
        "type": "standard",
        "section": "06 HUMAN CONTROL",
        "title": "When Human Control & Intervention Are Required",
        "lead": "Human operator supervision is strictly reserved for system initialization, user retrieval selection, manual hydraulic override, and maintenance:",
        "bullets": [
            ("System Startup & Homing Verification:", "An operator energizes the main 24V/12V/5V supplies and verifies the elevator homes cleanly against the bottom limit switch."),
            ("Retrieval Bay Request:", "The driver or attendant inputs the stored bay number (Level 1–4) via pushbuttons/HMI to initiate vehicle extraction."),
            ("Manual Lever Valve Override & E-Stop Reset:", "During power outages, hydraulic air bleeding, or mechanical jams, a technician uses the manual lever valve (4WMM6) to safely retract the shuttle and resets the E-Stop."),
            ("Scheduled Maintenance:", "Periodic inspection of hydraulic fluid levels, braided hose fittings, T8 lead screw lubrication, and M3/M4 set screws.")
        ]
    },
    {
        "type": "standard",
        "section": "CONCLUSION",
        "title": "Key Engineering Takeaways & Scalability",
        "bullets": [
            ("Hybrid Control Synergy:", "Combining an industrial PLC with an Arduino Uno pairs deterministic 24V safety switching with precise 5V stepper pulse control and I2C telemetry."),
            ("Complete Hydraulic Shuttle Architecture:", "Integrating the gear/12V pump, 5/2 solenoid valve, manual override lever valve, braided flexible hose, 2-channel relay, and double-acting cylinders delivers reliable bidirectional transfer across all 4 levels."),
            ("Precision Structural Engineering:", "Using 8 exact-cut 5mm MDF panels (from the 40×25 cm base to the 10×20 cm elevator deck) and a helical flexible coupler ensures smooth vertical motion."),
            ("Scalable Architecture:", "The same PLC-Arduino framework can expand vertically to 8+ floors simply by extending the lead screw and adding bay IR sensors.")
        ]
    },
    {
        "type": "cover",
        "section": "CONCLUSION",
        "title": "Safe, Space-Efficient Vertical Automation",
        "lead": "By integrating PLC safety interlocks, Arduino Uno motion control, a 5mm MDF precision structure, multi-zone ultrasonic/IR sensing, and a complete bidirectional hydraulic shuttle system, this 4-level AS/RS prototype demonstrates a complete, reliable smart parking solution.",
        "badges": [
            "Thank You",
            "4-Level Automated Smart Parking System Presentation"
        ]
    }
]

# --- SESSION STATE ---
if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("### 🅿️ Smart Parking (48 Slides)")
    st.caption("4-Level AS/RS Engineering Presentation")
    st.divider()

    slide_titles = [f"{i+1:02d}. {s['title']}" for i, s in enumerate(SLIDES)]
    selected_title = st.selectbox(
        "Jump to Slide",
        options=slide_titles,
        index=st.session_state.slide_idx
    )
    new_idx = slide_titles.index(selected_title)
    if new_idx != st.session_state.slide_idx:
        st.session_state.slide_idx = new_idx
        st.rerun()

    st.divider()
    st.markdown("**Quick Section Jump**")
    sections = {
        "Cover & Contents": 0,
        "01 · Introduction & Workflow": 2,
        "02 · Mechanical & 5mm MDF": 6,
        "03 · PLC, Arduino & Power": 12,
        "04 · Actuators & Hydraulics": 19,
        "05 · Sensors & Buzzer Alert": 35,
        "06 · Safety, Control & Conclusion": 41
    }
    for label, target in sections.items():
        if st.button(label, use_container_width=True):
            st.session_state.slide_idx = target
            st.rerun()

# --- RENDER ACTIVE SLIDE ---
idx = st.session_state.slide_idx
slide = SLIDES[idx]

if slide["type"] == "cover":
    badges_html = "".join(f'<span class="badge">{b}</span>' for b in slide["badges"])
    st.markdown(f"""
    <div class="section-divider">
        <div class="sec-tag">{slide['section']}</div>
        <div class="divider-title">{slide['title']}</div>
        <div class="slide-lead">{slide['lead']}</div>
        <div class="badge-row">{badges_html}</div>
    </div>
    """, unsafe_allow_html=True)

elif slide["type"] == "divider":
    st.markdown(f"""
    <div class="section-divider">
        <div class="sec-tag">{slide['section']}</div>
        <div class="divider-title">{slide['title']}</div>
        <p style="font-size:1.25rem; color:#D4D4D8; max-width:820px; line-height:1.6;">{slide['lead']}</p>
    </div>
    """, unsafe_allow_html=True)

elif slide["type"] == "standard":
    bullets_html = "".join(
        f"<li><strong>{head}</strong> {body}</li>" for head, body in slide["bullets"]
    )
    lead_html = f'<div class="slide-lead">{slide["lead"]}</div>' if "lead" in slide else ""
    footer_html = f'<div class="footer-note">{slide["footer"]}</div>' if "footer" in slide else ""
    st.markdown(f"""
    <div class="slide-container">
        <div class="sec-tag">{slide['section']}</div>
        <div class="slide-title">{slide['title']}</div>
        {lead_html}
        <ul class="bullet-list">{bullets_html}</ul>
        {footer_html}
    </div>
    """, unsafe_allow_html=True)

elif slide["type"] == "table":
    th_html = "".join(f"<th>{h}</th>" for h in slide["headers"])
    tr_html = ""
    for row in slide["rows"]:
        tds = "".join(f"<td>{cell}</td>" for cell in row)
        tr_html += f"<tr>{tds}</tr>"
    footer_html = f'<div class="footer-note">{slide["footer"]}</div>' if "footer" in slide else ""

    st.markdown(f"""
    <div class="slide-container">
        <div class="sec-tag">{slide['section']}</div>
        <div class="slide-title">{slide['title']}</div>
        <table class="custom-table">
            <thead><tr>{th_html}</tr></thead>
            <tbody>{tr_html}</tbody>
        </table>
        {footer_html}
    </div>
    """, unsafe_allow_html=True)

elif slide["type"] == "html":
    st.markdown(f"""
    <div class="slide-container">
        <div class="sec-tag">{slide['section']}</div>
        <div class="slide-title">{slide['title']}</div>
        {slide['html']}
    </div>
    """, unsafe_allow_html=True)

# --- BOTTOM NAVIGATION BAR ---
st.write("")
col1, col2, col3 = st.columns([1, 5, 1])

with col1:
    if st.button("⬅ Previous", disabled=(idx == 0), use_container_width=True):
        st.session_state.slide_idx -= 1
        st.rerun()

with col2:
    progress = (idx + 1) / len(SLIDES)
    st.progress(progress, text=f"Slide {idx + 1} of {len(SLIDES)} — {slide['title']}")

with col3:
    if st.button("Next ➡", disabled=(idx == len(SLIDES) - 1), use_container_width=True):
        st.session_state.slide_idx += 1
        st.rerun()
