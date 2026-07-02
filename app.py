import streamlit as st
import os

# إعدادات المتصفح الأساسية
st.set_page_config(
    page_title="SAAD Real Estate Kigali",
    page_icon="🏢",
    layout="wide"
)

# تثبيت المظهر الاحترافي ومنع التداخل مع الوضع الداكن
st.markdown("""
    <style>
    .stApp {
        background-color: #ffffff !important;
        color: #1e293b !important;
    }
    h1, h2, h3, h4, h5, h6, p, label, span {
        color: #1e293b !important;
    }
    
    /* شريط التواصل العلوي */
    .top-contact-bar {
        background-color: #0f172a;
        padding: 10px 30px;
        border-radius: 8px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 20px;
    }
    .contact-info {
        color: #f8fafc !important;
        font-size: 14px;
    }
    .contact-info span {
        color: #f8fafc !important;
        margin-right: 20px;
    }
    
    /* تصميم شعار واجهة الشركة الجديد والعصري */
    .brand-container {
        display: flex;
        align-items: center;
        gap: 15px;
        margin-bottom: 25px;
    }
    .brand-logo {
        background: linear-gradient(135deg, #1e3a8a, #3b82f6);
        color: #ffffff !important;
        padding: 12px 18px;
        border-radius: 12px;
        font-size: 26px;
        font-weight: bold;
        box-shadow: 0 4px 10px rgba(59, 130, 246, 0.3);
    }
    .brand-name {
        font-size: 32px;
        font-weight: 800;
        color: #0f172a !important;
        letter-spacing: -0.5px;
    }
    .brand-tagline {
        font-size: 14px;
        color: #64748b !important;
        margin-top: -5px;
    }
    
    /* صناديق العقارات */
    .property-box {
        background-color: #f8fafc;
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin-bottom: 30px;
        box-shadow: 0 1px 3px 0 rgb(0 0 0 / 0.1);
    }
    
    /* شارات الحالة الملونة */
    .badge-available {
        background-color: #dcfce7;
        color: #16a34a !important;
        padding: 5px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 14px;
    }
    .badge-sold {
        background-color: #fee2e2;
        color: #dc2626 !important;
        padding: 5px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 14px;
    }
    .badge-rented {
        background-color: #e0f2fe;
        color: #0369a1 !important;
        padding: 5px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 14px;
    }
    </style>
""", unsafe_allow_html=True)

# 🏢 [1] شريط بيانات التواصل العلوي الوهمي
st.markdown("""
    <div class="top-contact-bar">
        <div class="contact-info">
            <span>📞 <b>Phone:</b> +250 788 123 456</span>
            <span>✉️ <b>Email:</b> info@saadrealestate.rw</span>
        </div>
        <div class="contact-info">
            <span>🌐 <b>Socials:</b> @SAAD_RealEstate</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# 🏛️ [2] لوقو الشركة الجديد (لوقو هندسي مدمج بالـ CSS بدلاً من المفتاح)
st.markdown("""
    <div class="brand-container">
        <div class="brand-logo">🏢✨</div>
        <div>
            <div class="brand-name">SAAD Real Estate Kigali</div>
            <div class="brand-tagline">Premium Properties & Luxury Living Solutions in Rwanda</div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.write("---")

# 3. قاعدة البيانات الجلسية (Session State) لدعم التحديث الفوري للحالات
if 'estates' not in st.session_state:
    st.session_state.estates = [
        {
            "id": 1,
            "title": "Luxury Royal Villa",
            "location": "Nyarutarama, Kigali",
            "purpose": "For Sale", # عقار للبيع
            "price": "250,000 $",
            "is_available": True,
            "desc": "Stunning high-end luxury villa. Features 5 master bedrooms, a private swimming pool, a spacious green garden, and a top-tier security system.",
            "image": "images/villa.png.jpg"
        },
        {
            "id": 2,
            "title": "Modern Fully Furnished Apartment",
            "location": "Kimihurura, Kigali",
            "purpose": "For Rent", # عقار للإيجار الأول
            "price": "1,200 $ / Month",
            "is_available": True,
            "desc": "Beautiful modern apartment inside Kigali. Fully optimized layout, stylish modern furniture, private secure parking lot, and high-speed fiber internet.",
            "image": "images/apartment.png.jpg"
        },
        {
            "id": 3,
            "title": "Cozy Studio Apartment",
            "location": "Remera, Kigali",
            "purpose": "For Rent", # عقار للإيجار الثاني
            "price": "600 $ / Month",
            "is_available": True,
            "desc": "An elegant and compact studio apartment layout. Smart utilization of space with modern finishes, perfect for students and young professionals.",
            "image": "images/studio.png.jpg"
        }
    ]

if 'orders' not in st.session_state:
    st.session_state.orders = []

# قائمة الفلترة الجانبية
st.sidebar.header("Filter Properties")
filter_purpose = st.sidebar.selectbox("Select Deal Type:", ["All Properties", "For Sale", "For Rent"])

filtered_estates = st.session_state.estates
if filter_purpose != "All Properties":
    filtered_estates = [e for e in st.session_state.estates if e["purpose"] == filter_purpose]

# 4. حلقة عرض العقارات والتحكم بديناميكية البيع والإيجار
for idx, estate in enumerate(filtered_estates):
    st.markdown('<div class="property-box">', unsafe_allow_html=True)
    col1, col2 = st.columns([1.2, 1.3])
    
    with col1:
        if os.path.exists(estate['image']):
            st.image(estate['image'], use_container_width=True)
        else:
            st.warning(f"📷 Photo file not detected at: {estate['image']}")
            
    with col2:
        st.write(f"### {estate['title']}")
        
        # تحديد عرض الشارة الملونة بناءً على توفر العقار أو بيعه/إيجاره تلقائياً
        if estate['is_available']:
            st.markdown(f'<span class="badge-available">🟢 Available ({estate["purpose"]})</span>', unsafe_allow_html=True)
        else:
            if estate['purpose'] == "For Sale":
                st.markdown('<span class="badge-sold">🔴 SOLD</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="badge-rented">🔵 RENTED</span>', unsafe_allow_html=True)
                
        st.write(f"📍 **Location Area:** {estate['location']}")
        st.write(f"💵 **Price / Rate:** {estate['price']}")
        st.write(f"📝 **About this property:** {estate['desc']}")
        
        st.write("")
        
        # إذا كان العقار متاحاً، نظهر استمارة الطلب، وإذا تم حشره يختفي النموذج تلقائياً
        if estate['is_available']:
            show_booking = st.checkbox("👉 Request Purchase or Rent this property", key=f"chk_{estate['id']}_{idx}")
            
            if show_booking:
                st.write("---")
                st.write("### 📩 Client Inquiry & Payment Form")
                with st.form(key=f"form_{estate['id']}_{idx}", clear_on_submit=True):
                    client_name = st.text_input("Full Name:", key=f"name_{estate['id']}_{idx}")
                    client_phone = st.text_input("Phone Number:", key=f"phone_{estate['id']}_{idx}")
                    
                    payment_method = st.selectbox(
                        "Preferred Payment Gateway Options:", 
                        ["Bank Transfer (Bank of Kigali)", "Mobile Money (MoMo)", "Credit / Debit Card Verification"],
                        key=f"pay_{estate['id']}_{idx}"
                    )
                    
                    submit_btn = st.form_submit_button("Confirm and Send Application")
                    
                    if submit_btn:
                        if not client_name or not client_phone:
                            st.error("❌ Please provide both your name and phone number.")
                        else:
                            # 1. حفظ الطلب في قائمة المالك
                            st.session_state.orders.append({
                                "id": len(st.session_state.orders) + 1,
                                "property": estate['title'],
                                "name": client_name,
                                "phone": client_phone,
                                "payment": payment_method,
                                "type": estate['purpose']
                            })
                            
                            # 2. التحديث البرمجي الفوري لحالة العقار داخل الـ Session لمنع الشراء المزدوج
                            estate['is_available'] = False
                            
                            st.success(f"🎉 Success! Your request has been recorded. This property status is now updated.")
                            st.rerun() # إعادة تحميل خفيفة لتحديث الشارات فوراً أمام العميل
        else:
            st.warning("🔒 This property is no longer accepting inquiries as the transaction is completed.")
            
    st.markdown('</div>', unsafe_allow_html=True)