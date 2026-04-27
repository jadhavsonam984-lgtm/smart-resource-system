import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

# ================= CONFIG =================
st.set_page_config(page_title="Smart Resource System", layout="wide")

# ================= LOAD DATA =================
df = pd.read_csv("smart_resource_dataset.csv")
model = pickle.load(open("model.pkl", "rb"))

# ================= SIDEBAR =================
menu = st.sidebar.radio("Navigation", ["📊 Dashboard", "🔐 Control Panel"])


# ================= DASHBOARD =================
if menu == "📊 Dashboard":

    st.title("🌍 Smart Resource Dashboard")

    st.subheader("📊 National Resource Overview (With Units)")

    col1, col2, col3 = st.columns(3)

    # ---------------- AVERAGE VALUES ----------------
    with col1:
        st.metric("⛽ Fuel Demand", f"{int(df['fuel_demand'].mean())} Liters")
        st.metric("⛽ Fuel Supply", f"{int(df['fuel_supply'].mean())} Liters")
        st.metric("⛽ Fuel Produced", f"{int(df['fuel_produced'].mean())} Liters")

    with col2:
        st.metric("⚡ Electricity Demand", f"{int(df['electricity_demand'].mean())} MW")
        st.metric("⚡ Electricity Supply", f"{int(df['electricity_supply'].mean())} MW")
        st.metric("⚡ Electricity Produced", f"{int(df['electricity_produced'].mean())} MW")

    with col3:
        st.metric("🔥 Gas Demand", f"{int(df['gas_demand'].mean())} m³")
        st.metric("🔥 Gas Supply", f"{int(df['gas_supply'].mean())} m³")
        st.metric("🔥 Gas Produced", f"{int(df['gas_produced'].mean())} m³")

    st.divider()

    # ---------------- CHART ----------------
    chart_df = pd.DataFrame({
        "Category": ["Fuel", "Electricity", "Gas"],
        "Demand": [
            df["fuel_demand"].mean(),
            df["electricity_demand"].mean(),
            df["gas_demand"].mean()
        ],
        "Supply": [
            df["fuel_supply"].mean(),
            df["electricity_supply"].mean(),
            df["gas_supply"].mean()
        ],
        "Production": [
            df["fuel_produced"].mean(),
            df["electricity_produced"].mean(),
            df["gas_produced"].mean()
        ]
    })

    fig = px.bar(chart_df, x="Category", y=["Demand", "Supply", "Production"],
                 barmode="group", title="Resource Analysis")

    st.plotly_chart(fig, use_container_width=True)
    # ---------------- RISK PIE CHART ----------------
    st.subheader("⚠️ Risk Distribution")

    fig2 = px.pie(df, names="risk_score", title="System Risk Levels")
    st.plotly_chart(fig2, use_container_width=True)



# ================= CONTROL PANEL =================
else:

    st.title("🔐 Government Control Center")

    # ---------------- LOGIN ----------------
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:

        st.subheader("👤 Admin Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == "admin" and password == "admin":
                st.session_state.logged_in = True
                st.success("Login Successful ✅")
                st.rerun()
            else:
                st.error("Invalid Credentials ❌")

    # ---------------- AFTER LOGIN ----------------
    else:

        st.success("🟢 Access Granted")

        col1, col2, col3 = st.columns(3)

        with col1:
            fuel_d = st.number_input("Fuel Demand (Liters)", 200, 600, 400)
            fuel_s = st.number_input("Fuel Supply (Liters)", 200, 700, 420)
            fuel_p = st.number_input("Fuel Produced (Liters)", 200, 800, 500)

        with col2:
            elec_d = st.number_input("Electricity Demand (MW)", 500, 1500, 900)
            elec_s = st.number_input("Electricity Supply (MW)", 500, 1600, 950)
            elec_p = st.number_input("Electricity Produced (MW)", 500, 2000, 1200)

        with col3:
            gas_d = st.number_input("Gas Demand (m³)", 300, 900, 600)
            gas_s = st.number_input("Gas Supply (m³)", 300, 1000, 650)
            gas_p = st.number_input("Gas Produced (m³)", 300, 1200, 700)

        st.divider()

        # ---------------- STOP BUTTON ----------------
        if st.button("🛑 STOP & OPTIMIZE SYSTEM"):

            input_data = [[
                fuel_d, fuel_s, fuel_p,
                elec_d, elec_s, elec_p,
                gas_d, gas_s, gas_p
            ]]

            prediction = model.predict(input_data)[0]

            fuel_saved = max(0, fuel_s - fuel_d)
            elec_saved = max(0, elec_s - elec_d)
            gas_saved = max(0, gas_s - gas_d)

            total_saved = fuel_saved + elec_saved + gas_saved

            st.markdown("## 📊 System Report")

            col1, col2 = st.columns(2)

            with col1:
                if prediction == 0:
                    st.success("✅ System Stable")
                elif prediction == 1:
                    st.warning("⚠️ Moderate Risk")
                else:
                    st.error("🚨 High Risk")

            with col2:
                st.info(f"💡 Total Resources Saved: {total_saved} Units")

            st.markdown("### 📦 Resource Breakdown (With Units)")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("⛽ Fuel Saved", f"{fuel_saved} Liters")

            with col2:
                st.metric("⚡ Electricity Saved", f"{elec_saved} MW")

            with col3:
                st.metric("🔥 Gas Saved", f"{gas_saved} m³")
            st.markdown("### 📌 Allocation of Saved Resources")

            st.write("🏥 Hospitals - Emergency Power")
            st.write("🌾 Agriculture - Irrigation Support")
            st.write("🚨 Disaster Zones - Crisis Management")
            st.write("🪖 Defense Sector - Strategic Allocation")