import streamlit as st
from models.file import load_json_data, register_user
from views.admin import display_admin_dashboard
from views.user import display_user_dashboard, display_exam_results, display_performance_insights, display_results_history, conduct_exam
from models.file import initialize_database
from template.ui import display_login_form, display_register_form, display_welcome_page, configure_page


def main():
    """Main application function"""
    configure_page()
    initialize_database()
    
    # Initialize session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    if 'nav_selection' not in st.session_state:
        st.session_state.nav_selection = None
    
    # Create default admin user with strong password
    users = load_json_data('users.json')
    if 'admin' not in users:
        register_user('admin', 'Admin@123', 'admin')
    
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-info">
            <h3>🎓 Online Examination System</h3>
            <p>Your gateway to knowledge assessment and skill development</p>
        </div>
        """, unsafe_allow_html=True)
        
        if not st.session_state.logged_in:
            st.markdown("### 🔐 Access Portal")
            auth_option = st.radio("Choose an option:", ["Login", "Register"])
        else:
            st.markdown(f"### 👋 Welcome, {st.session_state.username}!")
            st.markdown(f"**Role:** {st.session_state.role.title()}")
            
            # Role-based navigation
            if st.session_state.role == "admin":
                st.markdown("### 👑 Admin Navigation")
                st.info("You are logged in as an Administrator. You have access to the full admin dashboard with system management capabilities.")
                
                if st.button("🚪 Logout", use_container_width=True):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.rerun()
            else:
                st.markdown("### 📚 Student Navigation")
                nav_options = ["🏠 Dashboard", "🎯 Take Exam", "📊 My Results", "🔍 Performance Insights"]
                
                # Handle navigation selection
                for option in nav_options:
                    if st.button(option, use_container_width=True):
                        st.session_state.nav_selection = option
                        # Clear exam-related states when switching navigation
                        if option != "🎯 Take Exam":
                            for key in ['exam_started', 'show_results', 'exam_results', 'questions', 
                                       'current_question', 'user_answers', 'selected_category', 
                                       'selected_subcategory', 'show_subcategories']:
                                if key in st.session_state:
                                    del st.session_state[key]
                        st.rerun()
                
                st.markdown("---")
                
                if st.button("🚪 Logout", use_container_width=True):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.rerun()
    
    # Main content
    if not st.session_state.logged_in:
        # Show welcome page and auth forms
        if 'auth_option' not in locals():
            auth_option = "Login"
        
        if auth_option == "Login":
            col1, col2 = st.columns([2, 1])
            with col1:
                display_welcome_page()
            with col2:
                display_login_form()
        else:
            col1, col2 = st.columns([2, 1])
            with col1:
                display_welcome_page()
            with col2:
                display_register_form()
                
        st.markdown("---")
        st.warning("⚠️ **Note:** For regular users, create a new account with strong password meeting the requirements.")
        
    else:
        # Role-based content display
        if st.session_state.role == "admin":
            # Admin-only interface
            display_admin_dashboard()
        else:
            # Regular user interface
            # Show exam results if available
            if st.session_state.get('show_results', False):
                display_exam_results()
            else:
                # Handle navigation for regular users
                nav_selection = st.session_state.get('nav_selection', '🏠 Dashboard')
                
                if nav_selection == "🏠 Dashboard":
                    display_user_dashboard()
                elif nav_selection == "🎯 Take Exam":
                    conduct_exam()
                elif nav_selection == "📊 My Results":
                    display_results_history()
                elif nav_selection == "🔍 Performance Insights":
                    display_performance_insights()

if __name__ == "__main__":
    main()



