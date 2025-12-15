import streamlit as st
from validation.valid import validate_password, validate_username
from models.file import authenticate_user, register_user

def configure_page():
    """Configure Streamlit page"""
    st.set_page_config(
        page_title="Online Examination System",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .sub-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #333;
        margin: 1rem 0;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    
    .warning-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    
    .question-card {
        background: black;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .sidebar-info {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 20px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    </style>
    """, unsafe_allow_html=True)

def display_welcome_page():
    """Display welcome/landing page"""
    st.markdown('<h1 class="main-header">🎓 Online Examination System</h1>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])

    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>Technical</h3>
            <p>AI, ML, Cybersecurity, DS</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>Business</h3>
            <p>Sales, Marketing, Management</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>Analytics</h3>
            <p>Performance Insights & Reports</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>Progress</h3>
            <p>Track Your Learning Journey</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    ### 🌟 Features
    
    - **Multiple Categories**: Technical and Non-Technical subjects
    - **Detailed Analytics**: Performance insights and progress tracking
    - **Instant Results**: Immediate feedback with detailed explanations
    - **User Management**: Secure login and registration system
    - **Admin Panel**: Comprehensive system management tools
    - **Export Reports**: Download your performance reports
    """)

def display_login_form():
    """Display login form with validation"""
    st.markdown('<h2 class="sub-header">Login</h2>', unsafe_allow_html=True)
    
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter your username", max_chars=20)
        password = st.text_input("Password", type="password", placeholder="Enter your password", max_chars=50)
        
        # Show validation hints
        if username:
            username_valid, username_msg = validate_username(username)
            if not username_valid:
                st.error(f"❌ {username_msg}")
            else:
                st.success(f"✅ {username_msg}")
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            login_button = st.form_submit_button("Login", use_container_width=True)
        
        if login_button:
            if not username or not password:
                st.warning("Please fill in all fields! ")
            else:
                # Validate inputs before attempting login
                username_valid, username_msg = validate_username(username)
                if not username_valid:
                    st.error(f"Invalid username: {username_msg}")
                    return
                
                success, user_data = authenticate_user(username, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.role = user_data['role']
                    st.success(f"Welcome back, {username}! 🎉")
                    st.rerun()
                else:
                    st.error("Invalid username or password! ❌")
                    st.info("💡 Hint: Check your username and password. Remember they are case-sensitive.")

def display_register_form():
    """Display registration form with enhanced validation"""
    st.markdown('<h2 class="sub-header">📝 Register</h2>', unsafe_allow_html=True)
    
    with st.form("register_form"):
        username = st.text_input("Username", placeholder="Choose a username (3-20 characters)", max_chars=20)
        password = st.text_input("Password", type="password", placeholder="Create a strong password (6+ characters)", max_chars=50)
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password", max_chars=50)
        role = st.selectbox("Role", ["User", "Admin"], help="Select your role in the system")
        
        # Real-time validation feedback
        if username:
            username_valid, username_msg = validate_username(username)
            if username_valid:
                st.success(f"✅ {username_msg}")
            else:
                st.error(f"❌ {username_msg}")
        
        if password:
            password_valid, password_msg = validate_password(password)
            if password_valid:
                st.success(f"✅ {password_msg}")
            else:
                st.error(f"❌ {password_msg}")
        
        if password and confirm_password:
            if password == confirm_password:
                st.success("✅ Passwords match")
            else:
                st.error("❌ Passwords do not match")
        
        # Password requirements info
        with st.expander("📋 Password Requirements"):
            st.markdown("""
            **Your password must:**
            - Be at least 6 characters long
            - Contain at least 2 of the following:
              - Uppercase letters (A-Z)
              - Lowercase letters (a-z)
              - Numbers (0-9)
              - Special characters (!@#$%^&*()_+-=[]{}|;:,.<>?)
            """)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            register_button = st.form_submit_button("Register", use_container_width=True)
        
        if register_button:
            if not username or not password or not confirm_password:
                st.warning("Please fill in all fields! ⚠️")
            elif password != confirm_password:
                st.error("Passwords do not match! ❌")
            else:
                success, message = register_user(username, password, role.lower())
                if success:
                    st.success(f"{message} 🎉")
                    st.info("You can now login with your credentials! ℹ️")
                    st.balloons()
                else:
                    st.error(f"{message} ❌")

