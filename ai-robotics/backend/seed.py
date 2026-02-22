"""
RoboCore AI — Database Seeder
Run: python seed.py (from the backend/ directory)
Seeds all categories, parts, build steps, and AI components.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from app import create_app
from models import db, Category, Part, BuildStep, AIComponent, ContactMessage, NewsletterSub

app = create_app()


# ── Seed Data ───────────────────────────────────────────────────────────────

CATEGORIES = [
    {"slug": "motors",      "name": "Motors & Actuators",  "icon": "⚙️",  "color": "blue",   "description": "DC motors, servo motors, stepper motors, and pneumatic actuators for all motion needs."},
    {"slug": "sensors",     "name": "Sensors",              "icon": "📡",  "color": "cyan",   "description": "Vision, ultrasonic, IMU, Lidar, and environmental sensors."},
    {"slug": "controllers", "name": "Microcontrollers",     "icon": "🖥️",  "color": "purple", "description": "Arduino, Raspberry Pi, ESP32, and STM32 boards for control and computation."},
    {"slug": "power",       "name": "Power Systems",        "icon": "🔋",  "color": "orange", "description": "Batteries, BMS, regulators, and power distribution systems."},
    {"slug": "ai",          "name": "AI Processing",        "icon": "🧠",  "color": "cyan",   "description": "Jetson, Coral TPU, Movidius, and other AI inference accelerators."},
    {"slug": "chassis",     "name": "Chassis & Frame",      "icon": "🦾",  "color": "blue",   "description": "Aluminum extrusions, carbon fiber frames, and 3D-printable structures."},
    {"slug": "comm",        "name": "Communication",        "icon": "📶",  "color": "purple", "description": "Wi-Fi, Bluetooth, Zigbee, LoRa, and ROS networking modules."},
    {"slug": "vision",      "name": "Vision Systems",       "icon": "👁️",  "color": "orange", "description": "RGB cameras, depth cameras, thermal imagers, and stereo rigs."},
]

PARTS = [
    # ── Motors ────────────────────────────────────────────────────────────
    {
        "name": "Dynamixel XM430-W350 Smart Servo",
        "category": "motors",
        "description": "Smart servo motor with position, velocity, current, and temperature feedback. Features built-in PID control and daisy-chain RS-485 networking — the backbone of robotic arms and humanoids.",
        "emoji": "⚙️",
        "featured": True,
        "price_range": "$250–$285",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Stall Torque", "value": "4.1 Nm @ 12V"},
            {"label": "Protocol",     "value": "RS-485 / TTL"},
            {"label": "Resolution",   "value": "4096 steps/rev"},
            {"label": "Feedback",     "value": "Position, Velocity, Load, Temp"},
            {"label": "Voltage",      "value": "10.0 – 14.8 V"},
        ],
        "tags": ["Servo", "PID Control", "RS-485 Bus", "Smart Actuator"],
    },
    {
        "name": "Pololu DC Motor 6V 150 RPM",
        "category": "motors",
        "description": "Compact yet powerful brushed DC motor with integrated metal gearbox. Ideal for differential drive mobile robots, conveyor mechanisms, and turntables.",
        "emoji": "⚙️",
        "featured": False,
        "price_range": "$15–$25",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Voltage",      "value": "6 V nominal"},
            {"label": "No-load RPM",  "value": "150 RPM"},
            {"label": "Stall Torque", "value": "0.21 Nm"},
            {"label": "Gear Ratio",   "value": "30:1 metal gearbox"},
        ],
        "tags": ["DC Motor", "Gearbox", "Mobile Robot"],
    },
    {
        "name": "NEMA 17 Stepper Motor (1.8°)",
        "category": "motors",
        "description": "Industry-standard bipolar stepper motor widely used in 3D printers, CNC machines, and precision positioning systems. Delivers fine control with 200 steps per revolution.",
        "emoji": "⚙️",
        "featured": False,
        "price_range": "$10–$20",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Steps/Rev",     "value": "200 (1.8°/step)"},
            {"label": "Holding Torque","value": "0.59 Nm"},
            {"label": "Current",       "value": "2.0 A/phase"},
            {"label": "Voltage",       "value": "12–24 V"},
        ],
        "tags": ["Stepper", "Precision", "CNC", "3D Printer"],
    },
    {
        "name": "Hitec HS-485HB Servo",
        "category": "motors",
        "description": "High-torque analog servo motor perfect for mid-range robot arm joints and pan-tilt camera mounts. Robust Karbonite gears resist wear.",
        "emoji": "⚙️",
        "featured": False,
        "price_range": "$18–$28",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Torque",    "value": "0.48 Nm @ 4.8V"},
            {"label": "Speed",     "value": "0.22 sec/60°"},
            {"label": "Pulse",     "value": "1500 µs (neutral)"},
            {"label": "Gear Type", "value": "Karbonite"},
        ],
        "tags": ["Servo", "Analog", "Pan-Tilt", "Robot Arm"],
    },
    {
        "name": "Cytron MDD10A Dual DC Motor Driver",
        "category": "motors",
        "description": "Dual-channel 10A motor driver supporting both PWM and RC signal inputs. Built-in protection against reverse polarity, over-temperature, and over-current.",
        "emoji": "⚙️",
        "featured": False,
        "price_range": "$22–$30",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Channels",   "value": "2 x DC Motor"},
            {"label": "Current",    "value": "10A continuous per channel"},
            {"label": "Voltage",    "value": "5–30 V"},
            {"label": "Interface",  "value": "PWM / RC / Analog"},
        ],
        "tags": ["Motor Driver", "PWM", "Dual Channel"],
    },

    # ── Sensors ───────────────────────────────────────────────────────────
    {
        "name": "RPLidar A1 — 360° Laser Scanner",
        "category": "sensors",
        "description": "360-degree omnidirectional laser scanner with 8,000 samples/second. Perfect for SLAM (Simultaneous Localization and Mapping) and autonomous obstacle avoidance in mobile robots.",
        "emoji": "📡",
        "featured": True,
        "price_range": "$99–$115",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Range",        "value": "0.15 – 12 m"},
            {"label": "Sample Rate",  "value": "8,000 samples/sec"},
            {"label": "Scan Rate",    "value": "1–10 Hz"},
            {"label": "Angle Res",    "value": "< 1°"},
            {"label": "Interface",    "value": "UART / USB"},
        ],
        "tags": ["SLAM", "12m Range", "Mapping", "Obstacle Avoidance"],
    },
    {
        "name": "Intel RealSense D435i Depth Camera",
        "category": "sensors",
        "description": "Stereo depth camera with integrated IMU delivering 30fps depth stream up to 10m. Ideal for 3D mapping, gesture recognition, and indoor autonomous navigation.",
        "emoji": "📡",
        "featured": False,
        "price_range": "$190–$220",
        "difficulty": "Advanced",
        "specs": [
            {"label": "Depth Range",    "value": "0.1 – 10 m"},
            {"label": "Depth FPS",      "value": "30 fps @ 1280×720"},
            {"label": "RGB",            "value": "1920×1080 @ 30fps"},
            {"label": "IMU",            "value": "Gyroscope + Accelerometer"},
            {"label": "Interface",      "value": "USB 3.1 Type-C"},
        ],
        "tags": ["Depth Camera", "SLAM", "3D Mapping", "IMU"],
    },
    {
        "name": "MPU-6050 6-Axis IMU",
        "category": "sensors",
        "description": "Classic 6-axis inertial measurement unit combining a 3-axis gyroscope with a 3-axis accelerometer. Used for balance, orientation estimation, and motion-based control.",
        "emoji": "📡",
        "featured": False,
        "price_range": "$1–$5",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Gyroscope",      "value": "±250/500/1000/2000 °/s"},
            {"label": "Accelerometer",  "value": "±2/4/8/16 g"},
            {"label": "Interface",      "value": "I²C / SPI"},
            {"label": "Logic Level",    "value": "3.3–5 V"},
        ],
        "tags": ["IMU", "Gyroscope", "Balance", "I2C"],
    },
    {
        "name": "HC-SR04 Ultrasonic Distance Sensor",
        "category": "sensors",
        "description": "Low-cost ultrasonic sensor measuring distances 2cm to 400cm with ±3mm accuracy. A staple for beginners building obstacle-avoiding robots.",
        "emoji": "📡",
        "featured": False,
        "price_range": "$1–$4",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Range",          "value": "2 – 400 cm"},
            {"label": "Accuracy",       "value": "±3 mm"},
            {"label": "Trigger Pulse",  "value": "10 µs"},
            {"label": "Frequency",      "value": "40 kHz"},
        ],
        "tags": ["Ultrasonic", "Distance", "Obstacle Avoidance", "Beginner"],
    },
    {
        "name": "BNO055 Absolute Orientation IMU",
        "category": "sensors",
        "description": "9-axis absolute orientation sensor fusing accelerometer, gyroscope, and magnetometer on-chip. Outputs Euler angles, quaternions, and linear/gravity acceleration.",
        "emoji": "📡",
        "featured": False,
        "price_range": "$8–$15",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Axes",          "value": "9-DoF (Accel + Gyro + Mag)"},
            {"label": "Fusion",        "value": "On-chip Kalman filter"},
            {"label": "Output",        "value": "Euler / Quaternion / Linear Accel"},
            {"label": "Interface",     "value": "I²C / UART"},
        ],
        "tags": ["IMU", "9-DOF", "Fusion", "Orientation"],
    },

    # ── Microcontrollers ──────────────────────────────────────────────────
    {
        "name": "Raspberry Pi 4 Model B (4 GB)",
        "category": "controllers",
        "description": "The gold-standard single-board computer for robotics. Quad-core Cortex-A72 at 1.8 GHz, 4 GB LPDDR4 RAM, dual HDMI, USB 3.0, and Gigabit Ethernet. Runs full Linux/ROS.",
        "emoji": "🖥️",
        "featured": True,
        "price_range": "$55–$75",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "CPU",    "value": "Cortex-A72 Quad-core @ 1.8 GHz"},
            {"label": "RAM",    "value": "4 GB LPDDR4"},
            {"label": "GPU",    "value": "VideoCore VI"},
            {"label": "I/O",    "value": "40-pin GPIO, USB 3.0, HDMI, CSI"},
            {"label": "OS",     "value": "Raspberry Pi OS / Ubuntu / ROS"},
        ],
        "tags": ["Linux", "ROS", "SBC", "GPIO"],
    },
    {
        "name": "Arduino Mega 2560",
        "category": "controllers",
        "description": "The go-to microcontroller for beginners and professionals needing many I/O pins. ATmega2560 at 16 MHz, 54 digital pins, 16 analog inputs, and 4 hardware UARTs. Perfect for sensor fusion.",
        "emoji": "🖥️",
        "featured": False,
        "price_range": "$20–$40",
        "difficulty": "Beginner",
        "specs": [
            {"label": "MCU",          "value": "ATmega2560 @ 16 MHz"},
            {"label": "Flash",        "value": "256 KB"},
            {"label": "Digital I/O",  "value": "54 pins (15 PWM)"},
            {"label": "Analog In",    "value": "16 channels"},
            {"label": "UART",         "value": "4 hardware serial"},
        ],
        "tags": ["Arduino", "AVR", "Sensors", "Beginner"],
    },
    {
        "name": "ESP32 DevKitC",
        "category": "controllers",
        "description": "Dual-core Xtensa LX6 MCU with integrated Wi-Fi and Bluetooth 5.0. Ultra-low power modes make it ideal for IoT-connected robots. Runs MicroPython, Arduino, and ESP-IDF.",
        "emoji": "🖥️",
        "featured": False,
        "price_range": "$5–$12",
        "difficulty": "Beginner",
        "specs": [
            {"label": "CPU",          "value": "Xtensa LX6 Dual-core @ 240 MHz"},
            {"label": "RAM",          "value": "520 KB SRAM"},
            {"label": "Flash",        "value": "4 MB"},
            {"label": "Wireless",     "value": "Wi-Fi 802.11 b/g/n + BT 5.0"},
            {"label": "I/O",          "value": "34 GPIO, 18 ADC, SPI, I2C, UART"},
        ],
        "tags": ["Wi-Fi", "Bluetooth", "IoT", "MicroPython"],
    },
    {
        "name": "STM32F4 Discovery",
        "category": "controllers",
        "description": "ARM Cortex-M4 dev board at 168 MHz with hardware FPU. Favoured in academic robotics and drones for real-time motor control and high-speed sensor processing.",
        "emoji": "🖥️",
        "featured": False,
        "price_range": "$20–$30",
        "difficulty": "Advanced",
        "specs": [
            {"label": "CPU",     "value": "Cortex-M4 @ 168 MHz + FPU"},
            {"label": "Flash",   "value": "1 MB"},
            {"label": "RAM",     "value": "192 KB SRAM"},
            {"label": "GPIO",    "value": "80 pins"},
            {"label": "Timers",  "value": "17 timers, 12-bit ADC"},
        ],
        "tags": ["ARM", "RTOS", "Drone FC", "Real-time"],
    },

    # ── Power ─────────────────────────────────────────────────────────────
    {
        "name": "Tattu 11.1V 5200mAh 45C LiPo",
        "category": "power",
        "description": "High-discharge 3S lithium polymer battery delivering reliable power for medium-sized mobile robots and drones. 45C burst discharge supports large servo arrays and motor banks.",
        "emoji": "🔋",
        "featured": False,
        "price_range": "$40–$60",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Voltage",    "value": "11.1 V (3S)"},
            {"label": "Capacity",   "value": "5200 mAh"},
            {"label": "Discharge",  "value": "45C continuous"},
            {"label": "Connector",  "value": "XT60"},
            {"label": "Weight",     "value": "356 g"},
        ],
        "tags": ["LiPo", "3S", "45C", "XT60"],
    },
    {
        "name": "Texas Instruments BQ24195 BMS",
        "category": "power",
        "description": "Multi-cell lithium battery management IC with charging, protection, and fuel-gauge reporting over I²C. Protects against overcharge, over-discharge, and short-circuit.",
        "emoji": "🔋",
        "featured": False,
        "price_range": "$5–$15",
        "difficulty": "Advanced",
        "specs": [
            {"label": "Input Voltage",  "value": "3.9 – 17 V"},
            {"label": "Charge Current", "value": "Up to 4.5 A"},
            {"label": "Protection",     "value": "OVP, UVP, OCP, OTP"},
            {"label": "Interface",      "value": "I²C"},
        ],
        "tags": ["BMS", "Li-ion", "I2C", "Protection"],
    },
    {
        "name": "Pololu 5V Step-Down Regulator D24V50F5",
        "category": "power",
        "description": "Highly efficient 5V buck regulator delivering up to 5A continuous current. Suitable for powering Raspberry Pi and other 5V electronics from LiPo battery packs without heat issues.",
        "emoji": "🔋",
        "featured": False,
        "price_range": "$10–$18",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Input",       "value": "4 – 38 V"},
            {"label": "Output",      "value": "5 V @ 5 A max"},
            {"label": "Efficiency",  "value": "~96%"},
            {"label": "Quiescent",   "value": "2.5 mA"},
        ],
        "tags": ["Buck Regulator", "5V", "LiPo", "Efficient"],
    },

    # ── AI Processing ─────────────────────────────────────────────────────
    {
        "name": "NVIDIA Jetson Nano (Developer Kit)",
        "category": "ai",
        "description": "Powerful AI computer delivering 472 GFLOPS for running modern neural networks and deep learning frameworks. Ideal for vision tasks, object detection, and autonomous navigation.",
        "emoji": "🧠",
        "featured": True,
        "price_range": "$99–$149",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "CPU",    "value": "Quad-core Cortex-A57 @ 1.43 GHz"},
            {"label": "GPU",    "value": "128-core Maxwell @ 472 GFLOPS"},
            {"label": "RAM",    "value": "4 GB 64-bit LPDDR4"},
            {"label": "Camera", "value": "MIPI CSI-2 x2"},
            {"label": "Power",  "value": "5W / 10W mode"},
        ],
        "tags": ["Deep Learning", "Computer Vision", "GPU: 128-Core Maxwell", "TensorRT"],
    },
    {
        "name": "Google Coral Edge TPU (USB)",
        "category": "ai",
        "description": "USB-connected ML accelerator delivering 4 TOPS (trillions of operations per second) for running TensorFlow Lite models completely at the edge with minimal latency.",
        "emoji": "🧠",
        "featured": False,
        "price_range": "$59–$75",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Performance", "value": "4 TOPS"},
            {"label": "Interface",   "value": "USB 3.0 / USB 2.0"},
            {"label": "Framework",   "value": "TensorFlow Lite"},
            {"label": "Power",       "value": "~2W"},
        ],
        "tags": ["TPU", "TensorFlow Lite", "Edge AI", "USB"],
    },

    # ── Chassis ───────────────────────────────────────────────────────────
    {
        "name": "DJI Robomaster S1 Chassis Frame",
        "category": "chassis",
        "description": "Premium Mecanum-wheel omnidirectional chassis with CNC-machined aluminum plates and modular mounting system. Supports payloads up to 5 kg for research platforms.",
        "emoji": "🦾",
        "featured": False,
        "price_range": "$250–$350",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Material",     "value": "CNC Aluminum 6061"},
            {"label": "Payload",      "value": "5 kg"},
            {"label": "Drive",        "value": "Mecanum Omnidirectional"},
            {"label": "Dimensions",   "value": "320 × 240 × 90 mm"},
        ],
        "tags": ["Mecanum", "Omnidirectional", "Aluminum", "Modular"],
    },
    {
        "name": "MakeBlock XY Plotter Frame Kit",
        "category": "chassis",
        "description": "Extruded aluminum rail system with timing belt drives. Suitable for CNC, pick-and-place robots, delta arm bases, and gantry configurations.",
        "emoji": "🦾",
        "featured": False,
        "price_range": "$60–$100",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Profile",   "value": "20×20mm V-slot extrusion"},
            {"label": "Belt",      "value": "GT2 2mm pitch"},
            {"label": "Travel",    "value": "500×500mm working area"},
        ],
        "tags": ["Aluminum", "V-slot", "CNC", "Gantry"],
    },

    # ── Communication ─────────────────────────────────────────────────────
    {
        "name": "XBee Pro 900HP Wireless Module",
        "category": "comm",
        "description": "Long-range 900 MHz DigiMesh module with 28 mile LOS range. Used for multi-robot swarm communication and telemetry links up to 250 kbps.",
        "emoji": "📶",
        "featured": False,
        "price_range": "$45–$70",
        "difficulty": "Advanced",
        "specs": [
            {"label": "Frequency", "value": "900 MHz ISM"},
            {"label": "Range",     "value": "28 mi LOS / 1000ft indoors"},
            {"label": "Data Rate", "value": "200 kbps RF"},
            {"label": "Protocol",  "value": "DigiMesh / Point-to-Point"},
        ],
        "tags": ["Long Range", "Mesh", "Telemetry", "900MHz"],
    },
    {
        "name": "Ubiquiti UniFi AC Nano Station",
        "category": "comm",
        "description": "Industrial-grade 802.11ac Wi-Fi bridge for reliable high-bandwidth robot-to-base-station links. Weatherproof housing for outdoor and warehouse deployments.",
        "emoji": "📶",
        "featured": False,
        "price_range": "$80–$110",
        "difficulty": "Intermediate",
        "specs": [
            {"label": "Standard",  "value": "802.11ac Wave 2"},
            {"label": "Bandwidth", "value": "450 Mbps"},
            {"label": "Range",     "value": "> 100 m outdoor"},
            {"label": "Power",     "value": "PoE"},
        ],
        "tags": ["Wi-Fi", "802.11ac", "PoE", "Outdoor"],
    },

    # ── Vision ────────────────────────────────────────────────────────────
    {
        "name": "Raspberry Pi Camera Module v3",
        "category": "vision",
        "description": "12 MP Sony IMX708 sensor with auto-focus, HDR, and native ISP support on Raspberry Pi. Supports up to 1080p @ 50fps and 4K @ 10fps. Essential for vision-based robots.",
        "emoji": "👁️",
        "featured": False,
        "price_range": "$25–$35",
        "difficulty": "Beginner",
        "specs": [
            {"label": "Sensor",     "value": "Sony IMX708 12 MP"},
            {"label": "FPS",        "value": "1080p @ 50fps / 4K @ 10fps"},
            {"label": "Focus",      "value": "Auto-focus (PDAF)"},
            {"label": "Interface",  "value": "MIPI CSI-2"},
        ],
        "tags": ["12MP", "Auto-focus", "HDR", "MIPI CSI"],
    },
    {
        "name": "FLIR Lepton 3.5 Thermal Camera",
        "category": "vision",
        "description": "Ultra-compact 160×120 thermal imaging module operating in the 8–14 µm LWIR range. Perfect for heat-signature detection, fire safety robots, and dark-environment navigation.",
        "emoji": "👁️",
        "featured": False,
        "price_range": "$180–$250",
        "difficulty": "Advanced",
        "specs": [
            {"label": "Resolution",  "value": "160 × 120 LWIR"},
            {"label": "Wavelength",  "value": "8 – 14 µm"},
            {"label": "NETD",        "value": "< 50 mK"},
            {"label": "Interface",   "value": "SPI + I²C"},
        ],
        "tags": ["Thermal", "LWIR", "Night Vision", "SPI"],
    },
]

BUILD_STEPS = [
    {
        "step_number": 1,
        "title":       "Plan & Design",
        "description": "Define your robot's purpose, locomotion type, and compute requirements. Create a bill of materials and wiring diagram before purchasing components. Simulation in Gazebo or Webots is highly recommended at this stage.",
        "duration":    "1–2 days",
        "difficulty":  "Beginner",
        "emoji":       "📐",
        "tips": [
            "Sketch the kinematic chain and identify degrees of freedom",
            "Budget 20% extra on costs for unexpected components",
            "Choose ROS 2 Humble as your middleware for long-term support",
            "Simulate in Webots before committing to hardware",
        ],
        "parts_needed": ["Paper sketch or CAD software", "Power budget spreadsheet"],
    },
    {
        "step_number": 2,
        "title":       "Chassis & Frame Assembly",
        "description": "Assemble the mechanical skeleton of your robot. Cut aluminum extrusions, mount bearing blocks, install wheel hubs or leg joints, and ensure the frame is square and rigid before adding electronics.",
        "duration":    "1–3 days",
        "difficulty":  "Intermediate",
        "emoji":       "🦾",
        "tips": [
            "Use a digital caliper throughout to ensure precision",
            "Thread-lock all fasteners that will vibrate",
            "Leave 30% empty space on mounting panels for cables",
            "Anodize or paint bare aluminum to prevent corrosion",
        ],
        "parts_needed": ["Aluminum extrusions", "Motor mounts", "Wheels / leg joints", "Fasteners"],
    },
    {
        "step_number": 3,
        "title":       "Motor & Actuator Wiring",
        "description": "Install motors in their mounts, run motor cables, and connect to motor drivers. Implement proper cable management with tie-wraps and loom. Label every connector.",
        "duration":    "4–8 hours",
        "difficulty":  "Intermediate",
        "emoji":       "⚡",
        "tips": [
            "Use shielded cables near high-current motor wires",
            "Add ferrite chokes to motor wires to reduce EMI",
            "Install flyback diodes on all brushed motor drivers",
            "Color-code wires: red = power, black = GND, other = signal",
        ],
        "parts_needed": ["DC/Servo/Stepper motors", "Motor drivers", "18–22 AWG wire", "XT60 connectors"],
    },
    {
        "step_number": 4,
        "title":       "Power System Integration",
        "description": "Install the battery, BMS, and power distribution board. Route primary power to motor drivers and secondary regulated rails to controllers and sensors. Test voltages under load.",
        "duration":    "4–6 hours",
        "difficulty":  "Intermediate",
        "emoji":       "🔋",
        "tips": [
            "Use an XT90 anti-spark connector on the main battery lead",
            "Add a main fuse (20–40A) in series with the battery",
            "Mount the battery low and centered for best CoG",
            "Test current draw with a clamp meter before long runs",
        ],
        "parts_needed": ["LiPo Battery", "BMS", "Power distribution board", "Buck regulators", "Fuse"],
    },
    {
        "step_number": 5,
        "title":       "Compute & AI Integration",
        "description": "Mount the main computer (Raspberry Pi, Jetson Nano etc.), connect sensors via USB/I2C/SPI, install the OS, configure ROS 2, deploy AI inference nodes, and validate the full software stack.",
        "duration":    "2–5 days",
        "difficulty":  "Advanced",
        "emoji":       "🧠",
        "tips": [
            "Use a read-only root filesystem to prevent SD card corruption",
            "Deploy ROS 2 nodes as systemd services for auto-start",
            "Benchmark neural network inference before real deployment",
            "Use Docker containers to isolate AI dependencies",
        ],
        "parts_needed": ["Raspberry Pi 4 / Jetson Nano", "Lidar", "Camera module", "USB Hub", "Ethernet cable"],
    },
]

AI_COMPONENTS = [
    {
        "name":        "NVIDIA Jetson Orin NX 16GB",
        "type":        "processor",
        "description": "NVIDIA's most powerful edge AI module for robotics — 100 TOPS of AI performance with an 8-core Cortex-A78AE CPU and Ampere GPU. Runs full ROS 2 stack plus multiple neural nets simultaneously.",
        "emoji":       "🧠",
        "power_level": 98,
        "price_range": "$499–$599",
        "specs": [
            {"label": "AI Performance", "value": "100 TOPS"},
            {"label": "GPU",            "value": "1024-core Ampere"},
            {"label": "CPU",            "value": "8-core Cortex-A78AE"},
            {"label": "RAM",            "value": "16 GB LPDDR5"},
            {"label": "Power",          "value": "10–25 W"},
        ],
        "use_cases": ["Real-time object detection", "Semantic segmentation", "Autonomous navigation", "Multi-modal AI"],
    },
    {
        "name":        "NVIDIA Jetson Nano 4GB",
        "type":        "processor",
        "description": "Entry-level AI computer delivering 472 GFLOPS for object detection, classification, and visual servoing. The most popular starting point for AI robotics projects.",
        "emoji":       "🧠",
        "power_level": 72,
        "price_range": "$99–$149",
        "specs": [
            {"label": "AI Performance", "value": "472 GFLOPS"},
            {"label": "GPU",            "value": "128-core Maxwell"},
            {"label": "CPU",            "value": "4-core Cortex-A57"},
            {"label": "RAM",            "value": "4 GB LPDDR4"},
            {"label": "Power",          "value": "5 / 10 W"},
        ],
        "use_cases": ["YOLOv8 object detection", "Image classification", "Pose estimation", "Visual SLAM"],
    },
    {
        "name":        "Google Coral Edge TPU (USB)",
        "type":        "accelerator",
        "description": "4 TOPS ML accelerator in USB stick form. Plug-and-play TensorFlow Lite inference at the edge. Add it to any Linux machine to instantly accelerate MobileNet, EfficientDet, and custom models.",
        "emoji":       "🧠",
        "power_level": 55,
        "price_range": "$59–$75",
        "specs": [
            {"label": "Performance", "value": "4 TOPS"},
            {"label": "Framework",   "value": "TensorFlow Lite"},
            {"label": "Interface",   "value": "USB 3.0"},
            {"label": "Power",       "value": "~2 W"},
        ],
        "use_cases": ["MobileNet inference", "Real-time classification", "Keyword spotting", "Anomaly detection"],
    },
    {
        "name":        "Intel RealSense D435i",
        "type":        "sensor",
        "description": "Stereo depth camera with built-in IMU for 3D environment perception. Used for visual SLAM, tabletop manipulation, and human-aware navigation.",
        "emoji":       "👁️",
        "power_level": 60,
        "price_range": "$190–$220",
        "specs": [
            {"label": "Depth Range",  "value": "0.1 – 10 m"},
            {"label": "RGB",          "value": "1920×1080 @ 30fps"},
            {"label": "IMU",          "value": "Accelerometer + Gyroscope"},
            {"label": "SDK",          "value": "librealsense2"},
        ],
        "use_cases": ["Visual SLAM", "Obstacle avoidance", "3D reconstruction", "Gesture control"],
    },
    {
        "name":        "RPLidar A3",
        "type":        "sensor",
        "description": "High-precision 16,000 sample/sec 360° 2D Lidar with 25m range. Superior to A1 for large indoor environments and outdoor mapping at speed.",
        "emoji":       "📡",
        "power_level": 65,
        "price_range": "$299–$349",
        "specs": [
            {"label": "Range",       "value": "0.2 – 25 m"},
            {"label": "Sample Rate", "value": "16,000 samples/sec"},
            {"label": "Scan Rate",   "value": "up to 15 Hz"},
            {"label": "Interface",   "value": "UART"},
        ],
        "use_cases": ["Large-area SLAM", "Outdoor mapping", "Multi-floor navigation", "Fleet robotics"],
    },
    {
        "name":        "YOLOv8 (Ultralytics)",
        "type":        "model",
        "description": "State-of-the-art real-time object detection model achieving 52.9% mAP on COCO. Runs at 80 FPS on a Jetson Nano. Easily fine-tunable for custom robotic use-cases with just a few hundred images.",
        "emoji":       "🔍",
        "power_level": 90,
        "price_range": "Free (open source)",
        "specs": [
            {"label": "mAP@50",         "value": "52.9% on COCO"},
            {"label": "Jetson Nano FPS", "value": "~30 fps (YOLOv8n)"},
            {"label": "Framework",       "value": "PyTorch / ONNX / TensorRT"},
            {"label": "Tasks",           "value": "Detect, Segment, Classify, Pose"},
        ],
        "use_cases": ["Person detection", "Robotic grasping", "Traffic sign detection", "Custom object detection"],
    },
    {
        "name":        "Whisper (OpenAI) — Speech Recognition",
        "type":        "model",
        "description": "On-device automatic speech recognition model transcribing 99 languages with high accuracy. Whisper small/base runs in real-time on a Jetson Nano, enabling natural voice commands for robots.",
        "emoji":       "🗣️",
        "power_level": 80,
        "price_range": "Free (open source)",
        "specs": [
            {"label": "Languages",   "value": "99+"},
            {"label": "WER",         "value": "~5% (en) for Whisper medium"},
            {"label": "Model Sizes", "value": "tiny / base / small / medium / large"},
            {"label": "Latency",     "value": "~400ms for 'base' on Jetson Nano"},
        ],
        "use_cases": ["Voice commands", "Transcription logging", "Multilingual HRI", "Voice navigation"],
    },
    {
        "name":        "ROS 2 Humble Hawksbill",
        "type":        "framework",
        "description": "The Robot Operating System 2 — the industry-standard middleware for building distributed robotic systems. Provides communication, sensor abstraction, navigation (Nav2), and manipulation (MoveIt2) stacks.",
        "emoji":       "🤖",
        "power_level": 95,
        "price_range": "Free (open source)",
        "specs": [
            {"label": "Transport",     "value": "DDS (CycloneDX / Fast-RTPS)"},
            {"label": "LTS Until",     "value": "May 2027"},
            {"label": "Language",      "value": "Python / C++"},
            {"label": "Key Packages",  "value": "Nav2, MoveIt2, ros2_control, ros_gz"},
        ],
        "use_cases": ["Multi-robot coordination", "Autonomous navigation", "Arm manipulation", "Sensor fusion"],
    },
    {
        "name":        "DepthAI OAK-D Lite",
        "type":        "sensor",
        "description": "All-in-one perception module combining stereo depth, RGB, and on-device AI inference (MyriadX VPU). Outputs disparity, point clouds, and AI results over USB with a single cable.",
        "emoji":       "👁️",
        "power_level": 70,
        "price_range": "$149–$179",
        "specs": [
            {"label": "AI VPU",        "value": "Intel Myriad X (4 TOPS)"},
            {"label": "RGB",           "value": "13 MP"},
            {"label": "Stereo Depth",  "value": "Up to 19.6 MP @ 30fps"},
            {"label": "Interface",     "value": "USB 3.1 Type-C"},
        ],
        "use_cases": ["On-device object detection", "Depth estimation", "Spatial AI", "Embedded vision"],
    },
    {
        "name":        "MediaPipe Pose Landmarker",
        "type":        "model",
        "description": "Google's real-time body pose estimation model detecting 33 3D landmarks at 30+ FPS on CPU. Enables gesture-controlled robots, ergonomics monitoring, and collaborative human-robot tasks.",
        "emoji":       "🤝",
        "power_level": 68,
        "price_range": "Free (open source)",
        "specs": [
            {"label": "Landmarks",  "value": "33 3D body keypoints"},
            {"label": "FPS",        "value": "30+ fps on CPU (Raspberry Pi 4)"},
            {"label": "Framework",  "value": "MediaPipe / TFLite"},
            {"label": "Modes",      "value": "Lite / Full / Heavy"},
        ],
        "use_cases": ["Gesture control", "Human following", "Ergonomics monitoring", "Dance robotics"],
    },
]


# ── Runner ───────────────────────────────────────────────────────────────────

def seed():
    with app.app_context():
        # Clear existing data
        NewsletterSub.__table__.drop(db.engine, checkfirst=True)
        ContactMessage.__table__.drop(db.engine, checkfirst=True)
        AIComponent.__table__.drop(db.engine, checkfirst=True)
        BuildStep.__table__.drop(db.engine, checkfirst=True)
        Part.__table__.drop(db.engine, checkfirst=True)
        Category.__table__.drop(db.engine, checkfirst=True)
        db.create_all()

        # Seed categories
        for cat_data in CATEGORIES:
            db.session.add(Category(**cat_data))
        db.session.commit()
        print(f"✅ Seeded {len(CATEGORIES)} categories")

        # Seed parts
        for part_data in PARTS:
            db.session.add(Part(**part_data))
        db.session.commit()
        print(f"✅ Seeded {len(PARTS)} parts")

        # Seed build steps
        for step_data in BUILD_STEPS:
            db.session.add(BuildStep(**step_data))
        db.session.commit()
        print(f"✅ Seeded {len(BUILD_STEPS)} build steps")

        # Seed AI components
        for ai_data in AI_COMPONENTS:
            db.session.add(AIComponent(**ai_data))
        db.session.commit()
        print(f"✅ Seeded {len(AI_COMPONENTS)} AI components")

        print("\n🤖 RoboCore AI database seeded successfully!")
        print(f"   Parts: {len(PARTS)} | Categories: {len(CATEGORIES)} | Build Steps: {len(BUILD_STEPS)} | AI Components: {len(AI_COMPONENTS)}")


if __name__ == "__main__":
    seed()
