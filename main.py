import streamlit as st
import urllib.parse

# 1. Page Configuration
st.set_page_config(page_title="DealScout", page_icon="🔍", layout="centered")

# 2. Advanced WhatsApp Style UI Design
st.markdown("""
<style>
th, td, div, p, span, input { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
.brand-header { background-color: #00a884 !important; padding: 24px; border-radius: 12px; color: white !important; text-align: center; margin-bottom: 24px; }
.brand-header h1 { color: white !important; margin: 0; font-size: 32px; font-weight: 700; }
.brand-header p { color: #e7fedc !important; margin: 5px 0 0 0; }
.stTextInput div div input { border-radius: 24px !important; background-color: #f0f2f5 !important; }
.deal-card { background-color: #ffffff; border-radius: 12px; padding: 18px; margin-bottom: 12px; border-left: 5px solid #00a884; box-shadow: 0 1px 3px rgba(0,0,0,0.1); position: relative; }
.store-badge { background-color: #e7fedc; color: #111b21; padding: 4px 10px; border-radius: 12px; font-size: 12px; font-weight: 600; display: inline-block; text-transform: uppercase; }
.product-title { font-size: 17px; font-weight: 600; color: #111b21; margin-top: 8px; }
.price-container { display: flex; align-items: center; gap: 12px; margin-top: 5px; }
.sale-price { font-size: 22px; font-weight: 700; color: #ea4335; }
.original-price { font-size: 15px; color: #8696a0; text-decoration: line-through; }
.discount-tag { background-color: #ffebe9; color: #ea4335; padding: 3px 8px; border-radius: 6px; font-size: 13px; font-weight: 700; }
.timer-badge { color: #ea4335; font-size: 13px; font-weight: 600; margin-top: 5px; display: block; }
.stButton>button { background-color: #00a884 !important; color: white !important; border-radius: 24px !important; font-weight: 600; }
.map-link { display: inline-block; background-color: #f0f2f5; color: #1d2d35 !important; padding: 6px 14px; border-radius: 16px; font-size: 13px; font-weight: 600; text-decoration: none; margin-top: 8px; border: 1px solid #cbd5e1; }
.map-link:hover { background-color: #e2e8f0; }
.popup-box { background-color: #f0f2f5; padding: 20px; border-radius: 12px; border: 1px solid #dee2e6; text-align: center; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

# State Control
if "started" not in st.session_state:
    st.session_state.started = False
if "location_allowed" not in st.session_state:
    st.session_state.location_allowed = None
if "favorites" not in st.session_state:
    st.session_state.favorites = {}

# App Title Header
st.markdown('<div class="brand-header"><h1>DealScout</h1><p>Find local sales near you</p></div>', unsafe_allow_html=True)

# Fixed Database (에러 났던 6번 줄 완벽하게 수정 완료)
DEALS_DATABASE = [
    {"id": 1, "store": "IKEA", "item": "Modern Ergonomic Office Chair", "sale": 49.99, "orig": 89.99, "pct": 44, "end": "Ends in 4 hours!"},
    {"id": 2, "store": "Target", "item": "Essential Plastic College Desk Chair", "sale": 15.00, "orig": 25.00, "pct": 40, "end": "Ends tonight at 11:59 PM"},
    {"id": 3, "store": "Walmart", "item": "High-Back Leather Gaming Chair", "sale": 89.99, "orig": 149.99, "pct": 40, "end": "Ends in 2 days"},
    {"id": 4, "store": "Target", "item": "Room Essentials Wooden Computer Desk", "sale": 45.00, "orig": 75.00, "pct": 40, "end": "Ends tonight at 11:59 PM"},
    {"id": 5, "store": "IKEA", "item": "LINNMON / ADILS Minimalist White Desk", "sale": 29.99, "orig": 49.99, "pct": 40, "end": "Ends in 3 days"},
    {"id": 6, "store": "Best Buy", "item": "4K Ultra HD Smart Gaming Monitor", "sale": 199.99, "orig": 299.99, "pct": 33, "end": "Deal of the Day - 6 hours left!"},
    {"id": 7, "store": "Costco Wholesale", "item": "Frito-Lay Variety Pack Snacks (54 count)", "sale": 14.99, "orig": 21.99, "pct": 31, "end": "Member Deal - Ends Sunday"},
    {"id": 8, "store": "Walmart", "item": "Hershey's Chocolate Candy Variety Snack Box", "sale": 9.98, "orig": 14.98, "pct": 33, "end": "Limited time offer"}
]

# STEP 1: START BUTTON
if not st.session_state.started:
    st.markdown("<div style='text-align: center; margin-top: 40px;'>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #111b21; margin-bottom: 20px;'>Welcome to DealScout</h3>", unsafe_allow_html=True)
    if st.button("🚀 START DEAL SCOUTING", use_container_width=True):
        st.session_state.started = True
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# STEP 2: LOCATION POPUP
elif st.session_state.started and st.session_state.location_allowed is None:
    st.markdown("""
    <div class="popup-box">
        <h4 style='margin-top:0; color:#111b21;'>📍 Location Access Request</h4>
        <p style='color:#667781; font-size:14px;'>DealScout wants to use your device's current location to track down local deals near you. Allow access?</p>
    </div>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("👍 Allow (Yes)", use_container_width=True):
            st.session_state.location_allowed = True
            st.rerun()
    with col2:
        if st.button("👎 Deny (No)", use_container_width=True):
            st.session_state.location_allowed = False
            st.rerun()

# STEP 3: MAIN APP INTERFACE
else:
    if st.button("↩️ Reset App", use_container_width=False):
        st.session_state.started = False
        st.session_state.location_allowed = None
        st.rerun()
        
    if st.session_state.location_allowed is True:
        user_location = "Aliso Viejo, CA"
        st.success(f"📍 Location status: Connected via GPS ({user_location})")
    else:
        st.warning("⚠️ Location access denied. Enter your region manually.")
        user_location = st.text_input("🏙️ Enter City Name or ZIP Code", value="Aliso Viejo")

    st.write("---")
    
    # 🌟 찜 목록 필터링 스위치
    show_favs_only = st.checkbox("❤️ Show My Saved Favorites Only")
    
    if show_favs_only:
        results = [d for d in DEALS_DATABASE if st.session_state.favorites.get(d["id"], False)]
        st.markdown(f'<p style="color: #00a884; font-weight: 600; margin-top:10px;">❤️ Your Saved Favorites ({len(results)} items):</p>', unsafe_allow_html=True)
        if not results:
            st.info("You haven't saved any deals yet. Go back and add to favorites!")
    else:
        search_query = st.text_input("", placeholder="Search stores or items (e.g., chair, desk, walmart)")
        results = []
        if search_query:
            query = search_query.strip().lower()
            results = [d for d in DEALS_DATABASE if query in d["store"].lower() or query in d["item"].lower()]
            
            if results:
                sort_option = st.selectbox("Sort deals by:", ["Highest Discount", "Lowest Price"])
                if sort_option == "Highest Discount":
                    results = sorted(results, key=lambda x: x["pct"], reverse=True)
                elif sort_option == "Lowest Price":
                    results = sorted(results, key=lambda x: x["sale"])
                st.markdown(f'<p style="color: #8696a0; font-weight: 600; margin-top:15px;">✨ Found {len(results)} deals:</p>', unsafe_allow_html=True)
            else:
                st.info(f"No exact match for '{search_query}'. Try searching 'chair' or 'desk'!")

    # Card Render Loop
    if results:
        for deal in results:
            map_link_query = f"{deal['store']} near {user_location}"
            encoded_query = urllib.parse.quote(map_link_query)
            google_maps_url = f"https://www.google.com/maps/search/?api=1&query={encoded_query}"
            
            is_fav = st.session_state.favorites.get(deal["id"], False)
            fav_icon = "❤️ Favorited" if is_fav else "🤍 Add to Favorites"
            
            st.markdown(f"""
            <div class="deal-card">
                <span class="store-badge">{deal['store']}</span>
                <div class="product-title">{deal['item']}</div>
                <div class="price-container">
                    <span class="sale-price">${deal['sale']:.2f}</span>
                    <span class="original-price">${deal['orig']:.2f}</span>
                    <span class="discount-tag">{deal['pct']}% OFF</span>
                </div>
                <span class="timer-badge">⏰ {deal['end']}</span>
                <a href="{google_maps_url}" target="_blank" class="map-link">📍 View Store on Google Maps ➡️</a>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(fav_icon, key=f"fav_{deal['id']}"):
                st.session_state.favorites[deal["id"]] = not is_fav
                st.rerun()
            st.write("")
