import streamlit as st

st.set_page_config(
    page_title="Ecommerce",
    page_icon="🛒",
    layout="wide"
)

# ---------------- HEADER ----------------

st.markdown("""
<div style="
background:#131921;
padding:15px;
border-radius:10px;
">
<h1 style="color:#ff9900;">
🛒 Ecommerce
</h1>
</div>
""", unsafe_allow_html=True)

# ---------------- MENU ----------------

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Login",
        "Register",
        "Products",
        "Address",
        "Payment",
        "Order Success",
        "My Orders",
        "Help Center"
    ]
)

# ---------------- HOME ----------------

if menu == "Home":

    st.title("Welcome Viniksan S")

    st.markdown("## 🔥 Today's Best Deals")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info("📱 iPhone 15 - 10% OFF")

    with c2:
        st.info("⌚ Smart Watch - 20% OFF")

    with c3:
        st.info("👟 Nike Shoes - 15% OFF")

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Mobiles", "25+")

    with col2:
        st.metric("Beauty", "30+")

    with col3:
        st.metric("Sports", "18+")

    with col4:
        st.metric("Fashion", "40+")

# ---------------- LOGIN ----------------

elif menu == "Login":

    st.title("Login")

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):
        st.success("Login Successful")

# ---------------- REGISTER ----------------

elif menu == "Register":

    st.title("Create Account")

    name = st.text_input("Full Name")

    email = st.text_input("Email Address")

    phone = st.text_input("Phone Number")

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Register"):

        if password == confirm:
            st.success("Account Created Successfully")
        else:
            st.error("Passwords do not match")

# ---------------- PRODUCTS ----------------

elif menu == "Products":

    st.title("🛍️ Featured Products")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📱 iPhone 15")
        st.write("₹79,999")
        st.button("Add To Cart", key="p1")

    with col2:
        st.subheader("⌚ Smart Watch")
        st.write("₹7,999")
        st.button("Add To Cart", key="p2")

    with col3:
        st.subheader("👟 Nike Shoes")
        st.write("₹4,999")
        st.button("Add To Cart", key="p3")

    st.markdown("---")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.subheader("💄 Makeup Kit")
        st.write("₹1,999")
        st.button("Add To Cart", key="p4")

    with col5:
        st.subheader("🏋 Sports Kit")
        st.write("₹3,499")
        st.button("Add To Cart", key="p5")

    with col6:
        st.subheader("👕 Fashion Jacket")
        st.write("₹2,999")
        st.button("Add To Cart", key="p6")

# ---------------- ADDRESS ----------------

elif menu == "Address":

    st.title("Delivery Address")

    st.text_input("Full Name", "Viniksan S")

    st.text_area(
        "Address",
        "Tamil Nadu, India"
    )

    st.text_input("Phone Number")

    if st.button("Save Address"):
        st.success("Address Saved Successfully")

# ---------------- PAYMENT ----------------

elif menu == "Payment":

    st.title("Payment")

    method = st.radio(
        "Select Payment Method",
        ["Cash On Delivery"]
    )

    if method:
        st.success("Cash On Delivery Selected")

# ---------------- ORDER SUCCESS ----------------

elif menu == "Order Success":

    st.title("Order Status")

    st.balloons()

    st.success("✅ Order Placed Successfully")

    st.write("Your order will be delivered soon.")

# ---------------- MY ORDERS ----------------

elif menu == "My Orders":

    st.title("📦 My Orders")

    st.success("Delivered")

    st.write("📱 iPhone 15")
    st.write("Order ID: ORD12345")

    st.markdown("---")

    st.success("Delivered")

    st.write("👟 Nike Shoes")
    st.write("Order ID: ORD12346")

# ---------------- HELP CENTER ----------------

elif menu == "Help Center":

    st.title("Help Center")

    st.write("Name: Viniksan S")
    st.write("Email: viniksanop@gmail.com")

    st.info("For support, contact us via email.")