
import streamlit as st
import sqlite3
from datetime import datetime
import random

# =========================
# CONFIGURATION
# =========================

st.set_page_config(
    page_title="NEUROMED | Smart Hospital",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB = "neuromed.db"

# =========================
# DATABASE
# =========================

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT,
            department TEXT,
            status TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_event(event, department, status):
    conn = sqlite3.connect(DB)
    conn.execute(
        "INSERT INTO events (event, department, status, timestamp) VALUES (?, ?, ?, ?)",
        (event, department, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()


def get_events():
    conn = sqlite3.connect(DB)
    rows = conn.execute(
        "SELECT * FROM events ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return rows


init_db()

# =========================
# DESIGN
# =========================

st.markdown("""
<style>
.stApp {
    background: #091521;
    color: #EAF2F8;
}
[data-testid="stSidebar"] {
    background: #102438;
}
h1, h2, h3, p, label {
    color: #EAF2F8;
}
.metric-card {
    background: #142B40;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #24445D;
}
.metric-label {
    color: #9BB3C8;
    font-size: 14px;
}
.metric-value {
    font-size: 27px;
    font-weight: bold;
    color: #FFFFFF;
}
.section {
    background: #102438;
    border: 1px solid #24445D;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 15px;
}
.small {
    color: #9BB3C8;
    font-size: 13px;
}
div.stButton > button {
    border-radius: 8px;
    border: 1px solid #287C9E;
    background: #17627E;
    color: white;
    font-weight: bold;
}
div.stButton > button:hover {
    background: #2385A5;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# =========================
# DATA
# =========================

departments = {
    "PHARMA": {"vlan": 10, "network": "10.10.10.0/24"},
    "ROOMS": {"vlan": 20, "network": "10.10.20.0/24"},
    "LAB": {"vlan": 30, "network": "10.10.30.0/24"},
    "ICU": {"vlan": 40, "network": "10.10.40.0/24"},
    "BLOOD": {"vlan": 50, "network": "10.10.50.0/24"},
    "ADMIN": {"vlan": 60, "network": "10.10.60.0/24"},
}

iot_devices = [
    ("Temperature Sensor", "PHARMA", "🌡️"),
    ("Siren", "PHARMA", "🔔"),
    ("Temperature Sensor", "ROOMS", "🌡️"),
    ("Motion Detector", "ROOMS", "🚶"),
    ("Smart Light", "ROOMS", "💡"),
    ("Smart AC", "ROOMS", "❄️"),
    ("Smoke Detector", "LAB", "🔥"),
    ("Siren", "LAB", "🔔"),
    ("Laser Sensor", "ICU", "📡"),
    ("Smart Door", "ICU", "🚪"),
    ("RFID Reader", "BLOOD", "💳"),
    ("Smart Door", "BLOOD", "🚪"),
    ("Webcam", "ADMIN", "📷"),
    ("Motion Detector", "ADMIN", "🚶"),
]

# =========================
# SIDEBAR
# =========================

st.sidebar.markdown("# 🏥 NEUROMED")
st.sidebar.caption("SMART HOSPITAL NETWORK")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Network Architecture",
        "Network Monitoring",
        "IoT Monitoring",
        "Emergency Center",
        "Event History"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("**SYSTEM INFORMATION**")
st.sidebar.caption("Project: NEUROMED V2")
st.sidebar.caption("Network: Cisco Packet Tracer")
st.sidebar.caption("Application: Streamlit")
st.sidebar.caption("Integration: In development")

# =========================
# HEADER
# =========================

st.title("🏥 NEUROMED")
st.caption("SMART HOSPITAL NETWORK MANAGEMENT SYSTEM")
st.divider()

# =========================
# DASHBOARD
# =========================

if page == "Dashboard":

    st.subheader("Hospital Overview")
    st.caption("Real-time interface overview — simulation data until connected.")

    events = get_events()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Departments", "6")

    with c2:
        st.metric("VLANs", "9")

    with c3:
        st.metric("IoT Devices", len(iot_devices))

    with c4:
        st.metric("Recorded Events", len(events))

    st.markdown("### Network Infrastructure")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="section">
        <h3>🖧 Core Network</h3>
        <p>CORE1 — Active</p>
        <p>CORE2 — Standby</p>
        <p>HSRP — Configured</p>
        <p>Firewall — ASA 5505</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="section">
        <h3>🖥️ Servers</h3>
        <p>Hospital DHCP Server</p>
        <p>IP: 10.10.70.10</p>
        <p>IoT Server</p>
        <p>IP: 10.10.70.11</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Hospital Departments")

    cols = st.columns(3)

    for i, (name, info) in enumerate(departments.items()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="section">
            <h4>{name}</h4>
            <p>VLAN {info['vlan']}</p>
            <p class="small">{info['network']}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### Recent Events")

    if events:
        for event in events[:5]:
            st.write(
                f"📌 {event[4]} — {event[1]} — {event[2]}"
            )
    else:
        st.info("No events recorded yet.")

# =========================
# NETWORK ARCHITECTURE
# =========================

elif page == "Network Architecture":

    st.subheader("Network Architecture")
    st.caption("Logical representation of the NEUROMED infrastructure.")

    st.markdown("""
    <div class="section">
    <h3>🌐 INTERNET LAYER</h3>
    <p>ISP Router → R1-EDGE</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section">
    <h3>🚑 AMBULANCE NETWORK</h3>
    <p>R-AMBULANCE → S-AMBULANCE → Ambulance PCs</p>
    <p>LAN: 192.168.40.0/24</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section">
    <h3>🛡️ SECURITY LAYER</h3>
    <p>R1-EDGE → Firewall ASA 5505</p>
    <p>Firewall Inside: 10.10.70.250</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section">
    <h3>🧠 CORE LAYER</h3>
    <p>CORE1 — HSRP Active</p>
    <p>CORE2 — HSRP Standby</p>
    <p>Virtual Gateways: 10.10.X.254</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🏥 ACCESS LAYER")

    cols = st.columns(3)

    for i, (name, info) in enumerate(departments.items()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="section">
            <h4>{name}</h4>
            <p>VLAN {info['vlan']}</p>
            <p>Access Switch</p>
            <p>Wi-Fi / IoT / PCs</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section">
    <h3>🖥️ SERVER LAYER</h3>
    <p>SRV-HOSPITAL — 10.10.70.10</p>
    <p>SRV-IOT — 10.10.70.11</p>
    </div>
    """, unsafe_allow_html=True)

# =========================
# NETWORK MONITORING
# =========================

elif page == "Network Monitoring":

    st.subheader("Network Monitoring")

    st.info(
        "Les informations ci-dessous représentent la configuration "
        "du projet. Le statut réel nécessite une connexion au réseau."
    )

    for name, info in departments.items():
        st.markdown(f"""
        <div class="section">
        <h4>{name}</h4>
        VLAN: {info['vlan']}<br>
        Network: {info['network']}<br>
        Gateway: 10.10.{info['vlan']}.254
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Servers")

    st.table({
        "Server": ["SRV-HOSPITAL", "SRV-IOT"],
        "IP Address": ["10.10.70.10", "10.10.70.11"],
        "Role": ["DHCP", "IoT"],
        "Status": ["Configured", "Configured"]
    })

    st.markdown("### Core Switches")

    st.table({
        "Device": ["CORE1", "CORE2"],
        "Role": ["Active", "Standby"],
        "Protocol": ["HSRP", "HSRP"]
    })

# =========================
# IOT MONITORING
# =========================

elif page == "IoT Monitoring":

    st.subheader("IoT Monitoring Center")
    st.caption("Hospital connected devices")

    selected = st.selectbox(
        "Select Department",
        ["ALL"] + list(departments.keys())
    )

    filtered = [
        device for device in iot_devices
        if selected == "ALL" or device[1] == selected
    ]

    st.metric("Displayed Devices", len(filtered))

    cols = st.columns(3)

    for i, (device, department, emoji) in enumerate(filtered):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="section">
            <h3>{emoji} {device}</h3>
            <p>Department: {department}</p>
            <p class="small">IoT device — simulated display</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### IoT Simulation")

    sensor = st.selectbox(
        "Choose a sensor",
        ["PHARMA Temperature", "ROOMS Temperature",
         "LAB Smoke", "ICU Laser", "BLOOD RFID",
         "ADMIN Motion"]
    )

    if "Temperature" in sensor:
        value = st.slider("Temperature (°C)", 0, 50, 24)
        st.metric("Sensor Value", f"{value} °C")

        if sensor == "PHARMA Temperature":
            if value > 30 or value < 15:
                st.warning("Temperature threshold exceeded.")
            else:
                st.success("Temperature within simulation range.")

    elif sensor == "LAB Smoke":
        value = st.slider("Smoke Level", 0, 100, 10)
        st.metric("Smoke Level", value)

        if value > 50:
            st.warning("Smoke alert triggered in simulation.")
        else:
            st.success("No simulated smoke alert.")

    elif sensor == "ICU Laser":
        detected = st.toggle("Laser detected")
        st.write("Door command:", "UNLOCK" if detected else "LOCK")

    elif sensor == "BLOOD RFID":
        card = st.selectbox("RFID Card", [1005, 1006, 1007])
        st.write("Access:", "AUTHORIZED" if card == 1005 else "DENIED")

    elif sensor == "ADMIN Motion":
        detected = st.toggle("Motion detected")
        st.write("Webcam:", "ON" if detected else "OFF")

    elif sensor == "ROOMS Temperature":
        if value > 25:
            st.info("AC command: ON")
        elif value < 20:
            st.info("AC command: OFF")
        else:
            st.info("AC command: STANDBY")

    if st.button("Record IoT Event"):
        add_event("IoT simulation", selected if selected != "ALL" else sensor, "Recorded")
        st.success("Event saved in history.")

# =========================
# EMERGENCY CENTER
# =========================

elif page == "Emergency Center":

    st.subheader("🚑 Emergency Center")
    st.caption("Ambulance → Hospital → ICU")

    st.markdown("""
    <div class="section">
    <h3>DESTINATION ICU</h3>
    <p>VLAN 40</p>
    <p>Network: 10.10.40.0/24</p>
    <p>Gateway: 10.10.40.254</p>
    </div>
    """, unsafe_allow_html=True)

    patient = st.text_input("Patient Reference")
    priority = st.selectbox(
        "Emergency Priority",
        ["High", "Medium", "Low"]
    )

    description = st.text_area("Emergency Description")

    if st.button("🚨 SEND ICU ALERT", use_container_width=True):

        if not patient.strip():
            st.error("Please enter a patient reference.")
        else:
            add_event(
                f"Ambulance alert — {patient} — {description}",
                "ICU",
                priority
            )
            st.success("ICU alert recorded successfully.")
            st.info(
                "Alert saved locally. Packet Tracer communication "
                "is not yet connected."
            )

# =========================
# EVENT HISTORY
# =========================

elif page == "Event History":

    st.subheader("Event History")

    events = get_events()

    if events:
        for event in events:
            with st.container():
                st.markdown(f"""
                <div class="section">
                <b>#{event[0]} — {event[1]}</b><br>
                Department: {event[2]}<br>
                Status: {event[3]}<br>
                <span class="small">{event[4]}</span>
                </div>
                """, unsafe_allow_html=True)

        if st.button("Clear History"):
            conn = sqlite3.connect(DB)
            conn.execute("DELETE FROM events")
            conn.commit()
            conn.close()
            st.rerun()

    else:
        st.info("No events available.")

# =========================
# FOOTER
# =========================

st.divider()
st.caption(
    "NEUROMED V2 | Smart Hospital Network | "
    "Academic Simulation Project"
)

