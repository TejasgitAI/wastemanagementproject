import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("🗑️ Smart Waste Management Platform")

menu = ["Login/Register", "Report Waste", "See Cleanups & Perks", "Waste Reduction Tips", "Admin"]
choice = st.sidebar.radio("Go to:", menu)

# User State
if "user" not in st.session_state:
    st.session_state.user = None

# --- Login/Register
if choice=="Login/Register":
    st.header("Login/Register")

    action = st.selectbox("Action", ["Login", "Register"])
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if action=="Register":
        role = st.selectbox("Role", ["citizen", "worker"])
        name = st.text_input("Your Name")
        if st.button("Register"):
            try:
                r = requests.post(API_URL+"/register", json={
                    "name": name, "email": email, "password": password, "role": role
                })
                if r.status_code == 200:
                    st.write(r.json())
                else:
                    st.error(f"Registration failed: {r.status_code}, {r.text}")
            except Exception as e:
                st.error(f"Registration error: {str(e)}")
    else:
        if st.button("Login"):
            try:
                r = requests.post(API_URL+"/login", json={
                    "email": email, "password": password
                })
                if r.status_code==200:
                    st.session_state.user = r.json()
                    st.success(f"Welcome! Role: {st.session_state.user['role']}")
                else:
                    st.error(f"Login failed: {r.status_code}, {r.text}")
            except Exception as e:
                st.error(f"Login error: {str(e)}")

# --- Report Waste
elif choice=="Report Waste":
    st.header("Report Dirty Waste Heap")
    if st.session_state.user:
        st.write("Logged in as", st.session_state.user['role'])
        desc = st.text_area("Describe the issue")
        lat = st.number_input("Latitude (decimal)", value=12.9716)
        lng = st.number_input("Longitude (decimal)", value=77.5946)
        photo = st.text_input("Paste link to waste heap photo (simulate upload)")
        if st.button("Report"):
            try:
                r = requests.post(API_URL+"/report", json={
                    "citizen_id": st.session_state.user["user_id"],
                    "description": desc,
                    "latitude": lat,
                    "longitude": lng,
                    "photo": photo
                })
                if r.status_code==200:
                    st.success("Reported!")
                else:
                    st.error(f"Report failed: {r.status_code}, {r.text}")
            except Exception as e:
                st.error(f"Error reporting waste: {str(e)}")
    else:
        st.warning("Login first.")

# --- See Cleanups & Perks
elif choice=="See Cleanups & Perks":
    st.header("Cleanups / Claim Waste / My Perks")
    status = st.selectbox("Show reports with status:", ["new", "claimed", "cleaned"])
    try:
        r = requests.get(API_URL+f"/reports?status={status}")
        if r.status_code == 200:
            reports = r.json()
            st.write(f"Total found: {len(reports)}")
            for rpt in reports:
                st.write(f"#{rpt['id']} - {rpt['description']} @ ({rpt['latitude']},{rpt['longitude']})", rpt["status"])
                if (rpt["status"]=="new" 
                    and st.session_state.user 
                    and st.session_state.user["role"]=="worker"):
                    if st.button(f"Claim this (ID: {rpt['id']})", key=rpt['id']):
                        rc = {"worker_id": st.session_state.user["user_id"]}
                        c = requests.patch(API_URL+f"/report/{rpt['id']}/claim", json=rc)
                        if c.status_code == 200:
                            st.success("Claimed!")
                        else:
                            st.error(f"Claim failed: {c.status_code}, {c.text}")
                if (rpt["status"]=="claimed" and st.session_state.user 
                    and st.session_state.user["role"]=="worker" 
                    and rpt["claimed_by"]==st.session_state.user["user_id"]):
                    cp = st.text_input(f"Cleaned photo link (ID: {rpt['id']})", key="pic"+str(rpt['id']))
                    if st.button(f"Mark Cleaned (ID: {rpt['id']})", key="clean"+str(rpt['id'])):
                        u = {"status":"cleaned","cleaned_photo":cp}
                        c = requests.patch(API_URL+f"/report/{rpt['id']}", json=u)
                        if c.status_code == 200:
                            st.success("Marked cleaned! Perk to be added.")
                        else:
                            st.error(f"Mark cleaned failed: {c.status_code}, {c.text}")
        else:
            st.error(f"Could not fetch reports: {r.status_code}, {r.text}")
    except Exception as e:
        st.error(f"Error fetching reports: {str(e)}")
    if st.session_state.user:
        st.write("Your Perks:", st.session_state.user.get('perks', 0))

# --- Tips and Waste Reduction
elif choice=="Waste Reduction Tips":
    st.header("Community & Admin Waste Reduction Tips")
    # Robust fetch
    try:
        r = requests.get(API_URL + "/tips")
        if r.status_code == 200:
            tips = r.json()
            # Preview the JSON for debug
            # st.write(tips)
            for t in tips:
                st.subheader(t["title"])
                st.write(t["description"])
                st.write("Category:", t["category"])
                st.caption(f"Likes: {t['likes']} | Created on {t['created_at']}")
        else:
            st.error(f"Could not fetch tips: {r.status_code}, {r.text}")
            tips = []
    except Exception as e:
        st.error(f"Failed to fetch tips: {str(e)}")
        tips = []
    st.write("---")
    st.subheader("Submit your tip:")
    if st.session_state.user:
        title = st.text_input("Tip title")
        desc = st.text_area("Tip description")
        cat = st.selectbox("Category", ["wet", "dry", "general"])
        photo = st.text_input("Photo (link, optional)")
        if st.button("Submit Tip"):
            try:
                r = requests.post(API_URL+"/tip", json={
                    "title": title,
                    "description": desc,
                    "category": cat,
                    "photo": photo,
                    "user_id": st.session_state.user["user_id"]
                })
                if r.status_code==200:
                    st.success("Tip submitted & pending moderation.")
                else:
                    st.error(f"Tip submission failed: {r.status_code}, {r.text}")
            except Exception as e:
                st.error(f"Tip submission error: {str(e)}")
    else:
        st.info("Login to share a tip.")

# --- Admin
elif choice=="Admin":
    st.header("Admin: Moderate Tips")
    try:
        r = requests.get(API_URL+"/tips")
        if r.status_code == 200:
            tips = r.json()
            for t in tips:
                if not t["approved"]:
                    st.write(f"{t['title']} :: {t['description']}")
                    if st.button(f"Approve: {t['id']}", key="approve"+str(t['id'])):
                        c = requests.patch(API_URL+f"/tip/{t['id']}/moderate", json={"approved":True})
                        if c.status_code == 200:
                            st.success("Tip Approved.")
                        else:
                            st.error(f"Approval failed: {c.status_code}, {c.text}")
        else:
            st.error(f"Could not fetch tips for admin: {r.status_code}, {r.text}")
    except Exception as e:
        st.error(f"Error fetching tips for admin: {str(e)}")