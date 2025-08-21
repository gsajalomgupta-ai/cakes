# 🧁 Gupta's Bakery - Complete Web Application

A comprehensive, feature-rich bakery management web application built with Python and Streamlit. This application provides a complete online ordering system for customers and a powerful dashboard for bakery owners.

![Gupta's Bakery](https://images.unsplash.com/photo-1578985545062-69928b1d9587?ixlib=rb-4.0.3&w=800)

## 🌟 Features

### 🛒 Customer Experience
- **Animated Welcome Screen**: Beautiful welcome animation with bakery branding
- **Step-by-Step Ordering**: Guided 5-step ordering process
- **Rich Cake Catalog**: 8+ cake varieties with high-quality images
- **Advanced Customization**: 
  - Multiple flavors per cake
  - Custom text on cakes
  - Size options (1kg, 1.5kg, 2kg)
  - Design choices (Standard, Photo Print, Custom, Premium)
- **Smart Delivery System**:
  - Free delivery within 4km
  - Distance-based pricing (4-10km: ₹100, 10-20km: ₹200, 20km+: ₹300)
  - Store pickup option
- **Multiple Payment Options**:
  - Cash on Delivery
  - Credit/Debit Cards
  - UPI Payments
  - Net Banking
- **Order Tracking**: Real-time order status checking
- **Customer Support**: Comprehensive help system

### 👨‍💼 Owner Dashboard
- **Secure Authentication**: Login-protected owner access
- **Real-time Analytics**: 
  - Daily, weekly, monthly statistics
  - Revenue tracking
  - Order completion rates
- **Order Management**:
  - View all orders with detailed information
  - Update order status (pending → confirmed → completed)
  - Filter and search functionality
- **Visual Reports**: Charts and graphs using Plotly
- **Data Export**: CSV export functionality
- **Settings Management**: Store configuration and preferences

### 📞 Customer Support System
- **Multi-channel Support**: Phone, Email, WhatsApp, In-store
- **Order Status Lookup**: Customer self-service order tracking
- **FAQ System**: Comprehensive frequently asked questions
- **Feedback Collection**: Customer satisfaction surveys
- **Support Ticket System**: Structured customer inquiry handling

### ✨ Technical Features
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Live Animations**: CSS keyframe animations throughout the app
- **Database Integration**: SQLite database for order management
- **Session Management**: Persistent cart and user session handling
- **Data Validation**: Form validation and error handling
- **Professional UI**: Custom CSS with gradient backgrounds and hover effects

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
# If using git
git clone <repository-url>
cd cakes

# Or download and extract the ZIP file
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will start and be available at `http://localhost:8501`

## 🖥️ Usage Guide

### 🛒 For Customers

1. **Welcome Page**: 
   - Enjoy the animated welcome message
   - Learn about bakery features
   - Click "Start Shopping" to begin

2. **Browse Cakes**:
   - View 8+ cake varieties with images and prices
   - Filter by category or price range
   - Add desired cakes to cart

3. **Customize Order**:
   - Select quantities and flavors
   - Add custom text for cakes
   - Choose sizes and special designs
   - Review total pricing

4. **Delivery Setup**:
   - Choose delivery or pickup
   - Enter delivery address and customer details
   - Select preferred delivery time
   - Review delivery charges

5. **Payment & Confirmation**:
   - Choose payment method
   - Review order summary
   - Accept terms and conditions
   - Place order and receive confirmation

### 👨‍💼 For Owners

1. **Access Owner Dashboard**:
   - Navigate to "Owner Dashboard" page
   - Login with credentials: `username: owner`, `password: bakery123`

2. **Overview Tab**:
   - View daily/weekly/monthly statistics
   - Check pending orders requiring attention
   - Monitor recent activity

3. **Orders Tab**:
   - View all orders with filtering options
   - Update order status (Confirm/Complete/Cancel)
   - Access detailed customer and order information

4. **Analytics Tab**:
   - View charts for daily orders and revenue
   - Monitor order status distribution
   - Check payment method preferences
   - Identify popular items

5. **Settings Tab**:
   - Update store information
   - Configure notification preferences
   - Export order data
   - Manage data cleanup

### 📞 Customer Support

1. **Contact Methods**:
   - Phone: +91 98765 43210
   - Email: orders@guptasbakery.com
   - WhatsApp: +91 98765 43210
   - In-store visits

2. **Order Status Check**:
   - Enter Order ID to track progress
   - View detailed order information
   - See order timeline visualization

3. **FAQ Section**:
   - Comprehensive answers to common questions
   - Topics: ordering, delivery, payments, customization

4. **Feedback System**:
   - Submit ratings and reviews
   - Upload photos of orders
   - Provide suggestions and complaints

## 📊 Database Schema

The application uses SQLite database with the following tables:

### Orders Table
```sql
CREATE TABLE orders (
    id TEXT PRIMARY KEY,
    customer_name TEXT,
    customer_phone TEXT,
    customer_email TEXT,
    customer_address TEXT,
    items TEXT,                    -- JSON string of cart items
    total_amount REAL,
    delivery_option TEXT,
    delivery_address TEXT,
    payment_method TEXT,
    order_date TEXT,
    status TEXT DEFAULT 'pending',
    special_instructions TEXT
);
```

### Cakes Table (Future Enhancement)
```sql
CREATE TABLE cakes (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL,
    flavors TEXT,               -- JSON string of available flavors
    image_url TEXT,
    description TEXT,
    category TEXT
);
```

## 🎨 Customization

### Adding New Cakes
Edit the `get_cake_data()` function in `app.py`:

```python
def get_cake_data():
    return [
        {
            "id": 9,
            "name": "Your Cake Name",
            "price": 2000.00,
            "flavors": ["Vanilla", "Chocolate"],
            "image_url": "your-image-url",
            "description": "Cake description",
            "category": "Your Category"
        }
        # ... existing cakes
    ]
```

### Modifying Delivery Charges
Update the delivery charge logic in `show_delivery_options()` function:

```python
delivery_charge = 0
if "4-10 km" in distance:
    delivery_charge = 100  # Modify this value
elif "10-20 km" in distance:
    delivery_charge = 200  # Modify this value
# Add more distance ranges as needed
```

### Customizing Themes
Modify the CSS in `load_css()` function to change colors, fonts, and animations:

```python
def load_css():
    st.markdown("""
    <style>
    .main-header {
        color: #your-color;     # Change header color
        font-family: 'Your-Font', sans-serif;  # Change font
    }
    # ... modify other styles
    </style>
    """, unsafe_allow_html=True)
```

## 📱 Mobile Responsiveness

The application is designed to be mobile-friendly:
- Responsive column layouts
- Touch-friendly buttons and inputs
- Optimized image sizing
- Mobile-appropriate fonts and spacing

## 🔒 Security Features

- Owner dashboard authentication
- Input validation and sanitization
- SQL injection prevention
- XSS protection through Streamlit's built-in security
- Session state management

## 🚀 Deployment Options

### Local Development
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push code to GitHub repository
2. Connect repository to Streamlit Cloud
3. Deploy with one click

### Heroku Deployment
1. Create `Procfile`:
```
web: sh setup.sh && streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/
echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

### Docker Deployment
Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 🛠️ Troubleshooting

### Common Issues

1. **Database not found error**:
   - Ensure the `data/` folder exists
   - Run the app once to automatically create the database

2. **Module not found errors**:
   - Install all requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Images not loading**:
   - Check internet connection for external image URLs
   - Verify image URLs are accessible

4. **Port already in use**:
   - Use different port: `streamlit run app.py --server.port 8502`
   - Or kill the existing process

### Performance Optimization

1. **Image Loading**:
   - Use local images instead of external URLs for better performance
   - Optimize image sizes and formats

2. **Database Queries**:
   - Add indexes for frequently queried columns
   - Implement pagination for large datasets

3. **Caching**:
   - Use `@st.cache_data` for expensive computations
   - Cache database connections

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Developer Notes

### Code Structure
```
cakes/
├── app.py                          # Main application file
├── requirements.txt                # Python dependencies
├── README.md                      # This file
├── data/                          # Database storage
│   └── bakery.db                 # SQLite database (auto-created)
├── pages/                        # Additional Streamlit pages
│   ├── 1_👨‍💼_Owner_Dashboard.py    # Owner management interface
│   └── 2_📞_Customer_Support.py   # Customer support system
├── assets/                       # Static assets (future use)
│   └── images/                   # Image storage
└── utils/                        # Utility functions (future use)
```

### Key Functions
- `main()`: Main application controller
- `show_welcome_animation()`: Animated welcome screen
- `show_cake_catalog()`: Product display system
- `show_customization_page()`: Order customization
- `show_delivery_options()`: Delivery management
- `show_payment_page()`: Payment processing
- `calculate_total()`: Price calculation with customizations
- `place_order()`: Order submission and database storage

## 📞 Support

For technical support or questions:
- **Email**: support@guptasbakery.com
- **Phone**: +91 98765 43210
- **Documentation**: This README file
- **Issues**: Use the GitHub Issues tab

## 🎉 Acknowledgments

- **Streamlit Team**: For the amazing framework
- **Plotly**: For beautiful charts and visualizations
- **Unsplash**: For high-quality stock images
- **Google Fonts**: For beautiful typography
- **Font Awesome**: For icons and symbols

---

**Made with ❤️ for Gupta's Bakery**

*Bringing sweetness to your digital doorstep!* 🧁✨
