import streamlit as st 
from models.file import get_all_results, load_json_data, save_json_data
import plotly.express as px
from datetime import datetime
import pandas as pd
from template.ui import register_user


def display_admin_dashboard():
    """Display comprehensive admin dashboard"""
    st.markdown('<h1 class="main-header">Admin Dashboard</h1>', unsafe_allow_html=True)
    
    # Admin navigation tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 System Overview", 
        "👥 User Management", 
        "📈 Analytics & Reports", 
        "🎯 Question Management"
    ])
    
    with tab1:
        display_system_overview()
    
    with tab2:
        display_user_management()
    
    with tab3:
        display_admin_analytics()
    
    with tab4:
        display_question_management()
    


def display_system_overview():
    """Display system overview for admin"""
    st.markdown("### 📊 System Overview")
    
    all_results = get_all_results()
    all_users = load_json_data('users.json')
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_users = len(all_users)
        user_roles = [user['role'] for user in all_users.values()]
        admin_count = user_roles.count('admin')
        regular_users = total_users - admin_count
        st.metric("Total Users", total_users, delta=f"{regular_users} regular, {admin_count} admin")
    
    with col2:
        total_exams = sum(len(user_results) for user_results in all_results.values())
        st.metric("Total Exams Taken", total_exams)
    
    with col3:
        if all_results:
            all_scores = [result['percentage'] for user_results in all_results.values() 
                         for result in user_results]
            avg_system_score = sum(all_scores) / len(all_scores) if all_scores else 0
            st.metric("System Average Score", f"{avg_system_score:.1f}%")
        else:
            st.metric("System Average Score", "N/A")
    
    with col4:
        active_users = len([user for user in all_results.keys() if all_results[user]])
        st.metric("Active Users", active_users, delta=f"{((active_users/total_users)*100):.1f}% engagement" if total_users > 0 else "0% engagement")
    
    # Recent activity
    st.markdown("### 📅 Recent Activity")
    
    if all_results:
        recent_activities = []
        for username, user_results in all_results.items():
            for result in user_results[-3:]:  # Last 3 results per user
                recent_activities.append({
                    'User': username,
                    'Subject': result['subcategory'],
                    'Score': f"{result['score']}/{result['total']}",
                    'Percentage': f"{result['percentage']:.1f}%",
                    'Date': result['timestamp'][:10],
                    'Time': result['timestamp'][11:16]
                })
        
        if recent_activities:
            # Sort by timestamp (most recent first)
            recent_activities.sort(key=lambda x: x['Date'] + x['Time'], reverse=True)
            df_recent = pd.DataFrame(recent_activities[:10])  # Show last 10 activities
            st.dataframe(df_recent, use_container_width=True, hide_index=True)
        else:
            st.info("No recent activity to display.")
    else:
        st.info("No user activity data available.")
    

def display_user_management():
    """Display user management interface"""
    st.markdown("### 👥 User Management")
    
    all_users = load_json_data('users.json')
    all_results = get_all_results()
    
    # User statistics
    if all_users:
        user_data = []
        for username, user_info in all_users.items():
            user_results = all_results.get(username, [])
            
            user_data.append({
                'Username': username,
                'Role': user_info['role'].title(),
                'Registered': user_info['created_at'][:10],
                'Total Exams': len(user_results),
                'Avg Score (%)': f"{sum(r['percentage'] for r in user_results) / len(user_results):.1f}" if user_results else "N/A",
                'Last Activity': max(r['timestamp'][:10] for r in user_results) if user_results else "Never"
            })
        
        df_users = pd.DataFrame(user_data)

        # Display user data without filters
        st.dataframe(df_users, use_container_width=True, hide_index=True)
        
        # User actions
        st.markdown("### 🔧 Admin Actions")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Create New Admin User**")
            with st.form("create_admin"):
                new_admin_username = st.text_input("Admin Username")
                new_admin_password = st.text_input("Admin Password", type="password")
                
                if st.form_submit_button("Create Admin"):
                    if new_admin_username and new_admin_password:
                        success, message = register_user(new_admin_username, new_admin_password, "admin")
                        if success:
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)
        
        # Export user data
        with col2:
            st.markdown("**Export User Data**")
            if st.button("📥 Export User List to CSV"):
                csv = df_users.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"user_list_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
    else:
        st.warning("No users found in the system.")

def display_admin_analytics():
    """Display advanced analytics for admin"""
    st.markdown("### 📈 Analytics & Reports")
    
    all_results = get_all_results()
    
    if not all_results:
        st.info("No exam data available for analysis.")
        return
    
    # Comprehensive analytics data
    analytics_data = []
    for username, user_results in all_results.items():
        for result in user_results:
            analytics_data.append({
                'user': username,
                'category': result['category'],
                'subcategory': result['subcategory'],
                'score': result['score'],
                'total': result['total'],
                'percentage': result['percentage'],
                'date': result['timestamp'][:10],
                'month': result['timestamp'][:7]
            })
    
    df_analytics = pd.DataFrame(analytics_data)
    
    # Performance overview charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Category performance
        category_performance = df_analytics.groupby('subcategory').agg({
            'percentage': ['mean', 'count', 'std']
        }).round(2)
        category_performance.columns = ['Avg_Score', 'Total_Attempts', 'Std_Dev']
        category_performance = category_performance.reset_index()
        
        fig1 = px.bar(category_performance, x='subcategory', y='Avg_Score',
                     color='Total_Attempts',
                    #    size='Total_Attempts',
                     title='Average Performance by Category',
                     labels={'Avg_Score': 'Average Score (%)', 'subcategory': 'Category'})
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        # Monthly trend
        monthly_stats = df_analytics.groupby('month').agg({
            'percentage': 'mean',
            'user': 'nunique'
        }).round(2)
        monthly_stats.columns = ['Avg_Score', 'Active_Users']
        monthly_stats = monthly_stats.reset_index()
        
        fig2 = px.line(monthly_stats, x='month', y='Avg_Score',
                      title='Monthly Performance Trend',
                      labels={'Avg_Score': 'Average Score (%)', 'month': 'Month'})
        st.plotly_chart(fig2, use_container_width=True)
    

    # Performance by category (box plot)
    fig4 = px.box(df_analytics, x='subcategory', y='percentage',
                 title='Performance Distribution by Category',
                 labels={'percentage': 'Score (%)', 'subcategory': 'Category'})
    st.plotly_chart(fig4, use_container_width=True)
    
    # Export analytics
    if st.button("📥 Export Analytics Data"):
        csv = df_analytics.to_csv(index=False)
        st.download_button(
            label="Download Analytics CSV",
            data=csv,
            file_name=f"exam_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

def display_question_management():
    """Display question management interface"""
    st.markdown("### 🎯 Question Bank Management")
    
    questions = load_json_data('questions.json')
    
    if not questions:
        st.error("Question database not found!")
        return
    
    # Question statistics
    st.markdown("#### 📈 Question Bank Overview")
    
    question_stats = []
    for category, subcategories in questions.items():
        for subcategory, question_list in subcategories.items():
            question_stats.append({
                'Category': category.title(),
                'Subcategory': subcategory,
                'Total Questions': len(question_list),
                'Status': '🟢 Good' if len(question_list) >= 10 else '🟡 Limited' if len(question_list) >= 5 else '🔴 Low'
            })
    
    df_questions = pd.DataFrame(question_stats)
    st.dataframe(df_questions, use_container_width=True, hide_index=True)
    
    # Add new question form
    st.markdown("#### ➕ Add New Question")
    
    with st.form("add_question"):
        col1, col2 = st.columns(2)
        
        with col1:
            category = st.selectbox("Select Category", 
                                  options=list(questions.keys()),
                                  format_func=lambda x: x.title())
        
        with col2:
            if category:
                subcategory = st.selectbox("Select Subcategory",
                                         options=list(questions[category].keys()))
        
        question_text = st.text_area("Question", placeholder="Enter your question here...")
        
        option_a = st.text_input("Option A", placeholder="Enter option A")
        option_b = st.text_input("Option B", placeholder="Enter option B")
        option_c = st.text_input("Option C", placeholder="Enter option C")
        option_d = st.text_input("Option D", placeholder="Enter option D")
        
        correct_answer = st.selectbox("Correct Answer", ["A", "B", "C", "D"])
        
        if st.form_submit_button("Add Question"):
            if all([question_text, option_a, option_b, option_c, option_d]):
                new_question = {
                    "question": question_text,
                    "options": [f"A) {option_a}", f"B) {option_b}", 
                              f"C) {option_c}", f"D) {option_d}"],
                    "answer": correct_answer
                }
                
                questions[category][subcategory].append(new_question)
                
                if save_json_data('questions.json', questions):
                    st.success("Question added successfully! 🎉")
                    st.rerun()
                else:
                    st.error("Failed to save question.")
            else:
                st.warning("Please fill in all fields.")
    
    # View and manage existing questions
    st.markdown("#### 👀 View Existing Questions")
    
    if st.checkbox("Show Question Details"):
        selected_category = st.selectbox("Choose Category to View", 
                                       options=list(questions.keys()),
                                       format_func=lambda x: x.title(),
                                       key="view_category")
        
        if selected_category:
            selected_subcategory = st.selectbox("Choose Subcategory to View",
                                              options=list(questions[selected_category].keys()),
                                              key="view_subcategory")
            
            if selected_subcategory:
                question_list = questions[selected_category][selected_subcategory]
                
                for i, q in enumerate(question_list, 1):
                    with st.expander(f"Question {i}: {q['question'][:50]}..."):
                        st.write(f"**Question:** {q['question']}")
                        for option in q['options']:
                            st.write(f"- {option}")
                        st.write(f"**Correct Answer:** {q['answer']}")
