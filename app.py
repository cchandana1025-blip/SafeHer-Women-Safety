
import streamlit as st
import sqlite3
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SafeHer | Women Safety",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- DATABASE ----------------

conn = sqlite3.connect("safeher.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    relationship TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emergency_type TEXT,
    location TEXT,
    alert_time TEXT,
    status TEXT
)
""")

conn.commit()

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f8f5ff;
}

[data-testid="stSidebar"] {
    background-color: #eee5fa;
}

h1, h2, h3 {
    color: #512477;
}

div.stButton > button {
    background-color: #7136a8;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #512477;
    color: white;
}

.card {
    background-color: white;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0 3px 12px rgba(70,30,100,0.08);
    margin-bottom: 15px;
}

.sos {
    background-color: #ffe5e9;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# 🛡️ SafeHer")
st.sidebar.caption("YOUR SAFETY, OUR PRIORITY")

st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "SOS Emergency",
        "Emergency Contacts"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Emergency Assistance\n\n"
    "India Emergency: 112\n\n"
    "Women's Helpline: 181"
)

st.sidebar.caption("SafeHer © 2026")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🛡️ Welcome to SafeHer")

    st.write(
        "Your personal safety companion. "
        "Stay connected. Stay protected."
    )

    st.divider()

    # Statistics

    cursor.execute("SELECT COUNT(*) FROM contacts")
    total_contacts = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Trusted Contacts", total_contacts)

    with col2:
        st.metric("Recorded Alerts", total_alerts)

    with col3:
        st.metric("Emergency Number", "112")

    st.divider()

    st.subheader("🚨 Emergency Assistance")

    st.markdown("""
    <div class="sos">
        <h2 style="color:#b42345;">Your Safety Matters!</h2>
        <p>Access emergency assistance whenever required.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("OPEN SOS EMERGENCY", use_container_width=True):
        st.info("Select SOS Emergency from the sidebar.")

    st.divider()

    st.subheader("✨ Your Safety Features")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="card">
            <h3>🚨 SOS Emergency</h3>
            <p>Create and record emergency alerts.</p>
        </div>
        <div class="card">
            <h3>👥 Trusted Contacts</h3>
            <p>Manage your emergency contacts.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <h3>📍 Location Assistance</h3>
            <p>Prepare to share your location.</p>
        </div>
        <div class="card">
            <h3>📋 Alert History</h3>
            <p>Keep track of recorded emergencies.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.success("SafeHer is ready to support your safety.")

# ---------------- SOS EMERGENCY ----------------

elif page == "SOS Emergency":

    st.title("🚨 SOS Emergency")

    st.write(
        "Use this section to record an emergency alert."
    )

    st.error(
        "For immediate emergency assistance in India, "
        "call 112 directly."
    )

    emergency_type = st.selectbox(
        "Select Emergency Type",
        [
            "Personal Safety Emergency",
            "Feeling Unsafe",
            "Travel Emergency",
            "Other Emergency"
        ]
    )

    location = st.text_input(
        "Enter Your Current Location",
        placeholder="Example: Bengaluru, Karnataka"
    )

    confirm = st.checkbox(
        "I confirm that I want to record this emergency alert."
    )

    if st.button(
        "🚨 ACTIVATE SOS",
        use_container_width=True
    ):

        if confirm:

            current_time = datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

            cursor.execute("""
                INSERT INTO alerts
                (emergency_type, location, alert_time, status)
                VALUES (?, ?, ?, ?)
            """, (
                emergency_type,
                location if location else "Not provided",
                current_time,
                "Recorded locally - not sent"
            ))

            conn.commit()

            st.success("Emergency alert recorded successfully!")

            st.info(
                "This prototype saves your alert in its local database. "
                "It has not sent a notification to your contacts."
            )

        else:
            st.warning("Please confirm before activating SOS.")

    st.markdown(
        "[📞 Call Emergency Services – 112](tel:112)"
    )

# ---------------- EMERGENCY CONTACTS ----------------

elif page == "Emergency Contacts":

    st.title("👥 Trusted Emergency Contacts")

    st.write(
        "Add family members and trusted friends "
        "who can support you during an emergency."
    )

    st.divider()

    st.subheader("➕ Add New Contact")

    with st.form("contact_form"):

        name = st.text_input("Full Name")

        phone = st.text_input(
            "Phone Number",
            placeholder="Enter phone number"
        )

        relationship = st.selectbox(
            "Relationship",
            [
                "Family",
                "Friend",
                "Guardian",
                "Other"
            ]
        )

        submit = st.form_submit_button(
            "Save Contact",
            use_container_width=True
        )

        if submit:

            if not name.strip() or not phone.strip():
                st.warning("Please fill in all required fields.")

            elif not phone.strip().replace("+", "").isdigit():
                st.warning("Please enter a valid phone number.")

            else:

                cursor.execute("""
                    INSERT INTO contacts
                    (name, phone, relationship)
                    VALUES (?, ?, ?)
                """, (
                    name.strip(),
                    phone.strip(),
                    relationship
                ))

                conn.commit()

                st.success("Contact saved successfully!")

                st.rerun()

    st.divider()

    st.subheader("📋 Saved Emergency Contacts")

    cursor.execute("SELECT * FROM contacts ORDER BY id DESC")

    contacts = cursor.fetchall()

    if contacts:

        for contact in contacts:

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"### 👤 {contact[1]}")
                    st.write(f"📱 {contact[2]}")
                    st.write(f"Relationship: {contact[3]}")

                with col2:
                    if st.button(
                        "Delete",
                        key=f"delete_{contact[0]}"
                    ):

                        cursor.execute(
                            "DELETE FROM contacts WHERE id=?",
                            (contact[0],)
                        )

                        conn.commit()

                        st.rerun()

    else:

        st.info("No emergency contacts added yet.")

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>🛡️ <b>SafeHer</b> | Your Safety, Our Priority</center>",
    unsafe_allow_html=True
)
