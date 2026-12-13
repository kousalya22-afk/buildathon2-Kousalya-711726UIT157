"""
My
import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(
    page_title="Hostel Complaint Management",
    page_icon="🏠",
    layout="wide"
)

# ---------- 2. Memory (session_state) ----------
if "complaints" not in st.session_state:
    st.session_state.complaints = []

if "next_id" not in st.session_state:
    st.session_state.next_id = 1


# ---------- 3. Sidebar ----------
with st.sidebar:
    st.header("🏠 About")
    st.write("Hostel Complaint Management System")
    st.write("Developed for Buildathon 2.")

    st.divider()

    st.subheader("Complaint Categories")
    st.write("⚡ Electricity")
    st.write("💧 Water Supply")
    st.write("🛠️ Room Maintenance")
    st.write("🧹 Cleanliness")
    st.write("🍽️ Food")
    st.write("📌 Other Facilities")


# ---------- 4. Title ----------
st.title("🏠 Hostel Complaint Management System")

st.caption(
    "Submit hostel complaints and track their status easily."
)

st.divider()


# ---------- 5. Inputs ----------
st.subheader("📝 Submit a Complaint")

student_name = st.text_input("Student Name")

room_number = st.text_input("Room Number")

category = st.selectbox(
    "Complaint Category",
    [
        "Electricity",
        "Water Supply",
        "Room Maintenance",
        "Cleanliness",
        "Food",
        "Other Facilities"
    ]
)

priority = st.selectbox(
    "Priority",
    ["Low", "Medium", "High"]
)

description = st.text_area(
    "Describe your complaint",
    placeholder="Enter your complaint details here..."
)


# ---------- 6. Action + Logic ----------
if st.button("Submit Complaint", type="primary"):

    if not student_name.strip():
        st.warning("Please enter your name.")

    elif not room_number.strip():
        st.warning("Please enter your room number.")

    elif not description.strip():
        st.warning("Please describe your complaint.")

    else:

        staff = {
            "Electricity": "Electrician",
            "Water Supply": "Plumber",
            "Room Maintenance": "Maintenance Staff",
            "Cleanliness": "Housekeeping Staff",
            "Food": "Mess Supervisor",
            "Other Facilities": "Hostel Warden"
        }

        complaint = {
            "ID": st.session_state.next_id,
            "Student": student_name,
            "Room": room_number,
            "Category": category,
            "Priority": priority,
            "Description": description,
            "Assigned Staff": staff[category],
            "Status": "Pending"
        }

        st.session_state.complaints.append(complaint)

        st.session_state.next_id += 1

        st.success("Your complaint has been submitted successfully!")


# ---------- 7. Output ----------
st.divider()

st.subheader("📊 Complaint Dashboard")

total = len(st.session_state.complaints)

pending = sum(
    1 for c in st.session_state.complaints
    if c["Status"] == "Pending"
)

resolved = sum(
    1 for c in st.session_state.complaints
    if c["Status"] == "Resolved"
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Complaints", total)
col2.metric("Pending Complaints", pending)
col3.metric("Resolved Complaints", resolved)

st.divider()

st.subheader("📋 Complaint Records")

if st.session_state.complaints:

    for complaint in reversed(st.session_state.complaints):

        with st.container(border=True):

            st.write(
                f"**Complaint ID:** #{complaint['ID']}"
            )

            st.write(
                f"**Student:** {complaint['Student']}"
            )

            st.write(
                f"**Room:** {complaint['Room']}"
            )

            st.write(
                f"**Category:** {complaint['Category']}"
            )

            st.write(
                f"**Priority:** {complaint['Priority']}"
            )

            st.write(
                f"**Description:** {complaint['Description']}"
            )

            st.write(
                f"**Assigned Staff:** {complaint['Assigned Staff']}"
            )

            current_status = st.selectbox(
                "Update Complaint Status",
                ["Pending", "In Progress", "Resolved"],
                index=[
                    "Pending", "In Progress", "Resolved"
                ].index(complaint["Status"]),
                key=f"status_{complaint['ID']}"
            )

            complaint["Status"] = current_status

            if current_status == "Resolved":
                st.success("Complaint Resolved")

            elif current_status == "In Progress":
                st.info("Complaint In Progress")

            else:
                st.warning("Complaint Pending")

else:
    st.info("No complaints submitted yet. Submit your first complaint!")
