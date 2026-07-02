import streamlit as st

st.set_page_config(
    page_title="Owner Administration Panel",
    page_icon="🔑",
    layout="wide"
)

st.markdown("""
    <style>
    .stApp {
        background-color: #ffffff !important;
        color: #1e293b !important;
    }
    h1, h2, h3, h4, h5, h6, p, label, span {
        color: #1e293b !important;
    }
    .admin-header {
        background: linear-gradient(135deg, #0f172a, #1e293b);
        color: #ffffff;
        padding: 25px;
        border-radius: 12px;
        margin-bottom: 25px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="admin-header">
        <h2 style="color: #ffffff !important;">🏢 SAAD Real Estate - Owner Operations Centre</h2>
        <p style="color: #94a3b8 !important; margin: 0;">Monitor sold properties, monthly rentals, and client clearing steps.</p>
    </div>
""", unsafe_allow_html=True)

st.write("### System Authentication")
username = st.text_input("Admin Username:", placeholder="Enter your username")
password = st.text_input("Admin Password:", type="password", placeholder="Enter your password")

if username == "admin" and password == "admin123":
    st.success("🔓 Dashboard unlocked successfully. Welcome, System Owner!")
    st.write("---")
    st.write("### 📥 Closed Client Transactions & Bookings")
    
    if 'orders' not in st.session_state or len(st.session_state.orders) == 0:
        st.info("No incoming closed transactions found in the logs yet.")
    else:
        for order in st.session_state.orders:
            operation_tag = "🛍️ PURCHASE" if order['type'] == "For Sale" else "🔑 RENTAL"
            with st.expander(f"📋 {operation_tag} - Ref #{order['id']} [{order['name']}]"):
                st.write(f"🏢 **Property Name:** {order['property']}")
                st.write(f"👤 **Acquirer Name:** {order['name']}")
                st.write(f"📞 **Contact Line:** {order['phone']}")
                st.write(f"💳 **Payment Selected:** {order['payment']}")
else:
    if username or password:
        st.error("❌ Unauthorized access! Please enter correct owner credentials.")