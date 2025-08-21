import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
import uuid

# Set page configuration
st.set_page_config(
    page_title="📞 Customer Support - Gupta's Bakery",
    page_icon="📞",
    layout="wide"
)

# Custom CSS
def load_support_css():
    st.markdown("""
    <style>
    .support-header {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .contact-card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        border-top: 5px solid #4facfe;
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .contact-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    .contact-icon {
        font-size: 3rem;
        margin-bottom: 15px;
    }
    
    .faq-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        border-left: 4px solid #4facfe;
    }
    
    .order-status-card {
        background: white;
        border-radius: 10px;
        padding: 20px;
        border: 2px solid #e0e0e0;
        margin: 15px 0;
    }
    
    .status-found {
        border-left: 5px solid #4caf50;
    }
    
    .status-not-found {
        border-left: 5px solid #f44336;
    }
    </style>
    """, unsafe_allow_html=True)

def get_order_status(order_id):
    try:
        conn = sqlite3.connect('data/bakery.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE id = ?", (order_id,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            columns = ['id', 'customer_name', 'customer_phone', 'customer_email', 
                      'customer_address', 'items', 'total_amount', 'delivery_option',
                      'delivery_address', 'payment_method', 'order_date', 'status', 
                      'special_instructions']
            return dict(zip(columns, result))
        return None
    except:
        return None

def submit_support_ticket(customer_info):
    try:
        # In a real app, this would send email/SMS to support team
        # For demo, we'll just show success message
        return True
    except:
        return False

def main():
    load_support_css()
    
    # Header
    st.markdown("""
    <div class="support-header">
        <h1>📞 Customer Support</h1>
        <p>We're here to help! Get in touch with us for any questions or concerns</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Main tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📞 Contact Us", "📋 Order Status", "❓ FAQ", "📝 Feedback"])
    
    with tab1:
        show_contact_page()
    
    with tab2:
        show_order_status_page()
    
    with tab3:
        show_faq_page()
    
    with tab4:
        show_feedback_page()

def show_contact_page():
    st.markdown("## 📞 Get In Touch")
    
    # Contact methods
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="contact-card">
            <div class="contact-icon">📱</div>
            <h3>Phone</h3>
            <p><strong>+91 98765 43210</strong></p>
            <p>9 AM - 9 PM (Daily)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="contact-card">
            <div class="contact-icon">📧</div>
            <h3>Email</h3>
            <p><strong>orders@guptasbakery.com</strong></p>
            <p>Response within 2 hours</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="contact-card">
            <div class="contact-icon">💬</div>
            <h3>WhatsApp</h3>
            <p><strong>+91 98765 43210</strong></p>
            <p>Quick responses</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="contact-card">
            <div class="contact-icon">📍</div>
            <h3>Visit Us</h3>
            <p><strong>123 Main Street</strong></p>
            <p>City Center, Your City</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Contact form
    st.markdown("## 📝 Send Us a Message")
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Your Name:", placeholder="Enter your full name")
        phone = st.text_input("Phone Number:", placeholder="+91 XXXXX XXXXX")
        email = st.text_input("Email Address:", placeholder="your.email@gmail.com")
        subject = st.selectbox("Subject:", [
            "General Inquiry",
            "Order Issue",
            "Custom Cake Request",
            "Delivery Query",
            "Payment Issue",
            "Complaint",
            "Compliment",
            "Other"
        ])
    
    with col2:
        order_id = st.text_input("Order ID (if applicable):", placeholder="Enter order ID")
        priority = st.selectbox("Priority:", ["Low", "Medium", "High", "Urgent"])
        message = st.text_area("Your Message:", 
                              height=150,
                              placeholder="Please describe your inquiry or issue in detail...")
    
    if st.button("📨 Send Message", use_container_width=True):
        if name and phone and email and message:
            # Create support ticket
            ticket_data = {
                'id': str(uuid.uuid4())[:8].upper(),
                'name': name,
                'phone': phone,
                'email': email,
                'subject': subject,
                'order_id': order_id,
                'priority': priority,
                'message': message,
                'timestamp': datetime.now().isoformat()
            }
            
            if submit_support_ticket(ticket_data):
                st.success(f"✅ Message sent successfully! Ticket ID: {ticket_data['id']}")
                st.info("We'll get back to you within 2 hours during business hours.")
            else:
                st.error("❌ Failed to send message. Please try again or contact us directly.")
        else:
            st.error("❌ Please fill in all required fields!")

def show_order_status_page():
    st.markdown("## 📋 Check Your Order Status")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        order_id = st.text_input("Enter your Order ID:", 
                                placeholder="e.g., ABC123XY",
                                help="You can find your order ID in the confirmation email/SMS")
        
        if st.button("🔍 Check Status", use_container_width=True):
            if order_id:
                order = get_order_status(order_id.upper())
                
                if order:
                    st.markdown(f"""
                    <div class="order-status-card status-found">
                        <h3>✅ Order Found!</h3>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Order details
                    col_a, col_b = st.columns(2)
                    
                    with col_a:
                        st.markdown("### 📋 Order Information")
                        st.write(f"**Order ID:** {order['id']}")
                        st.write(f"**Date:** {pd.to_datetime(order['order_date']).strftime('%Y-%m-%d %H:%M')}")
                        st.write(f"**Status:** {order['status'].upper()}")
                        st.write(f"**Total Amount:** ₹{order['total_amount']:,.2f}")
                        
                        # Status indicator
                        status_color = {
                            'pending': '#ff9800',
                            'confirmed': '#4caf50', 
                            'completed': '#2196f3',
                            'cancelled': '#f44336'
                        }
                        
                        st.markdown(f"""
                        <div style="background: {status_color.get(order['status'], '#gray')}; 
                                    color: white; padding: 10px; border-radius: 5px; 
                                    text-align: center; margin: 10px 0;">
                            <strong>Current Status: {order['status'].upper()}</strong>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col_b:
                        st.markdown("### 👤 Customer Details")
                        st.write(f"**Name:** {order['customer_name']}")
                        st.write(f"**Phone:** {order['customer_phone']}")
                        st.write(f"**Payment Method:** {order['payment_method']}")
                        st.write(f"**Delivery Option:** {order['delivery_option']}")
                        
                        if order['special_instructions']:
                            st.write(f"**Special Instructions:** {order['special_instructions']}")
                    
                    # Status timeline
                    st.markdown("### 📈 Order Timeline")
                    
                    statuses = ['pending', 'confirmed', 'completed']
                    current_status = order['status']
                    current_index = statuses.index(current_status) if current_status in statuses else 0
                    
                    timeline_html = "<div style='display: flex; justify-content: space-between; margin: 20px 0;'>"
                    
                    for i, status in enumerate(statuses):
                        if i <= current_index:
                            color = "#4caf50"
                            icon = "✅"
                        else:
                            color = "#ccc"
                            icon = "⏳"
                        
                        timeline_html += f"""
                        <div style="text-align: center; flex: 1;">
                            <div style="width: 40px; height: 40px; border-radius: 50%; 
                                        background: {color}; color: white; display: flex; 
                                        align-items: center; justify-content: center; 
                                        margin: 0 auto 10px auto; font-size: 1.2rem;">
                                {icon}
                            </div>
                            <p style="margin: 0; font-weight: bold; color: {color};">
                                {status.title()}
                            </p>
                        </div>
                        """
                    
                    timeline_html += "</div>"
                    st.markdown(timeline_html, unsafe_allow_html=True)
                    
                else:
                    st.markdown(f"""
                    <div class="order-status-card status-not-found">
                        <h3>❌ Order Not Found</h3>
                        <p>We couldn't find an order with ID: <strong>{order_id.upper()}</strong></p>
                        <p>Please check your order ID and try again, or contact us for assistance.</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.error("Please enter an Order ID!")
    
    # Help section
    st.markdown("---")
    st.markdown("### 💡 Need Help?")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("📧 **Lost your Order ID?**\nCheck your email confirmation or SMS for the order ID.")
    
    with col2:
        st.info("❓ **Have questions?**\nContact us at +91 98765 43210 or use the contact form.")
    
    with col3:
        st.info("🕒 **Order taking too long?**\nWe'll be happy to check on your order status personally.")

def show_faq_page():
    st.markdown("## ❓ Frequently Asked Questions")
    
    faqs = [
        {
            "question": "How far in advance should I place my order?",
            "answer": "For regular cakes, we recommend ordering at least 24 hours in advance. For custom designed cakes, please order 48-72 hours in advance to ensure we have enough time to create your perfect cake."
        },
        {
            "question": "Do you deliver on the same day?",
            "answer": "Yes! Same-day delivery is available for orders placed before 2 PM, subject to availability. Additional rush charges may apply."
        },
        {
            "question": "What is your delivery area?",
            "answer": "We deliver within 20km of our bakery. Delivery is FREE within 4km. Beyond that, delivery charges apply: 4-10km: ₹100, 10-20km: ₹200, Above 20km: ₹300."
        },
        {
            "question": "Can I cancel or modify my order?",
            "answer": "Orders can be cancelled or modified up to 4 hours before the scheduled delivery time. Custom designed cakes cannot be cancelled once preparation has started."
        },
        {
            "question": "What payment methods do you accept?",
            "answer": "We accept Cash on Delivery, Credit/Debit Cards, UPI payments, and Net Banking. Payment is required at the time of order confirmation for custom cakes."
        },
        {
            "question": "Do you cater to dietary restrictions?",
            "answer": "Yes! We offer sugar-free, eggless, and gluten-free options. Please specify your dietary requirements when placing the order."
        },
        {
            "question": "What if I'm not satisfied with my order?",
            "answer": "Your satisfaction is our priority! If you're not completely satisfied, contact us within 2 hours of delivery for a full refund or replacement."
        },
        {
            "question": "Can I add a custom message or photo on the cake?",
            "answer": "Absolutely! We offer custom text and photo printing services. Photo printing costs an additional ₹300, and custom designs range from ₹500-₹800."
        },
        {
            "question": "How do I track my order?",
            "answer": "You'll receive an order confirmation with a tracking ID. Use the 'Order Status' section to check your order progress, or call us directly."
        },
        {
            "question": "What are your store hours?",
            "answer": "We're open daily from 9 AM to 9 PM. Online orders can be placed 24/7, and we'll process them during business hours."
        }
    ]
    
    for i, faq in enumerate(faqs):
        with st.expander(f"❓ {faq['question']}"):
            st.markdown(f"""
            <div class="faq-card">
                {faq['answer']}
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🤔 Didn't find your answer?")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📞 Contact Support", use_container_width=True):
            st.switch_page("pages/2_📞_Customer_Support.py")

def show_feedback_page():
    st.markdown("## 📝 We Value Your Feedback")
    
    st.markdown("""
    Your feedback helps us improve our service and create better experiences for all our customers. 
    Please take a moment to share your thoughts!
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Your Name:")
        email = st.text_input("Email Address:")
        order_id = st.text_input("Order ID (optional):")
        
        rating = st.select_slider(
            "Overall Experience:",
            options=["😞 Poor", "😐 Fair", "😊 Good", "😃 Very Good", "🤩 Excellent"],
            value="😊 Good"
        )
    
    with col2:
        feedback_type = st.selectbox("Feedback Type:", [
            "General Feedback",
            "Service Quality",
            "Product Quality", 
            "Delivery Experience",
            "Website Experience",
            "Suggestion",
            "Complaint",
            "Compliment"
        ])
        
        would_recommend = st.radio(
            "Would you recommend us to friends?",
            ["Yes, definitely!", "Probably yes", "Maybe", "Probably not", "No"]
        )
    
    feedback_text = st.text_area(
        "Your Detailed Feedback:",
        height=150,
        placeholder="Please share your experience, suggestions, or any issues you encountered..."
    )
    
    # File upload for images
    uploaded_file = st.file_uploader(
        "Upload a photo (optional):", 
        type=['png', 'jpg', 'jpeg'],
        help="You can upload a photo of your order or any relevant image"
    )
    
    if st.button("📨 Submit Feedback", use_container_width=True):
        if name and email and feedback_text:
            # Create feedback entry
            feedback_data = {
                'id': str(uuid.uuid4())[:8].upper(),
                'name': name,
                'email': email,
                'order_id': order_id,
                'rating': rating,
                'feedback_type': feedback_type,
                'would_recommend': would_recommend,
                'feedback_text': feedback_text,
                'timestamp': datetime.now().isoformat()
            }
            
            st.success("✅ Thank you for your feedback!")
            st.balloons()
            
            st.markdown(f"""
            <div style="background: linear-gradient(45deg, #4facfe, #00f2fe); 
                        color: white; padding: 20px; border-radius: 10px; 
                        text-align: center; margin: 20px 0;">
                <h3>🙏 Feedback Received!</h3>
                <p>Reference ID: {feedback_data['id']}</p>
                <p>We truly appreciate you taking the time to share your experience with us.</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Special handling for negative feedback
            if "Poor" in rating or "Complaint" in feedback_type:
                st.error("🚨 We're sorry to hear about your experience! Our team will contact you within 2 hours to resolve this issue.")
        else:
            st.error("❌ Please fill in all required fields!")
    
    st.markdown("---")
    
    # Testimonials section
    st.markdown("### 💬 What Our Customers Say")
    
    testimonials = [
        {
            "name": "Priya Sharma",
            "rating": "🤩 Excellent",
            "text": "Amazing cakes and wonderful service! The chocolate truffle cake was absolutely delicious. Highly recommended!",
            "order": "Birthday Cake"
        },
        {
            "name": "Rajesh Kumar", 
            "rating": "😃 Very Good",
            "text": "Great customization options and timely delivery. The custom design exactly matched what we wanted.",
            "order": "Anniversary Cake"
        },
        {
            "name": "Sneha Patel",
            "rating": "🤩 Excellent", 
            "text": "Best bakery in the city! Fresh ingredients, creative designs, and reasonable prices. Will order again!",
            "order": "Wedding Cake"
        }
    ]
    
    cols = st.columns(3)
    for i, testimonial in enumerate(testimonials):
        with cols[i]:
            st.markdown(f"""
            <div class="contact-card">
                <h4>{testimonial['name']}</h4>
                <p><strong>{testimonial['rating']}</strong></p>
                <p style="font-style: italic;">"{testimonial['text']}"</p>
                <p><small>Order: {testimonial['order']}</small></p>
            </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
