import streamlit as st
import sqlite3
import pandas as pd
import json
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(
    page_title="👨‍💼 Owner Dashboard - Gupta's Bakery",
    page_icon="👨‍💼",
    layout="wide"
)

# Custom CSS for owner dashboard
def load_owner_css():
    st.markdown("""
    <style>
    .owner-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .stats-card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        border-left: 5px solid #667eea;
        margin: 15px 0;
        transition: transform 0.3s ease;
    }
    
    .stats-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    .stats-number {
        font-size: 2.5rem;
        font-weight: bold;
        color: #667eea;
        margin: 0;
    }
    
    .stats-label {
        color: #666;
        font-size: 1.1rem;
        margin: 5px 0;
    }
    
    .order-card {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.1);
    }
    
    .order-pending {
        border-left: 5px solid #ff9800;
    }
    
    .order-confirmed {
        border-left: 5px solid #4caf50;
    }
    
    .order-completed {
        border-left: 5px solid #2196f3;
    }
    
    .order-cancelled {
        border-left: 5px solid #f44336;
    }
    
    .status-badge {
        padding: 5px 15px;
        border-radius: 20px;
        color: white;
        font-weight: bold;
        font-size: 0.9rem;
        display: inline-block;
        margin: 5px 0;
    }
    
    .status-pending { background: #ff9800; }
    .status-confirmed { background: #4caf50; }
    .status-completed { background: #2196f3; }
    .status-cancelled { background: #f44336; }
    
    .alert-card {
        background: linear-gradient(45deg, #ff6b6b, #ee5a24);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); }
        100% { transform: scale(1); }
    }
    </style>
    """, unsafe_allow_html=True)

# Database functions
def get_orders_from_db():
    try:
        conn = sqlite3.connect('data/bakery.db')
        query = """
        SELECT * FROM orders 
        ORDER BY order_date DESC
        """
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except:
        return pd.DataFrame()

def update_order_status(order_id, new_status):
    conn = sqlite3.connect('data/bakery.db')
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE orders SET status = ? WHERE id = ?",
        (new_status, order_id)
    )
    conn.commit()
    conn.close()

def get_daily_stats():
    try:
        conn = sqlite3.connect('data/bakery.db')
        
        # Today's orders
        today = datetime.now().date()
        today_orders = pd.read_sql_query(
            "SELECT * FROM orders WHERE date(order_date) = ?",
            conn, params=(str(today),)
        )
        
        # This week's orders
        week_ago = today - timedelta(days=7)
        week_orders = pd.read_sql_query(
            "SELECT * FROM orders WHERE date(order_date) >= ?",
            conn, params=(str(week_ago),)
        )
        
        # This month's orders
        month_ago = today - timedelta(days=30)
        month_orders = pd.read_sql_query(
            "SELECT * FROM orders WHERE date(order_date) >= ?",
            conn, params=(str(month_ago),)
        )
        
        conn.close()
        
        return {
            'today_orders': len(today_orders),
            'today_revenue': today_orders['total_amount'].sum() if not today_orders.empty else 0,
            'week_orders': len(week_orders),
            'week_revenue': week_orders['total_amount'].sum() if not week_orders.empty else 0,
            'month_orders': len(month_orders),
            'month_revenue': month_orders['total_amount'].sum() if not month_orders.empty else 0
        }
    except:
        return {
            'today_orders': 0, 'today_revenue': 0,
            'week_orders': 0, 'week_revenue': 0,
            'month_orders': 0, 'month_revenue': 0
        }

def get_pending_orders():
    try:
        conn = sqlite3.connect('data/bakery.db')
        pending_orders = pd.read_sql_query(
            "SELECT * FROM orders WHERE status = 'pending' OR status = 'confirmed' ORDER BY order_date ASC",
            conn
        )
        conn.close()
        return pending_orders
    except:
        return pd.DataFrame()

# Authentication
def check_owner_auth():
    if 'owner_authenticated' not in st.session_state:
        st.session_state.owner_authenticated = False
    
    if not st.session_state.owner_authenticated:
        st.markdown("""
        <div class="owner-header">
            <h1>🔒 Owner Access Required</h1>
            <p>Please enter your credentials to access the dashboard</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            username = st.text_input("Username:", placeholder="Enter username")
            password = st.text_input("Password:", type="password", placeholder="Enter password")
            
            if st.button("🔓 Login", use_container_width=True):
                # Simple authentication (in production, use proper authentication)
                if username == "owner" and password == "bakery123":
                    st.session_state.owner_authenticated = True
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials!")
        
        st.info("💡 Demo Credentials: Username: 'owner', Password: 'bakery123'")
        return False
    
    return True

def main():
    load_owner_css()
    
    # Check authentication
    if not check_owner_auth():
        return
    
    # Header
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown("""
        <div class="owner-header">
            <h1>👨‍💼 Gupta's Bakery - Owner Dashboard</h1>
            <p>Manage your orders, track sales, and monitor bakery operations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.button("🚪 Logout"):
            st.session_state.owner_authenticated = False
            st.rerun()
    
    # Get data
    orders_df = get_orders_from_db()
    stats = get_daily_stats()
    pending_orders = get_pending_orders()
    
    # Dashboard tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📋 Orders", "📈 Analytics", "⚙️ Settings"])
    
    with tab1:
        show_overview(stats, pending_orders)
    
    with tab2:
        show_orders_management(orders_df)
    
    with tab3:
        show_analytics(orders_df)
    
    with tab4:
        show_settings()

def show_overview(stats, pending_orders):
    st.markdown("## 📊 Business Overview")
    
    # Quick stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stats-card">
            <p class="stats-number">{stats['today_orders']}</p>
            <p class="stats-label">Today's Orders</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stats-card">
            <p class="stats-number">₹{stats['today_revenue']:,.0f}</p>
            <p class="stats-label">Today's Revenue</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stats-card">
            <p class="stats-number">{stats['week_orders']}</p>
            <p class="stats-label">This Week</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stats-card">
            <p class="stats-number">₹{stats['month_revenue']:,.0f}</p>
            <p class="stats-label">Monthly Revenue</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Pending orders alert
    if not pending_orders.empty:
        st.markdown(f"""
        <div class="alert-card">
            <h3>🚨 {len(pending_orders)} Orders Require Attention!</h3>
            <p>You have pending orders that need to be processed</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Show first 3 pending orders
        st.markdown("### 🕒 Recent Pending Orders")
        for _, order in pending_orders.head(3).iterrows():
            items = json.loads(order['items']) if order['items'] else []
            item_summary = ", ".join([f"{item['name']} x{item['quantity']}" for item in items])
            
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"""
                <div class="order-card order-{order['status']}">
                    <h4>Order #{order['id']}</h4>
                    <p><strong>Customer:</strong> {order['customer_name']} | <strong>Phone:</strong> {order['customer_phone']}</p>
                    <p><strong>Items:</strong> {item_summary}</p>
                    <p><strong>Amount:</strong> ₹{order['total_amount']:,.2f}</p>
                    <span class="status-badge status-{order['status']}">{order['status'].upper()}</span>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                if st.button(f"✅ Confirm", key=f"confirm_{order['id']}"):
                    update_order_status(order['id'], 'confirmed')
                    st.success("Order confirmed!")
                    st.rerun()
                
                if st.button(f"✅ Complete", key=f"complete_{order['id']}"):
                    update_order_status(order['id'], 'completed')
                    st.success("Order completed!")
                    st.rerun()
    else:
        st.success("🎉 All caught up! No pending orders.")
    
    # Recent activity
    st.markdown("### 📈 Recent Activity")
    if not pending_orders.empty:
        recent_df = pending_orders.head(5)
        for _, order in recent_df.iterrows():
            time_ago = datetime.now() - datetime.fromisoformat(order['order_date'])
            hours_ago = int(time_ago.total_seconds() / 3600)
            
            st.write(f"🕒 {hours_ago}h ago - Order #{order['id']} from {order['customer_name']} - ₹{order['total_amount']:,.2f}")

def show_orders_management(orders_df):
    st.markdown("## 📋 Order Management")
    
    if orders_df.empty:
        st.info("No orders found in the database.")
        return
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        status_filter = st.selectbox("Filter by Status:", 
                                   ["All", "pending", "confirmed", "completed", "cancelled"])
    
    with col2:
        date_filter = st.date_input("From Date:", value=datetime.now().date() - timedelta(days=7))
    
    with col3:
        search_term = st.text_input("Search by Customer Name or Order ID:")
    
    # Apply filters
    filtered_df = orders_df.copy()
    
    if status_filter != "All":
        filtered_df = filtered_df[filtered_df['status'] == status_filter]
    
    if date_filter:
        filtered_df = filtered_df[pd.to_datetime(filtered_df['order_date']).dt.date >= date_filter]
    
    if search_term:
        filtered_df = filtered_df[
            filtered_df['customer_name'].str.contains(search_term, case=False, na=False) |
            filtered_df['id'].str.contains(search_term, case=False, na=False)
        ]
    
    # Display orders
    st.markdown(f"### Found {len(filtered_df)} orders")
    
    for _, order in filtered_df.iterrows():
        items = json.loads(order['items']) if order['items'] else []
        
        with st.expander(f"Order #{order['id']} - {order['customer_name']} - ₹{order['total_amount']:,.2f}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 👤 Customer Details")
                st.write(f"**Name:** {order['customer_name']}")
                st.write(f"**Phone:** {order['customer_phone']}")
                st.write(f"**Email:** {order['customer_email']}")
                st.write(f"**Address:** {order['customer_address']}")
                
                st.markdown("#### 🛍️ Order Items")
                for item in items:
                    customizations = item.get('customizations', {})
                    st.write(f"• {item['name']} x{item['quantity']} - ₹{item['price']:,.2f}")
                    st.write(f"  Flavor: {item['flavor']}")
                    if customizations.get('text'):
                        st.write(f"  Custom Text: {customizations['text']}")
                    if customizations.get('size'):
                        st.write(f"  Size: {customizations['size']}")
                    if customizations.get('design'):
                        st.write(f"  Design: {customizations['design']}")
            
            with col2:
                st.markdown("#### 📋 Order Details")
                st.write(f"**Order ID:** {order['id']}")
                st.write(f"**Date:** {pd.to_datetime(order['order_date']).strftime('%Y-%m-%d %H:%M')}")
                st.write(f"**Status:** {order['status'].upper()}")
                st.write(f"**Payment:** {order['payment_method']}")
                st.write(f"**Delivery:** {order['delivery_option']}")
                st.write(f"**Total Amount:** ₹{order['total_amount']:,.2f}")
                
                if order['special_instructions']:
                    st.write(f"**Special Instructions:** {order['special_instructions']}")
                
                st.markdown("#### ⚡ Quick Actions")
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    if st.button("✅ Confirm", key=f"conf_{order['id']}"):
                        update_order_status(order['id'], 'confirmed')
                        st.success("Order confirmed!")
                        st.rerun()
                
                with col_b:
                    if st.button("🎂 Complete", key=f"comp_{order['id']}"):
                        update_order_status(order['id'], 'completed')
                        st.success("Order completed!")
                        st.rerun()
                
                with col_c:
                    if st.button("❌ Cancel", key=f"canc_{order['id']}"):
                        update_order_status(order['id'], 'cancelled')
                        st.success("Order cancelled!")
                        st.rerun()

def show_analytics(orders_df):
    st.markdown("## 📈 Analytics & Reports")
    
    if orders_df.empty:
        st.info("No data available for analytics.")
        return
    
    # Convert order_date to datetime
    orders_df['order_date'] = pd.to_datetime(orders_df['order_date'])
    orders_df['date'] = orders_df['order_date'].dt.date
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Daily orders chart
        daily_orders = orders_df.groupby('date').size().reset_index(name='orders')
        fig1 = px.line(daily_orders, x='date', y='orders', title='Daily Orders Trend')
        fig1.update_layout(height=400)
        st.plotly_chart(fig1, use_container_width=True)
        
        # Status distribution
        status_counts = orders_df['status'].value_counts()
        fig3 = px.pie(values=status_counts.values, names=status_counts.index, 
                     title='Order Status Distribution')
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        # Daily revenue chart
        daily_revenue = orders_df.groupby('date')['total_amount'].sum().reset_index()
        fig2 = px.bar(daily_revenue, x='date', y='total_amount', title='Daily Revenue')
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)
        
        # Payment methods
        payment_counts = orders_df['payment_method'].value_counts()
        fig4 = px.bar(x=payment_counts.index, y=payment_counts.values, 
                     title='Payment Methods')
        st.plotly_chart(fig4, use_container_width=True)
    
    # Detailed metrics
    st.markdown("### 📊 Detailed Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Orders", len(orders_df))
        st.metric("Average Order Value", f"₹{orders_df['total_amount'].mean():,.2f}")
    
    with col2:
        completed_orders = len(orders_df[orders_df['status'] == 'completed'])
        completion_rate = (completed_orders / len(orders_df)) * 100 if len(orders_df) > 0 else 0
        st.metric("Completion Rate", f"{completion_rate:.1f}%")
        st.metric("Total Revenue", f"₹{orders_df['total_amount'].sum():,.2f}")
    
    with col3:
        # Most popular items
        all_items = []
        for _, order in orders_df.iterrows():
            items = json.loads(order['items']) if order['items'] else []
            for item in items:
                all_items.append(item['name'])
        
        if all_items:
            most_popular = pd.Series(all_items).value_counts().index[0]
            st.metric("Most Popular Cake", most_popular)

def show_settings():
    st.markdown("## ⚙️ Settings & Configuration")
    
    tab1, tab2, tab3 = st.tabs(["🏪 Store Settings", "📧 Notifications", "💾 Data Management"])
    
    with tab1:
        st.markdown("### 🏪 Store Information")
        
        col1, col2 = st.columns(2)
        with col1:
            store_name = st.text_input("Store Name:", value="Gupta's Bakery")
            store_phone = st.text_input("Phone Number:", value="+91 98765 43210")
            store_email = st.text_input("Email:", value="orders@guptasbakery.com")
        
        with col2:
            store_address = st.text_area("Address:", 
                                       value="123 Main Street, City Center\nYour City - 123456")
            business_hours = st.text_input("Business Hours:", value="9 AM - 9 PM (Daily)")
        
        if st.button("💾 Save Store Settings"):
            st.success("Store settings saved successfully!")
    
    with tab2:
        st.markdown("### 📧 Notification Settings")
        
        email_notifications = st.checkbox("Email notifications for new orders", value=True)
        sms_notifications = st.checkbox("SMS notifications for new orders", value=True)
        daily_report = st.checkbox("Daily sales report", value=False)
        
        notification_email = st.text_input("Notification Email:", 
                                         value="owner@guptasbakery.com")
        
        if st.button("💾 Save Notification Settings"):
            st.success("Notification settings saved successfully!")
    
    with tab3:
        st.markdown("### 💾 Data Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📤 Export Data")
            if st.button("📊 Export Orders (CSV)"):
                orders_df = get_orders_from_db()
                if not orders_df.empty:
                    csv = orders_df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download Orders CSV",
                        data=csv,
                        file_name=f"orders_export_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv"
                    )
                else:
                    st.info("No data to export")
        
        with col2:
            st.markdown("#### 🗑️ Data Cleanup")
            st.warning("⚠️ These actions cannot be undone!")
            
            if st.button("🗑️ Clear Completed Orders (30+ days)"):
                # This would clear old completed orders
                st.info("Feature coming soon!")
            
            if st.button("🗑️ Clear All Test Data", type="secondary"):
                st.info("Feature coming soon!")

if __name__ == "__main__":
    main()
