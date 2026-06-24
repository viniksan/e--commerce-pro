import streamlit as st

st.set_page_config(
    page_title="Ecommerce Pro",
    page_icon="🛒",
    layout="wide"
)

# Session State Variables
if "cart" not in st.session_state:
    st.session_state.cart = 0

if "cart_items" not in st.session_state:
    st.session_state.cart_items = []

if "show_address" not in st.session_state:
    st.session_state.show_address = False

if "show_payment" not in st.session_state:
    st.session_state.show_payment = False

if "order_success" not in st.session_state:
    st.session_state.order_success = False 

    st.markdown("""
<style>

/* Animated Background */
.stApp{
    background: linear-gradient(
        -45deg,
        #0f2027,
        #203a43,
        #2c5364,
        #1e3c72
    );
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
}

/* Moving background animation */
@keyframes gradientBG{
    0%{
        background-position: 0% 50%;
    }
    50%{
        background-position: 100% 50%;
    }
    100%{
        background-position: 0% 50%;
    }
}

/* Header style */
.header-box{
    background: rgba(255,255,255,0.1);
    backdrop-filter: blur(15px);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 20px;
}

/* Sidebar style */
section[data-testid="stSidebar"]{
    background: rgba(0,0,0,0.35);
}

/* Button hover animation */
.stButton>button{
    border-radius: 10px;
    transition: 0.3s;
}

.stButton>button:hover{
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)

# ---------------- CART ----------------

if "cart" not in st.session_state:
    st.session_state.cart = 0
if "cart_items" not in st.session_state:
    st.session_state.cart_items = []    

# ---------------- HEADER ----------------

st.markdown("""
<div class='header-box'>
<h1 style='color:#ff9900;font-size:50px;'>
🛒 Ecommerce Pro
</h1>

<h3 style='color:white;'>
Welcome Viniksan S
</h3>

<p style='color:#cccccc;'>
Premium Online Shopping Experience
</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SEARCH ----------------

search = st.text_input("🔍 Search Products")

# ---------------- SIDEBAR ----------------

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Login",
        "Register",
        "Products",
        "Cart",
        "My Orders",
        "Help Center"
    ]
)

st.sidebar.success(f"🛒 Cart Items: {st.session_state.cart}")

# ---------------- HOME ----------------

if menu == "Home":

    st.title("🏠 Home")

    st.subheader("🔥 Today's Deals")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success("📱 iPhone 15 - 10% OFF")

    with c2:
        st.success("⌚ Smart Watch - 20% OFF")

    with c3:
        st.success("👟 Nike Shoes - 15% OFF")

    st.markdown("---")

    st.subheader("Top Categories")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📱 Mobiles", "25+")

    with col2:
        st.metric("💄 Beauty", "30+")

    with col3:
        st.metric("🏋 Sports", "18+")

    with col4:
        st.metric("👕 Fashion", "40+")

    st.markdown("---")

    st.subheader("⭐ Recommended Products")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info("📱 iPhone 15 - ₹79,999")

    with c2:
        st.info("💻 Gaming Laptop - ₹89,999")

    with c3:
        st.info("🎧 Headphones - ₹3,999")

# ---------------- LOGIN ----------------

elif menu == "Login":

    st.title("🔐 Login")

    st.text_input("Full Name")

    st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):
        st.success("Login Successful")

# ---------------- REGISTER ----------------

elif menu == "Register":

    st.title("📝 Register")

    st.text_input("Full Name")

    st.text_input("Phone Number")

    st.text_input(
        "Password",
        type="password"
    )

    if st.button("Register"):
        st.success("Account Created Successfully")

# ---------------- PRODUCTS ----------------

elif menu == "Products":

    st.title("🛍️ Products")

    products = [
        ("iPhone 15", "₹79,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=500"),
        ("Samsung S24", "₹69,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=500"),
        ("Gaming Laptop", "₹89,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?w=500"),
        ("Headphones", "₹3,999", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"),
        ("Smart Watch", "₹7,999", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500"),
        ("Nike Shoes", "₹4,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500"),
        ("Makeup Kit", "₹1,999", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=500"),
        ("Bluetooth Speaker", "₹2,499", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1589003077984-894e133dabab?w=500"),
        ("OnePlus 12", "₹54,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"),
        ("Adidas Shoes", "₹3,999", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500"),
        ("Power Bank", "₹1,799", "⭐⭐⭐⭐", "https://images.unsplash.com/photo-1609592806596-b43a6f0e2d9f?w=500"),
        ("Mechanical Keyboard", "₹1,999", "⭐⭐⭐⭐⭐", "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=500")
    ]

    for i in range(0, len(products), 3):

        cols = st.columns(3)

        for j in range(3):

            if i + j < len(products):

                name, price, rating, image = products[i + j]

                with cols[j]:

                    st.image(
                        image,
                        use_container_width=True
                    )

                    st.subheader(name)
                    st.write(price)
                    st.write(rating)

                    if st.button(
                        "🛒 Add To Cart",
                        key=name
                    ):
                        st.session_state.cart += 1

                        st.session_state.cart_items.append(
                            {
                                "name": name,
                                "price": price
                            }
                        )

                        st.success(
                            f"{name} added to cart!"
                        )
# ---------------- MY ORDERS ----------------
# ---------------- CART ----------------

elif menu == "Cart":

    st.title("🛒 Shopping Cart")

    if len(st.session_state.cart_items) == 0:
        st.warning("Your cart is empty.")

    else:

        st.subheader("Items in Cart")

        total = 0

        for item in st.session_state.cart_items:
            st.write(f"📦 {item['name']} - {item['price']}")

            price_number = int(
                item["price"]
                .replace("₹", "")
                .replace(",", "")
            )

            total += price_number

        st.markdown("---")
        st.subheader(f"Total Amount: ₹{total:,}")

        # STEP 1
        if st.button("Proceed to Address"):
            st.session_state.show_address = True

        # STEP 2
        if st.session_state.get("show_address", False):

            st.markdown("---")
            st.title("🏠 Delivery Address")

            fullname = st.text_input("Full Name")
            address = st.text_area("Address")
            phone = st.text_input("Phone Number")

            if st.button("Continue to Payment"):
                st.session_state.show_payment = True

        # STEP 3
        if st.session_state.get("show_payment", False):

            st.markdown("---")
            st.title("💳 Payment Method")

            payment_method = st.radio(
                "Select Payment Method",
                ["Cash On Delivery"]
            )

            if st.button("Place Order"):
                st.session_state.order_success = True

        # STEP 4
        if st.session_state.get("order_success", False):

            st.markdown("---")
            st.balloons()

            st.success("✅ Order Placed Successfully")

            st.write("Payment Method: Cash On Delivery")
            st.write("Order Status: Confirmed")
            st.write("Estimated Delivery: 3 Days")

# ---------------- ADDRESS ----------------

elif menu == "Address":

    st.title("🏠 Delivery Address")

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

    st.title("💳 Payment")

    st.radio(
        "Select Payment Method",
        ["Cash On Delivery"]
    )

    st.success("Cash On Delivery Available")

# ---------------- ORDER SUCCESS ----------------

elif menu == "Order Success":

    st.title("✅ Order Status")

    st.balloons()

    st.success("Order Placed Successfully")

    st.write("Estimated Delivery: 3 Days")
    st.write("Payment Method: Cash On Delivery")

# ---------------- HELP CENTER ----------------

elif menu == "Help Center":

    st.title("📞 Help Center")

    st.write("Name: Viniksan S")
    st.write("Email: viniksanop@gmail.com")

    st.info("For support, contact us through email.")

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption("© 2026 Ecommerce Pro | Developed by Viniksan S")