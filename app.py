import json
import uuid
from pathlib import Path
from PIL import Image
import streamlit as st

st.set_page_config(
    page_title="NOIR — Curated Luxury Marketplace",
    page_icon="🖤",
    layout="wide",
)

FREE_SHIPPING_THRESHOLD = 5000
ORDER_STEPS = ["Placed", "Packed", "Shipped", "Delivered"]
DATA_PATH = Path(__file__).parent / "data" / "products.json"

DEFAULT_PRODUCTS = [
    {
        "id": "noir-001",
        "name": "Obsidian Wool Overcoat",
        "category": "Outerwear",
        "price": 12490,
        "old_price": 15990,
        "rating": 4.9,
        "stock": 4,
        "tag": "Editorial Drop",
        "sizes": ["S", "M", "L", "XL"],
        "image": "https://images.unsplash.com/photo-1539533018447-63fcce2678e3?auto=format&fit=crop&w=900&q=80",
        "description": "Double-breasted tailored silhouette crafted from heavyweight brushed wool blend with satin lining and sharp notch lapels."
    },
    {
        "id": "noir-002",
        "name": "Monolith Leather Moto Jacket",
        "category": "Outerwear",
        "price": 14990,
        "old_price": 18500,
        "rating": 4.9,
        "stock": 3,
        "tag": "Limited",
        "sizes": ["S", "M", "L", "XL"],
        "image": "https://images.unsplash.com/photo-1551028719-00167b16eac5?auto=format&fit=crop&w=900&q=80",
        "description": "Supple matte full-grain calfskin jacket with gunmetal asymmetrical zip hardware and articulated sleeves."
    },
    {
        "id": "noir-003",
        "name": "Vanguard Oversized Heavy Tee",
        "category": "Essentials",
        "price": 2490,
        "old_price": 3200,
        "rating": 4.8,
        "stock": 18,
        "tag": "Bestseller",
        "sizes": ["S", "M", "L", "XL"],
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=900&q=80",
        "description": "320 GSM combed organic cotton jersey with dropped shoulders, structured rib collar, and garment-dyed charcoal finish."
    },
    {
        "id": "noir-004",
        "name": "Aether Sculpted Knit Sweater",
        "category": "Essentials",
        "price": 4890,
        "old_price": 5990,
        "rating": 4.7,
        "stock": 9,
        "tag": "New",
        "sizes": ["S", "M", "L", "XL"],
        "image": "https://images.unsplash.com/photo-1614975059251-992f11792b9f?auto=format&fit=crop&w=900&q=80",
        "description": "Fine-gauge merino-cashmere rib knit engineered for thermal balance and minimalist drape."
    },
    {
        "id": "noir-005",
        "name": "Eclipse Lug-Sole Chelsea Boots",
        "category": "Footwear",
        "price": 8990,
        "old_price": 11490,
        "rating": 4.9,
        "stock": 5,
        "tag": "Trending",
        "sizes": ["40", "41", "42", "43", "44"],
        "image": "https://images.unsplash.com/photo-1638247025967-b4e38f787b76?auto=format&fit=crop&w=900&q=80",
        "description": "Water-resistant matte calf leather upper paired with an architectural Vibram-inspired vulcanized lug sole."
    },
    {
        "id": "noir-006",
        "name": "Stratos Minimalist Court Sneakers",
        "category": "Footwear",
        "price": 6790,
        "old_price": 8200,
        "rating": 4.8,
        "stock": 12,
        "tag": "New",
        "sizes": ["40", "41", "42", "43", "44"],
        "image": "https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=900&q=80",
        "description": "Low-profile Italian nappa leather sneaker with tonal waxed laces and memory-foam insole."
    },
    {
        "id": "noir-007",
        "name": "Chronos Matte Black Automatic Watch",
        "category": "Accessories",
        "price": 16490,
        "old_price": 19990,
        "rating": 5.0,
        "stock": 2,
        "tag": "Collector",
        "sizes": ["One Size"],
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80",
        "description": "40mm brushed PVD titanium case, sapphire crystal glass, and Swiss-grade automatic movement with 50m water resistance."
    },
    {
        "id": "noir-008",
        "name": "Solstice Acetate Sculpted Sunglasses",
        "category": "Accessories",
        "price": 3890,
        "old_price": 4990,
        "rating": 4.7,
        "stock": 14,
        "tag": "Trending",
        "sizes": ["One Size"],
        "image": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?auto=format&fit=crop&w=900&q=80",
        "description": "Hand-polished Mazzucchelli cellulose acetate frame with UV400 polarized smoky gradient lenses."
    },
    {
        "id": "noir-009",
        "name": "Nocturne Oud & Smoked Cedar EDP",
        "category": "Fragrance",
        "price": 5490,
        "old_price": 6800,
        "rating": 4.9,
        "stock": 6,
        "tag": "Signature",
        "sizes": ["50ml", "100ml"],
        "image": "https://images.unsplash.com/photo-1594035910387-fea47794261f?auto=format&fit=crop&w=900&q=80",
        "description": "100ml Eau de Parfum. Top notes of black cardamom and bergamot layered over aged oud wood, ambergris, and vetiver."
    },
    {
        "id": "noir-010",
        "name": "Kuro Studio Wireless ANC Headphones",
        "category": "Tech",
        "price": 13990,
        "old_price": 16990,
        "rating": 4.9,
        "stock": 3,
        "tag": "Tech Luxe",
        "sizes": ["One Size"],
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80",
        "description": "Anodized aluminum earcups with hybrid adaptive noise cancellation, lossless USB-C audio, and 48-hour battery endurance."
    }
]


def format_inr(amount: int) -> str:
    return f"₹{amount:,}"


@st.cache_data
def load_products():
    if DATA_PATH.exists():
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_PRODUCTS


if "products" not in st.session_state:
    st.session_state.products = load_products()
if "cart" not in st.session_state:
    st.session_state.cart = []
if "wishlist" not in st.session_state:
    st.session_state.wishlist = []
if "orders" not in st.session_state:
    st.session_state.orders = []
if "user" not in st.session_state:
    st.session_state.user = None

st.markdown(
    """
    <style>
        .stApp {
            background: radial-gradient(circle at 15% 0%, rgba(230, 213, 184, 0.08), transparent 35%), #090909;
            color: #F5F5F3;
        }
        .hero-box {
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            padding: 28px 32px;
            background: linear-gradient(135deg, rgba(23, 23, 27, 0.95), rgba(12, 12, 14, 0.98));
            margin-bottom: 18px;
        }
        .hero-eyebrow {
            font-size: 11px;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            color: #E6D5B8;
            margin-bottom: 8px;
        }
        .hero-title {
            font-family: Georgia, serif;
            font-size: 2.3rem;
            line-height: 1.1;
            margin-bottom: 10px;
            color: #F5F5F3;
        }
        .hero-sub {
            color: #A5A5AC;
            font-size: 0.98rem;
            max-width: 720px;
        }
        .price-tag {
            font-size: 1.15rem;
            font-weight: 700;
            color: #F5F5F3;
        }
        .old-price {
            text-decoration: line-through;
            color: #888890;
            font-size: 0.88rem;
            margin-left: 8px;
        }
        .discount-pill {
            display: inline-block;
            background: rgba(112, 193, 150, 0.16);
            color: #70C196;
            border: 1px solid rgba(112, 193, 150, 0.35);
            padding: 2px 8px;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
            margin-left: 8px;
        }
        .stock-warn {
            color: #E56B6F;
            font-size: 0.8rem;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

top_left, top_right = st.columns([3, 1])
with top_left:
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-eyebrow">NOIR ATELIER · CURATED MARKETPLACE</div>
            <div class="hero-title">Architectural Silhouettes in Obsidian.</div>
            <div class="hero-sub">
                Explore minimalist outerwear, sculpted essentials, horology, and virtual garment preview—deployed directly on Streamlit Community Cloud.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with top_right:
    bag_count = sum(item["qty"] for item in st.session_state.cart)
    bag_total = sum(item["price"] * item["qty"] for item in st.session_state.cart)
    st.metric("Bag Items", bag_count)
    st.metric("Bag Subtotal", format_inr(bag_total))

with st.sidebar:
    st.header("🖤 NOIR Bag & Account")

    remaining = max(0, FREE_SHIPPING_THRESHOLD - bag_total)
    progress = min(1.0, bag_total / FREE_SHIPPING_THRESHOLD) if FREE_SHIPPING_THRESHOLD else 1.0
    if remaining == 0 and bag_total > 0:
        st.success("Complimentary Express Shipping unlocked!")
    else:
        st.caption(f"Add **{format_inr(remaining)}** more for Free Express Shipping")
    st.progress(progress)

    st.divider()

    st.subheader(f"Shopping Bag ({bag_count})")
    if not st.session_state.cart:
        st.info("Your bag is empty. Add any piece from the catalog.")
    else:
        for idx, item in enumerate(st.session_state.cart):
            c1, c2 = st.columns([3, 1])
            with c1:
                st.write(f"**{item['name']}** ({item['size']})")
                st.caption(f"{format_inr(item['price'])} × {item['qty']} = {format_inr(item['price'] * item['qty'])}")
            with c2:
                if st.button("✕", key=f"rm_{idx}"):
                    st.session_state.cart.pop(idx)
                    st.rerun()

        st.markdown(f"**Total: {format_inr(bag_total)}**")

        with st.form("cod_checkout_form"):
            st.markdown("**Cash on Delivery (COD) Checkout**")
            cust_name = st.text_input("Full Name", value=st.session_state.user["name"] if st.session_state.user else "")
            phone = st.text_input("Phone Number")
            address = st.text_area("Delivery Address", height=70)
            place_order = st.form_submit_button("Place COD Order", use_container_width=True)
            if place_order:
                if not cust_name.strip() or not phone.strip() or not address.strip():
                    st.error("Please fill in name, phone, and address.")
                else:
                    order_obj = {
                        "order_id": f"NOIR-{str(uuid.uuid4())[:6].upper()}",
                        "customer": cust_name.strip(),
                        "phone": phone.strip(),
                        "address": address.strip(),
                        "items": list(st.session_state.cart),
                        "total": bag_total,
                        "status": "Placed",
                    }
                    st.session_state.orders.insert(0, order_obj)
                    st.session_state.cart = []
                    st.success(f"Order {order_obj['order_id']} confirmed!")
                    st.rerun()

    st.divider()

    st.subheader("Account")
    if st.session_state.user:
        st.success(f"Signed in as **{st.session_state.user['name']}** ({st.session_state.user['role']})")
        if st.button("Sign Out", use_container_width=True):
            st.session_state.user = None
            st.rerun()
    else:
        with st.form("demo_login"):
            acc_name = st.text_input("Your Name", placeholder="Anish Raj")
            acc_role = st.selectbox("Demo Role", ["customer", "admin"])
            if st.form_submit_button("Sign In", use_container_width=True):
                if acc_name.strip():
                    st.session_state.user = {"name": acc_name.strip(), "role": acc_role}
                    st.rerun()

tab_catalog, tab_tryon, tab_orders, tab_admin = st.tabs(
    ["🛍️ Catalog", "✨ Virtual Try-On", "📦 Orders", "🛠️ Add Product"]
)

with tab_catalog:
    categories = ["All", "Wishlist"] + sorted({p["category"] for p in st.session_state.products})
    f_col1, f_col2, f_col3 = st.columns([2, 1, 1])
    with f_col1:
        selected_cat = st.selectbox("Category", categories)
    with f_col2:
        search_q = st.text_input("Search pieces", placeholder="Coat, Watch, Boots...")
    with f_col3:
        sort_opt = st.selectbox("Sort by", ["Featured", "Price: Low to High", "Price: High to Low", "Top Rated"])

    items = list(st.session_state.products)
    if selected_cat == "Wishlist":
        items = [p for p in items if p["id"] in st.session_state.wishlist]
    elif selected_cat != "All":
        items = [p for p in items if p["category"] == selected_cat]

    if search_q.strip():
        q = search_q.lower().strip()
        items = [p for p in items if q in p["name"].lower() or q in p["category"].lower() or q in p.get("tag", "").lower()]

    if sort_opt == "Price: Low to High":
        items.sort(key=lambda x: x["price"])
    elif sort_opt == "Price: High to Low":
        items.sort(key=lambda x: x["price"], reverse=True)
    elif sort_opt == "Top Rated":
        items.sort(key=lambda x: x.get("rating", 0), reverse=True)

    st.caption(f"Showing {len(items)} curated pieces")

    if not items:
        st.info("No products match your current filter.")
    else:
        for row_start in range(0, len(items), 3):
            cols = st.columns(3)
            for offset, prod in enumerate(items[row_start : row_start + 3]):
                with cols[offset]:
                    st.image(prod["image"], use_container_width=True)
                    discount = 0
                    if prod.get("old_price") and prod["old_price"] > prod["price"]:
                        discount = round(((prod["old_price"] - prod["price"]) / prod["old_price"]) * 100)

                    st.caption(f"{prod['category'].upper()} · ★ {prod.get('rating', 4.8)} · {prod.get('tag', '')}")
                    st.markdown(f"### {prod['name']}")
                    discount_html = f'<span class="discount-pill">-{discount}%</span>' if discount > 0 else ""
                    old_html = f'<span class="old-price">{format_inr(prod["old_price"])}</span>' if prod.get("old_price") else ""
                    st.markdown(
                        f'<div class="price-tag">{format_inr(prod["price"])}{old_html}{discount_html}</div>',
                        unsafe_allow_html=True,
                    )
                    if prod.get("stock", 10) <= 5:
                        st.markdown(f'<div class="stock-warn">Only {prod["stock"]} left in stock</div>', unsafe_allow_html=True)
                    st.write(prod["description"])

                    chosen_size = st.selectbox("Size", prod.get("sizes", ["S", "M", "L", "XL"]), key=f"sz_{prod['id']}")
                    b1, b2 = st.columns([2, 1])
                    with b1:
                        if st.button("Add to Bag", key=f"add_{prod['id']}", use_container_width=True):
                            existing = next(
                                (c for c in st.session_state.cart if c["id"] == prod["id"] and c["size"] == chosen_size),
                                None,
                            )
                            if existing:
                                existing["qty"] += 1
                            else:
                                st.session_state.cart.append({
                                    "id": prod["id"],
                                    "name": prod["name"],
                                    "price": prod["price"],
                                    "size": chosen_size,
                                    "qty": 1,
                                })
                            st.toast(f"Added {prod['name']} ({chosen_size}) to bag")
                            st.rerun()
                    with b2:
                        wished = prod["id"] in st.session_state.wishlist
                        if st.button("♥" if wished else "♡", key=f"wish_{prod['id']}", use_container_width=True):
                            if wished:
                                st.session_state.wishlist.remove(prod["id"])
                            else:
                                st.session_state.wishlist.append(prod["id"])
                            st.rerun()

with tab_tryon:
    st.subheader("Virtual Garment Preview")
    st.caption("Uploaded photos stay in memory during your session and are never saved permanently.")
    t_col1, t_col2 = st.columns(2)
    with t_col1:
        garment = st.selectbox(
            "Select Garment / Item",
            st.session_state.products,
            format_func=lambda p: f"{p['name']} ({format_inr(p['price'])})",
        )
        st.image(garment["image"], caption=garment["name"], use_container_width=True)
    with t_col2:
        uploaded_photo = st.file_uploader("Upload Portrait Photo (JPG / PNG)", type=["jpg", "jpeg", "png"])
        if uploaded_photo is not None:
            img = Image.open(uploaded_photo)
            st.image(img, caption="Your Uploaded Photo", use_container_width=True)
            st.success(f"Lookbook preview prepared for **{garment['name']}** ({format_inr(garment['price'])}).")
            if st.button("Add Selected Item to Bag", use_container_width=True):
                st.session_state.cart.append({
                    "id": garment["id"],
                    "name": garment["name"],
                    "price": garment["price"],
                    "size": garment.get("sizes", ["M"])[0],
                    "qty": 1,
                })
                st.toast(f"Added {garment['name']} to bag")
                st.rerun()

with tab_orders:
    st.subheader("Your Orders")
    if not st.session_state.orders:
        st.info("No orders placed yet. Add items from the Catalog and place a COD order in the sidebar.")
    else:
        for order in st.session_state.orders:
            with st.container(border=True):
                st.markdown(f"**Order `{order['order_id']}`** — {order['customer']} · **{format_inr(order['total'])}**")
                st.caption(f"Deliver to: {order['address']} | Phone: {order['phone']}")
                new_status = st.select_slider(
                    "Order Status Timeline",
                    options=ORDER_STEPS,
                    value=order["status"],
                    key=f"status_{order['order_id']}",
                )
                order["status"] = new_status

with tab_admin:
    st.subheader("Add New Product to Session Catalog")
    with st.form("add_product_form"):
        p_name = st.text_input("Product Name", placeholder="Noir Cashmere Trench")
        p_cat = st.selectbox("Category", ["Outerwear", "Essentials", "Footwear", "Accessories", "Fragrance", "Tech"])
        c_p1, c_p2, c_p3 = st.columns(3)
        with c_p1:
            p_price = st.number_input("Price (INR)", min_value=100, value=7990, step=100)
        with c_p2:
            p_old = st.number_input("Compare-at Price (INR)", min_value=0, value=9990, step=100)
        with c_p3:
            p_stock = st.number_input("Stock", min_value=1, value=8, step=1)
        p_img = st.text_input(
            "Image URL",
            value="https://images.unsplash.com/photo-1591047139829-d91aecb6caea?auto=format&fit=crop&w=900&q=80",
        )
        p_desc = st.text_area("Description", value="Tailored luxury piece added in session studio.")
        if st.form_submit_button("Publish Product", use_container_width=True):
            if p_name.strip() and p_img.strip():
                st.session_state.products.insert(
                    0,
                    {
                        "id": f"noir-{uuid.uuid4().hex[:6]}",
                        "name": p_name.strip(),
                        "category": p_cat,
                        "price": int(p_price),
                        "old_price": int(p_old) if p_old > p_price else None,
                        "rating": 4.9,
                        "stock": int(p_stock),
                        "tag": "New Drop",
                        "sizes": ["S", "M", "L", "XL"],
                        "image": p_img.strip(),
                        "description": p_desc.strip(),
                    },
                )
                st.success(f"Published **{p_name.strip()}** to the catalog!")
                st.rerun()
            else:
                st.error("Product name and image URL are required.")
