import streamlit as st
import time
import json
import sqlite3
from datetime import datetime
import uuid
import pandas as pd
from PIL import Image
import requests
from io import BytesIO

# Set page configuration
st.set_page_config(
    page_title="🧁 Gupta's Bakery",
    page_icon="🧁",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for animations and styling
def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    .main-header {
        font-family: 'Dancing Script', cursive;
        font-size: 4rem;
        color: #8B4513;
        text-align: center;
        margin: 20px 0;
        animation: fadeInDown 2s ease-in-out;
    }
    
    .welcome-animation {
        text-align: center;
        padding: 50px 20px;
        background: linear-gradient(135deg, #FFE4E1, #FFF8DC, #F0E68C);
        border-radius: 20px;
        margin: 20px 0;
        animation: pulse 2s ease-in-out infinite alternate;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .cake-card {
        background: white;
        border-radius: 15px;
        padding: 20px;
        margin: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 2px solid #FFB6C1;
    }
    
    .cake-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.2);
    }
    
    .price-tag {
        background: #FF69B4;
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin: 10px 0;
        animation: bounce 2s infinite;
    }
    
    .flavor-tag {
        background: #98FB98;
        color: #2E8B57;
        padding: 5px 12px;
        border-radius: 15px;
        margin: 5px;
        display: inline-block;
        font-size: 0.9rem;
    }
    
    .step-indicator {
        display: flex;
        justify-content: center;
        margin: 30px 0;
    }
    
    .step {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background: #FFB6C1;
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 10px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .step.active {
        background: #FF1493;
        transform: scale(1.2);
        box-shadow: 0 5px 15px rgba(255, 20, 147, 0.4);
    }
    
    .order-button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-size: 1.1rem;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    .order-button:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0% {
            transform: scale(1);
        }
        100% {
            transform: scale(1.02);
        }
    }
    
    @keyframes bounce {
        0%, 20%, 60%, 100% {
            transform: translateY(0);
        }
        40% {
            transform: translateY(-10px);
        }
        80% {
            transform: translateY(-5px);
        }
    }
    
    @keyframes glow {
        0% {
            box-shadow: 0 0 5px #FF6B6B;
        }
        100% {
            box-shadow: 0 0 20px #FF6B6B, 0 0 30px #4ECDC4;
        }
    }
    
    .stButton button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 25px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(135deg, #FFE4E1, #FFF8DC);
    }
    
    .delivery-info {
        background: linear-gradient(45deg, #98FB98, #87CEEB);
        padding: 20px;
        border-radius: 15px;
        margin: 20px 0;
        color: white;
        font-weight: bold;
        text-align: center;
    }
    
    .payment-section {
        background: #F0F8FF;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #4169E1;
        margin: 20px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
def init_session_state():
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 0
    if 'cart' not in st.session_state:
        st.session_state.cart = []
    if 'customer_info' not in st.session_state:
        st.session_state.customer_info = {}
    if 'order_placed' not in st.session_state:
        st.session_state.order_placed = False
    if 'welcome_shown' not in st.session_state:
        st.session_state.welcome_shown = False

# Database setup
def init_database():
    conn = sqlite3.connect('data/bakery.db')
    cursor = conn.cursor()
    
    # Create orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id TEXT PRIMARY KEY,
            customer_name TEXT,
            customer_phone TEXT,
            customer_email TEXT,
            customer_address TEXT,
            items TEXT,
            total_amount REAL,
            delivery_option TEXT,
            delivery_address TEXT,
            payment_method TEXT,
            order_date TEXT,
            status TEXT DEFAULT 'pending',
            special_instructions TEXT
        )
    ''')
    
    # Create cakes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cakes (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            flavors TEXT,
            image_url TEXT,
            description TEXT,
            category TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

# Cake data
def get_cake_data():
    return [
        {
            "id": 1,
            "name": "Chocolate Celebration Cake",
            "price": 2500.00,
            "flavors": ["Chocolate", "Dark Chocolate", "Chocolate Truffle"],
            "image_url": "https://t3.ftcdn.net/jpg/10/97/77/28/360_F_1097772899_TmrRvxObYrx4O2tYHmZwEObsGJJ6b4ga.jpg",
            "description": "Rich chocolate cake perfect for celebrations",
            "category": "Celebration"
        },
        {
            "id": 2,
            "name": "Elegant Birthday Cake",
            "price": 3000.00,
            "flavors": ["Vanilla", "Strawberry", "Red Velvet"],
            "image_url": "https://t4.ftcdn.net/jpg/12/23/75/19/360_F_1223751954_KcscY7gEyyjVHioYEQpWf6cMzWDH4cLZ.jpg",
            "description": "Beautiful tiered cake for special birthdays",
            "category": "Birthday"
        },
        {
            "id": 3,
            "name": "Festive Layer Cake",
            "price": 2800.00,
            "flavors": ["Butterscotch", "Caramel", "Coffee"],
            "image_url": "https://i.pinimg.com/originals/3e/58/a9/3e58a950801c7deb6a8d395363cacca2.jpg",
            "description": "Multi-layer cake perfect for festivals",
            "category": "Festival"
        },
        {
            "id": 4,
            "name": "Premium Designer Cake",
            "price": 4500.00,
            "flavors": ["Black Forest", "White Forest", "Fruit Cake"],
            "image_url": "https://alittlecake.com/wp-content/uploads/2019/01/Bar-Bat-Mitzvah-Cakes-12.jpg",
            "description": "Luxurious designer cake with premium decorations",
            "category": "Premium"
        },
        {
            "id": 5,
            "name": "Classic Wedding Cake",
            "price": 5500.00,
            "flavors": ["Vanilla", "Chocolate", "Red Velvet", "Lemon"],
            "image_url": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?ixlib=rb-4.0.3",
            "description": "Elegant three-tier wedding cake",
            "category": "Wedding"
        },
        {
            "id": 6,
            "name": "Kids Party Cake",
            "price": 2200.00,
            "flavors": ["Strawberry", "Vanilla", "Chocolate"],
            "image_url": "https://images.unsplash.com/photo-1564355808539-22fda35bed7e?ixlib=rb-4.0.3",
            "description": "Colorful and fun cake perfect for kids parties",
            "category": "Kids"
        },
        {
            "id": 7,
            "name": "Anniversary Special",
            "price": 3500.00,
            "flavors": ["Red Velvet", "Chocolate", "Butterscotch"],
            "image_url": "https://images.unsplash.com/photo-1486427944299-d1955d23e34d?ixlib=rb-4.0.3",
            "description": "Romantic heart-shaped cake for anniversaries",
            "category": "Anniversary"
        },
        {
            "id": 8,
            "name": "Fruit Delight Cake",
            "price": 2700.00,
            "flavors": ["Mixed Fruit", "Mango", "Pineapple"],
            "image_url": "https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?ixlib=rb-4.0.3",
            "description": "Fresh fruit cake with seasonal fruits",
            "category": "Fruit"
        }
    ]

# Welcome animation
def show_welcome_animation():
    st.markdown("""
    <div class="welcome-animation">
        <h1 class="main-header">🧁 Welcome to Gupta's Bakery! 🧁</h1>
        <p style="font-size: 1.5rem; color: #8B4513; font-family: 'Poppins', sans-serif;">
            Where every cake tells a sweet story...
        </p>
        <p style="font-size: 1.2rem; color: #CD853F; margin-top: 20px;">
            ✨ Freshly Baked • 🎂 Custom Designs • 🚚 Home Delivery ✨
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Animation delay
    time.sleep(3)
    return True

# Step indicator
def show_step_indicator(current_step, total_steps=5):
    steps_html = '<div class="step-indicator">'
    for i in range(total_steps):
        class_name = "step active" if i == current_step else "step"
        steps_html += f'<div class="{class_name}">{i+1}</div>'
    steps_html += '</div>'
    
    step_names = ["Welcome", "Browse Cakes", "Customize", "Delivery", "Payment"]
    st.markdown(steps_html, unsafe_allow_html=True)
    
    if current_step < len(step_names):
        st.markdown(f"<h3 style='text-align: center; color: #8B4513; font-family: Poppins;'>Step {current_step + 1}: {step_names[current_step]}</h3>", unsafe_allow_html=True)

# Main application
def main():
    load_css()
    init_session_state()
    init_database()
    
    # Welcome screen
    if not st.session_state.welcome_shown:
        if show_welcome_animation():
            st.session_state.welcome_shown = True
            st.rerun()
    
    # Navigation
    steps = ["🏠 Welcome", "🧁 Browse Cakes", "🎨 Customize Order", "🚚 Delivery Options", "💳 Payment & Confirmation"]
    
    # Sidebar navigation
    with st.sidebar:
        st.image("https://images.unsplash.com/photo-1578985545062-69928b1d9587?ixlib=rb-4.0.3&w=300", width=200)
        st.markdown("### 🧁 Gupta's Bakery")
        st.markdown("---")
        
        current_step = st.session_state.current_step
        for i, step in enumerate(steps):
            if st.button(step, key=f"nav_{i}", use_container_width=True):
                st.session_state.current_step = i
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 📞 Contact Us")
        st.markdown("📱 +91 98765 43210")
        st.markdown("📧 orders@guptasbakery.com")
        st.markdown("🕒 9 AM - 9 PM (Daily)")
    
    # Main content based on current step
    show_step_indicator(st.session_state.current_step)
    
    if st.session_state.current_step == 0:
        show_welcome_page()
    elif st.session_state.current_step == 1:
        show_cake_catalog()
    elif st.session_state.current_step == 2:
        show_customization_page()
    elif st.session_state.current_step == 3:
        show_delivery_options()
    elif st.session_state.current_step == 4:
        show_payment_page()

def show_welcome_page():
    st.markdown("""
    <div class="welcome-animation">
        <h1 class="main-header">🧁 Gupta's Bakery 🧁</h1>
        <p style="font-size: 1.3rem; color: #8B4513; text-align: center;">
            Your one-stop destination for delicious, freshly baked cakes!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="cake-card">
            <h3 style="color: #FF1493; text-align: center;">🎂 Fresh Daily</h3>
            <p style="text-align: center;">All cakes baked fresh daily with premium ingredients</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="cake-card">
            <h3 style="color: #FF1493; text-align: center;">🎨 Custom Designs</h3>
            <p style="text-align: center;">Personalize your cake with custom flavors and designs</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="cake-card">
            <h3 style="color: #FF1493; text-align: center;">🚚 Home Delivery</h3>
            <p style="text-align: center;">Free delivery within 4km • Same day delivery available</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🛒 Start Shopping", use_container_width=True):
            st.session_state.current_step = 1
            st.rerun()

def show_cake_catalog():
    st.markdown("## 🧁 Our Delicious Cake Collection")
    
    cakes = get_cake_data()
    
    # Filter options
    col1, col2 = st.columns(2)
    with col1:
        categories = ["All"] + list(set([cake["category"] for cake in cakes]))
        selected_category = st.selectbox("🎯 Filter by Category:", categories)
    
    with col2:
        price_range = st.select_slider(
            "💰 Price Range (₹):",
            options=[0, 2000, 2500, 3000, 3500, 4000, 5000, 6000],
            value=(0, 6000),
            format_func=lambda x: f"₹{x:,}"
        )
    
    # Filter cakes
    if selected_category != "All":
        filtered_cakes = [cake for cake in cakes if cake["category"] == selected_category]
    else:
        filtered_cakes = cakes
    
    filtered_cakes = [cake for cake in filtered_cakes if price_range[0] <= cake["price"] <= price_range[1]]
    
    # Display cakes in grid
    cols = st.columns(2)
    for i, cake in enumerate(filtered_cakes):
        with cols[i % 2]:
            display_cake_card(cake)
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Back"):
            st.session_state.current_step = 0
            st.rerun()
    with col3:
        if len(st.session_state.cart) > 0:
            if st.button("Next ➡️"):
                st.session_state.current_step = 2
                st.rerun()

def display_cake_card(cake):
    st.markdown(f"""
    <div class="cake-card">
        <h3 style="color: #8B4513; margin-bottom: 15px;">{cake['name']}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Display image
    try:
        response = requests.get(cake['image_url'])
        if response.status_code == 200:
            image = Image.open(BytesIO(response.content))
            st.image(image, width=300)
    except:
        st.image("https://via.placeholder.com/300x200?text=Cake+Image", width=300)
    
    # Price tag
    st.markdown(f"""
    <div class="price-tag">₹ {cake['price']:,.2f}</div>
    """, unsafe_allow_html=True)
    
    # Flavors
    flavors_html = "".join([f'<span class="flavor-tag">{flavor}</span>' for flavor in cake['flavors']])
    st.markdown(f"<div style='margin: 10px 0;'>{flavors_html}</div>", unsafe_allow_html=True)
    
    # Description
    st.markdown(f"*{cake['description']}*")
    
    # Add to cart button
    if st.button(f"🛒 Add to Cart", key=f"add_{cake['id']}", use_container_width=True):
        add_to_cart(cake)
        st.success(f"Added {cake['name']} to cart! 🎉")
        time.sleep(1)
        st.rerun()

def add_to_cart(cake):
    cart_item = {
        "id": cake["id"],
        "name": cake["name"],
        "price": cake["price"],
        "flavor": cake["flavors"][0],  # Default flavor
        "quantity": 1,
        "customizations": {}
    }
    st.session_state.cart.append(cart_item)

def show_customization_page():
    st.markdown("## 🎨 Customize Your Order")
    
    if len(st.session_state.cart) == 0:
        st.warning("Your cart is empty! Please add some cakes first.")
        if st.button("🛒 Browse Cakes"):
            st.session_state.current_step = 1
            st.rerun()
        return
    
    st.markdown("### 🛍️ Items in Your Cart:")
    
    for i, item in enumerate(st.session_state.cart):
        with st.expander(f"🧁 {item['name']} - ₹{item['price']:,.2f}", expanded=True):
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Quantity
                quantity = st.number_input(
                    "Quantity:", 
                    min_value=1, 
                    max_value=10, 
                    value=item['quantity'],
                    key=f"qty_{i}"
                )
                st.session_state.cart[i]['quantity'] = quantity
                
                # Flavor selection
                cake_data = next((c for c in get_cake_data() if c['id'] == item['id']), None)
                if cake_data:
                    flavor = st.selectbox(
                        "Choose Flavor:",
                        cake_data['flavors'],
                        index=cake_data['flavors'].index(item['flavor']) if item['flavor'] in cake_data['flavors'] else 0,
                        key=f"flavor_{i}"
                    )
                    st.session_state.cart[i]['flavor'] = flavor
            
            with col2:
                # Customizations
                st.markdown("**🎨 Customizations:**")
                
                custom_text = st.text_input(
                    "Custom Text on Cake:",
                    value=item['customizations'].get('text', ''),
                    key=f"text_{i}"
                )
                
                cake_size = st.selectbox(
                    "Cake Size:",
                    ["Regular (1 kg)", "Large (1.5 kg) +₹500", "Extra Large (2 kg) +₹1000"],
                    key=f"size_{i}"
                )
                
                special_design = st.selectbox(
                    "Special Design:",
                    ["Standard", "Photo Print +₹300", "Custom Design +₹500", "Premium Design +₹800"],
                    key=f"design_{i}"
                )
                
                # Update customizations
                st.session_state.cart[i]['customizations'] = {
                    'text': custom_text,
                    'size': cake_size,
                    'design': special_design
                }
            
            # Remove button
            if st.button(f"🗑️ Remove from Cart", key=f"remove_{i}"):
                st.session_state.cart.pop(i)
                st.rerun()
    
    # Calculate total
    total = calculate_total()
    st.markdown(f"### 💰 Total Amount: ₹{total:,.2f}")
    
    # Navigation
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Back to Catalog"):
            st.session_state.current_step = 1
            st.rerun()
    with col3:
        if st.button("Next: Delivery ➡️"):
            st.session_state.current_step = 3
            st.rerun()

def calculate_total():
    total = 0
    for item in st.session_state.cart:
        item_price = item['price'] * item['quantity']
        
        # Add customization costs
        customizations = item.get('customizations', {})
        if 'Large' in customizations.get('size', ''):
            item_price += 500
        elif 'Extra Large' in customizations.get('size', ''):
            item_price += 1000
            
        if 'Photo Print' in customizations.get('design', ''):
            item_price += 300
        elif 'Custom Design' in customizations.get('design', ''):
            item_price += 500
        elif 'Premium Design' in customizations.get('design', ''):
            item_price += 800
            
        total += item_price
    
    return total

def show_delivery_options():
    st.markdown("## 🚚 Delivery Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="delivery-info">
            <h3>🎉 FREE Delivery Zone!</h3>
            <p>Within 4 km from our bakery</p>
            <p>📍 Same day delivery available</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="cake-card">
            <h3 style="color: #FF6B6B;">🚚 Delivery Charges</h3>
            <p>📍 Within 4 km: <strong>FREE</strong></p>
            <p>📍 4-10 km: <strong>₹100</strong></p>
            <p>📍 10-20 km: <strong>₹200</strong></p>
            <p>📍 Above 20 km: <strong>₹300</strong></p>
        </div>
        """, unsafe_allow_html=True)
    
    # Delivery form
    st.markdown("### 📋 Delivery Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        delivery_type = st.radio(
            "Delivery Option:",
            ["🏠 Home Delivery", "🏪 Pickup from Store"]
        )
        
        if delivery_type == "🏠 Home Delivery":
            delivery_address = st.text_area(
                "Delivery Address:",
                height=100,
                placeholder="Enter your complete address with landmarks"
            )
            
            distance = st.selectbox(
                "Distance from Bakery:",
                ["Within 4 km (FREE)", "4-10 km (+₹100)", "10-20 km (+₹200)", "Above 20 km (+₹300)"]
            )
        else:
            st.info("📍 Store Address: 123 Main Street, City Center, Your City - 123456")
            delivery_address = "Store Pickup"
            distance = "Store Pickup"
    
    with col2:
        delivery_date = st.date_input(
            "Delivery Date:",
            min_value=datetime.today().date()
        )
        
        delivery_time = st.selectbox(
            "Preferred Time:",
            ["10:00 AM - 12:00 PM", "12:00 PM - 2:00 PM", "2:00 PM - 4:00 PM", 
             "4:00 PM - 6:00 PM", "6:00 PM - 8:00 PM", "8:00 PM - 10:00 PM"]
        )
        
        special_instructions = st.text_area(
            "Special Instructions:",
            height=100,
            placeholder="Any special delivery instructions..."
        )
    
    # Customer details
    st.markdown("### 👤 Customer Details")
    
    col1, col2 = st.columns(2)
    with col1:
        customer_name = st.text_input("Full Name:", placeholder="Enter your full name")
        customer_phone = st.text_input("Phone Number:", placeholder="+91 XXXXX XXXXX")
    
    with col2:
        customer_email = st.text_input("Email Address:", placeholder="your.email@gmail.com")
        customer_alternate = st.text_input("Alternate Phone:", placeholder="+91 XXXXX XXXXX (Optional)")
    
    # Save customer info
    st.session_state.customer_info = {
        'name': customer_name,
        'phone': customer_phone,
        'email': customer_email,
        'alternate_phone': customer_alternate,
        'delivery_type': delivery_type,
        'delivery_address': delivery_address,
        'distance': distance,
        'delivery_date': str(delivery_date),
        'delivery_time': delivery_time,
        'special_instructions': special_instructions
    }
    
    # Calculate delivery charge
    delivery_charge = 0
    if "4-10 km" in distance:
        delivery_charge = 100
    elif "10-20 km" in distance:
        delivery_charge = 200
    elif "Above 20 km" in distance:
        delivery_charge = 300
    
    # Order summary
    subtotal = calculate_total()
    total_with_delivery = subtotal + delivery_charge
    
    st.markdown("### 💰 Order Summary")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Subtotal:** ₹{subtotal:,.2f}")
        st.markdown(f"**Delivery Charge:** ₹{delivery_charge:,.2f}")
        st.markdown(f"**Total Amount:** ₹{total_with_delivery:,.2f}")
    
    # Navigation
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Back to Customize"):
            st.session_state.current_step = 2
            st.rerun()
    with col3:
        if customer_name and customer_phone and customer_email:
            if st.button("Next: Payment ➡️"):
                st.session_state.current_step = 4
                st.rerun()
        else:
            st.error("Please fill all required customer details!")

def show_payment_page():
    st.markdown("## 💳 Payment & Order Confirmation")
    
    # Order summary
    subtotal = calculate_total()
    delivery_charge = 0
    distance = st.session_state.customer_info.get('distance', '')
    
    if "4-10 km" in distance:
        delivery_charge = 100
    elif "10-20 km" in distance:
        delivery_charge = 200
    elif "Above 20 km" in distance:
        delivery_charge = 300
    
    total_amount = subtotal + delivery_charge
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="payment-section">
            <h3 style="color: #4169E1;">📋 Order Summary</h3>
        </div>
        """, unsafe_allow_html=True)
        
        for item in st.session_state.cart:
            st.write(f"🧁 {item['name']} x{item['quantity']} - ₹{item['price'] * item['quantity']:,.2f}")
        
        st.markdown("---")
        st.markdown(f"**Subtotal:** ₹{subtotal:,.2f}")
        st.markdown(f"**Delivery:** ₹{delivery_charge:,.2f}")
        st.markdown(f"**Total:** ₹{total_amount:,.2f}")
        
        st.markdown("### 🎯 Delivery Details")
        st.write(f"**Name:** {st.session_state.customer_info['name']}")
        st.write(f"**Phone:** {st.session_state.customer_info['phone']}")
        st.write(f"**Date:** {st.session_state.customer_info['delivery_date']}")
        st.write(f"**Time:** {st.session_state.customer_info['delivery_time']}")
    
    with col2:
        st.markdown("""
        <div class="payment-section">
            <h3 style="color: #4169E1;">💳 Payment Options</h3>
        </div>
        """, unsafe_allow_html=True)
        
        payment_method = st.radio(
            "Choose Payment Method:",
            ["💰 Cash on Delivery", "💳 Credit/Debit Card", "📱 UPI Payment", "🏦 Net Banking"]
        )
        
        if payment_method == "💳 Credit/Debit Card":
            st.text_input("Card Number:", placeholder="XXXX XXXX XXXX XXXX")
            col_a, col_b = st.columns(2)
            with col_a:
                st.text_input("Expiry (MM/YY):", placeholder="MM/YY")
            with col_b:
                st.text_input("CVV:", placeholder="XXX")
            st.text_input("Cardholder Name:", placeholder="Name on Card")
        
        elif payment_method == "📱 UPI Payment":
            st.text_input("UPI ID:", placeholder="yourname@paytm")
            st.info("You will receive a payment link after order confirmation")
        
        elif payment_method == "🏦 Net Banking":
            banks = ["SBI", "HDFC", "ICICI", "Axis Bank", "PNB", "Other"]
            st.selectbox("Select Bank:", banks)
        
        elif payment_method == "💰 Cash on Delivery":
            st.info("Pay cash when your order is delivered")
            st.warning(f"Please keep exact change: ₹{total_amount:,.2f}")
    
    # Terms and conditions
    st.markdown("### 📝 Terms & Conditions")
    terms_accepted = st.checkbox(
        "I agree to the terms and conditions, cancellation policy, and privacy policy"
    )
    
    if st.expander("📋 View Terms & Conditions"):
        st.markdown("""
        **Cancellation Policy:**
        - Orders can be cancelled up to 4 hours before delivery time
        - Custom designed cakes cannot be cancelled once preparation starts
        - Refunds will be processed within 5-7 business days
        
        **Quality Guarantee:**
        - All cakes are freshly baked on the day of delivery
        - We use only premium quality ingredients
        - In case of any quality issues, we offer full refund or replacement
        
        **Delivery Policy:**
        - Delivery times are approximate and may vary due to traffic
        - Free delivery within 4km of our bakery
        - Same day delivery available for orders placed before 2 PM
        """)
    
    # Place order button
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        if st.button("⬅️ Back to Delivery"):
            st.session_state.current_step = 3
            st.rerun()
    
    with col2:
        if terms_accepted:
            if st.button(f"🎉 Place Order - ₹{total_amount:,.2f}", use_container_width=True):
                place_order(payment_method, total_amount)
        else:
            st.error("Please accept terms and conditions to proceed")

def place_order(payment_method, total_amount):
    # Generate order ID
    order_id = str(uuid.uuid4())[:8].upper()
    
    # Prepare order data
    order_data = {
        'id': order_id,
        'customer_name': st.session_state.customer_info['name'],
        'customer_phone': st.session_state.customer_info['phone'],
        'customer_email': st.session_state.customer_info['email'],
        'customer_address': st.session_state.customer_info['delivery_address'],
        'items': json.dumps(st.session_state.cart),
        'total_amount': total_amount,
        'delivery_option': st.session_state.customer_info['delivery_type'],
        'delivery_address': st.session_state.customer_info['delivery_address'],
        'payment_method': payment_method,
        'order_date': datetime.now().isoformat(),
        'status': 'confirmed',
        'special_instructions': st.session_state.customer_info['special_instructions']
    }
    
    # Save to database
    conn = sqlite3.connect('data/bakery.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        order_data['id'], order_data['customer_name'], order_data['customer_phone'],
        order_data['customer_email'], order_data['customer_address'], order_data['items'],
        order_data['total_amount'], order_data['delivery_option'], order_data['delivery_address'],
        order_data['payment_method'], order_data['order_date'], order_data['status'],
        order_data['special_instructions']
    ))
    
    conn.commit()
    conn.close()
    
    # Show success message
    st.balloons()
    st.success(f"🎉 Order Placed Successfully!")
    st.markdown(f"### Order ID: {order_id}")
    
    st.markdown("""
    <div class="welcome-animation">
        <h2>Thank You for Your Order! 🎂</h2>
        <p>Your delicious cake is being prepared with love!</p>
        <p>📧 Order confirmation sent to your email</p>
        <p>📱 SMS confirmation sent to your phone</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Reset cart and session
    st.session_state.cart = []
    st.session_state.order_placed = True
    
    if st.button("🏠 Return to Home"):
        st.session_state.current_step = 0
        st.session_state.order_placed = False
        st.rerun()
    
    if st.button("📞 Contact Us"):
        st.markdown("### 📞 Contact Information")
        st.markdown("**Phone:** +91 98765 43210")
        st.markdown("**Email:** orders@guptasbakery.com")
        st.markdown("**WhatsApp:** +91 98765 43210")

if __name__ == "__main__":
    main()
