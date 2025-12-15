import streamlit as st
from models.file import get_user_results, get_questions_for_category, save_exam_result
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots






def display_user_dashboard():
    """Display user dashboard"""
    st.markdown(f'<h1 class="main-header">Welcome, {st.session_state.username}! </h1>', unsafe_allow_html=True)
    
    # Get user results for dashboard metrics
    user_results = get_user_results(st.session_state.username)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_exams = len(user_results)
        st.metric("Total Exams", total_exams, delta=None)
    
    with col2:
        if user_results:
            avg_score = sum(r['percentage'] for r in user_results) / len(user_results)
            st.metric("Average Score", f"{avg_score:.1f}%", delta=None)
        else:
            st.metric("Average Score", "N/A", delta=None)
    
    with col3:
        if user_results:
            best_score = max(r['percentage'] for r in user_results)
            st.metric("Best Score", f"{best_score:.1f}%", delta=None)
        else:
            st.metric("Best Score", "N/A", delta=None)
    
    with col4:
        if user_results:
            latest_score = user_results[-1]['percentage']
            st.metric("Latest Score", f"{latest_score:.1f}%", delta=None)
        else:
            st.metric("Latest Score", "N/A", delta=None)
    
    # Performance chart
    if user_results:
        # st.markdown("### 📈 Performance Trend")
        
        df = pd.DataFrame(user_results)
        df['date'] = pd.to_datetime(df['timestamp']).dt.date
        df['exam_label'] = df['subcategory'] + ' (' + df['date'].astype(str) + ')'

        
        # Category-wise performance
        st.markdown("### 📊 Category-wise Performance")
        category_performance = df.groupby('subcategory')['percentage'].agg(['mean', 'count']).reset_index()
        category_performance.columns = ['Category', 'Average Score (%)', 'Attempts']
        
        fig2 = px.bar(category_performance, x='Category', y='Average Score (%)',
                     title='Average Performance by Category',
                     color='Average Score (%)',
                     color_continuous_scale='viridis')
        st.plotly_chart(fig2, use_container_width=True)








def display_exam_results():
    """Display exam results"""
    if 'show_results' not in st.session_state or not st.session_state.show_results:
        return
    
    results = st.session_state.exam_results
    score = results['score']
    total = results['total']
    percentage = results['percentage']
    
    st.markdown('<h2 class="sub-header">🎉 Exam Results</h2>', unsafe_allow_html=True)
    
    # Result summary
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Score", f"{score}/{total}")
    with col2:
        st.metric("Percentage", f"{percentage:.1f}%")
    with col3:
        if percentage >= 80:
            grade = "Excellent! 🌟"
            color = "#28a745"
        elif percentage >= 60:
            grade = "Good 👍"
            color = "#17a2b8"
        elif percentage >= 40:
            grade = "Average 📚"
            color = "#ffc107"
        else:
            grade = "Needs Improvement 📖"
            color = "#dc3545"
        
        st.markdown(f'<div style="color: {color}; font-size: 1.5rem; font-weight: bold;">{grade}</div>', 
                   unsafe_allow_html=True)
    
    # Performance feedback
    st.markdown("### 📋 Performance Feedback")
    
    if percentage >= 80:
        feedback = "Outstanding performance! You have strong knowledge in this area."
        recommendation = "Consider advanced courses or specialization in this field."
    elif percentage >= 60:
        feedback = "Good understanding of the concepts."
        recommendation = "Practice more and focus on weak areas for improvement."
    elif percentage >= 40:
        feedback = "Basic understanding present, but needs improvement."
        recommendation = "Study fundamental concepts and practice regularly."
    else:
        feedback = "Requires significant study and practice."
        recommendation = "Start with basics and build foundation knowledge."
    
    st.info(f"**Feedback:** {feedback}")
    st.success(f"**Recommendation:** {recommendation}")
    
    # Detailed results
    if st.checkbox("Show Detailed Results"):
        st.markdown("### 📝 Question-by-Question Analysis")
        
        for i, answer_data in enumerate(results['detailed_answers'], 1):
            status_color = "#28a745" if answer_data['is_correct'] else "#dc3545"
            status_icon = "✅" if answer_data['is_correct'] else "❌"
            
            with st.expander(f"Question {i} {status_icon}"):
                st.write(f"**Question:** {answer_data['question']}")
                st.write(f"**Your Answer:** {answer_data['user_answer']}")
                st.write(f"**Correct Answer:** {answer_data['correct_answer']}")
                st.markdown(f'<div style="color: {status_color}; font-weight: bold;">{"Correct" if answer_data["is_correct"] else "Incorrect"}</div>', 
                           unsafe_allow_html=True)
    
    # Reset button
    if st.button("Take Another Exam", use_container_width=True):
        # Clear all exam-related session state
        for key in ['show_results', 'exam_results', 'questions', 'current_question', 
                   'user_answers', 'selected_category', 'selected_subcategory', 'show_subcategories']:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()










def display_results_history():
    """Display user's exam history"""
    st.markdown('<h2 class="sub-header">📊 My Results</h2>', unsafe_allow_html=True)
    
    results = get_user_results(st.session_state.username)
    
    if not results:
        st.info("No exam history found. Take your first exam to see results here! 🎯")
        return
    
    # Results summary
    df = pd.DataFrame(results)
    
    st.markdown("### 📈 Performance Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Exams", len(results))
    with col2:
        avg_score = df['percentage'].mean()
        st.metric("Average Score", f"{avg_score:.1f}%")
    with col3:
        best_score = df['percentage'].max()
        st.metric("Best Score", f"{best_score:.1f}%")
    with col4:
        latest_score = df['percentage'].iloc[-1]
        st.metric("Latest Score", f"{latest_score:.1f}%")
    
    # Performance trend chart
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    df['exam_label'] = df['subcategory'] + '\n(' + df['date'].astype(str) + ')'
    
    fig = px.line(df, x='exam_label', y='percentage',
                 title='Performance Trend Over Time',
                 labels={'percentage': 'Score (%)', 'exam_label': 'Exams'},
                 markers=True, line_shape='spline')
    fig.update_layout(xaxis_tickangle=-45, height=400)
    st.plotly_chart(fig, use_container_width=True)
    
 
    # Detailed history table
    st.markdown("### 📋 Detailed History")
    
    display_df = df[['subcategory', 'score', 'total', 'percentage', 'date']].copy()
    display_df.columns = ['Subject', 'Score', 'Total', 'Percentage (%)', 'Date']
    display_df = display_df.sort_values('Date', ascending=False)
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    # Export functionality
    if st.button("📥 Export Results to CSV"):
        csv = display_df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"{st.session_state.username}_exam_results.csv",
            mime="text/csv"
        )








def display_performance_insights():
    """Display detailed performance insights"""
    st.markdown('<h2 class="sub-header">🔍 Performance Insights</h2>', unsafe_allow_html=True)
    
    results = get_user_results(st.session_state.username)
    
    if not results:
        st.info("No data available for analysis. Take some exams first! 📚")
        return
    
    df = pd.DataFrame(results)
    
    # Performance metrics
    st.markdown("### 📊 Key Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_exams = len(results)
        st.metric("Total Exams", total_exams)
    
    with col2:
        avg_score = df['percentage'].mean()
        st.metric("Overall Average", f"{avg_score:.1f}%")
    
    with col3:
        improvement = df['percentage'].iloc[-1] - df['percentage'].iloc[0] if len(df) > 1 else 0
        st.metric("Improvement", f"{improvement:+.1f}%")
    
    with col4:
        consistency = 100 - df['percentage'].std()
        st.metric("Consistency", f"{consistency:.1f}%")
    
    # Strengths and weaknesses
    category_performance = df.groupby('subcategory')['percentage'].agg(['mean', 'count']).reset_index()
    category_performance.columns = ['Category', 'Average', 'Attempts']
    
    st.markdown("### 💪 Strengths & Areas for Improvement")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🌟 Your Strengths:**")
        strengths = category_performance[category_performance['Average'] >= 70].sort_values('Average', ascending=False)
        if not strengths.empty:
            for _, row in strengths.iterrows():
                st.success(f"✅ {row['Category']}: {row['Average']:.1f}% avg")
        else:
            st.info("Keep practicing to build your strengths! 💪")
    
    with col2:
        st.markdown("**🎯 Focus Areas:**")
        focus_areas = category_performance[category_performance['Average'] < 70].sort_values('Average')
        if not focus_areas.empty:
            for _, row in focus_areas.iterrows():
                st.warning(f"📈 {row['Category']}: {row['Average']:.1f}% avg")
        else:
            st.success("Great job! All areas above 70%! 🎉")
    
    # Learning recommendations
    st.markdown("### 🎓 Personalized Learning Recommendations")
    
    overall_avg = df['percentage'].mean()
    
    if overall_avg >= 85:
        st.success("🌟 **Excellent Performance!** Consider specialized certifications or advanced topics.")
    elif overall_avg >= 70:
        st.info("👍 **Good Foundation!** Focus on consistency and tackle challenging areas.")
    elif overall_avg >= 50:
        st.warning("📚 **Building Progress!** Strengthen fundamentals and increase practice time.")
    else:
        st.error("💪 **Growing Phase!** Focus on basics and consider additional learning resources.")
    
    # Progress visualization
    st.markdown("### 📈 Progress Visualization")

    
# Create subplots
    fig = make_subplots(
        rows=2, cols=1,  # Changed to 2 rows and 1 column
        subplot_titles=('Score Trend', 'Category Distribution'),
        specs=[[{"secondary_y": False}], [{"type": "pie"}]]  # Adjusted specs for the two plots
    )

   
    # Score trend
    df['exam_number'] = range(1, len(df) + 1)
    fig.add_trace(
        go.Scatter(x=df['exam_number'], y=df['percentage'], mode='lines+markers', name='Score'),
        row=1, col=1
    )
    
    # Category distribution
    category_counts = df['subcategory'].value_counts()
    fig.add_trace(
        go.Pie(labels=category_counts.index, values=category_counts.values, name="Categories"),
        row=2, col=1
    )

    fig.update_layout(height=600, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

















def conduct_exam():
    """Conduct exam interface"""
    st.markdown('<h2 class="sub-header">🎯 Take Exam</h2>', unsafe_allow_html=True)
    
    if 'exam_started' not in st.session_state:
        st.session_state.exam_started = False
    
    if not st.session_state.exam_started:
        # Category selection
        st.markdown("### Choose Your Exam Category")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🤖 Technical", use_container_width=True):
                st.session_state.selected_category = "technical"
                st.session_state.show_subcategories = True
                st.rerun()
        
        with col2:
            if st.button("💼 Non-Technical", use_container_width=True):
                st.session_state.selected_category = "non-technical"
                st.session_state.show_subcategories = True
                st.rerun()
        
        if st.session_state.get('show_subcategories', False):
            st.markdown("---")
            st.markdown("### Choose Subcategory")
            
            if st.session_state.selected_category == "technical":
                subcategories = {
                    "AI": "🤖 Artificial Intelligence",
                    "ML": "🧠 Machine Learning", 
                    "Cyber": "🔒 Cybersecurity",
                    "Data Science": "📊 Data Science"
                }
            else:
                subcategories = {
                    "Sales": "💰 Sales",
                    "Marketing": "📢 Marketing",
                    "Management": "👔 Management", 
                    "Accounting": "📋 Accounting"
                }
            
            col1, col2 = st.columns(2)
            for i, (key, value) in enumerate(subcategories.items()):
                with col1 if i % 2 == 0 else col2:
                    if st.button(value, key=f"sub_{key}", use_container_width=True):
                        st.session_state.selected_subcategory = key
                        questions = get_questions_for_category(st.session_state.selected_category, key)
                        if questions:
                            st.session_state.questions = questions
                            st.session_state.current_question = 0
                            st.session_state.user_answers = []
                            st.session_state.exam_started = True
                            st.rerun()
                        else:
                            st.error("No questions found for this category!")
    
    else:
        # Exam interface
        questions = st.session_state.questions
        current_q = st.session_state.current_question
        
        # Progress bar
        progress = (current_q + 1) / len(questions)
        st.progress(progress)
        st.write(f"Question {current_q + 1} of {len(questions)}")
        
        # Question display
        question_data = questions[current_q]
        
        st.markdown(f"""
        <div class="question-card">
            <h3>Question {current_q + 1}</h3>
            <p style="font-size: 1.2rem; margin: 1rem 0;">{question_data['question']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Answer options
        answer = st.radio(
            "Choose your answer:",
            question_data['options'],
            key=f"q_{current_q}",
            index=None
        )
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if current_q > 0:
                if st.button("⬅️ Previous", use_container_width=True):
                    st.session_state.current_question -= 1
                    st.rerun()
        
        with col2:
            if answer:
                if current_q < len(questions) - 1:
                    if st.button("Next ➡️", use_container_width=True):
                        # Save answer
                        user_answer = answer[0]  # Get A, B, C, or D
                        if len(st.session_state.user_answers) <= current_q:
                            st.session_state.user_answers.append(user_answer)
                        else:
                            st.session_state.user_answers[current_q] = user_answer
                        
                        st.session_state.current_question += 1
                        st.rerun()
        
        with col3:
            if answer and current_q == len(questions) - 1:
                if st.button("🏁 Finish Exam", use_container_width=True):
                    # Save final answer
                    user_answer = answer[0]
                    if len(st.session_state.user_answers) <= current_q:
                        st.session_state.user_answers.append(user_answer)
                    else:
                        st.session_state.user_answers[current_q] = user_answer
                    
                    # Calculate results
                    score = 0
                    detailed_answers = []
                    
                    for i, (question, user_ans) in enumerate(zip(questions, st.session_state.user_answers)):
                        is_correct = user_ans == question['answer']
                        if is_correct:
                            score += 1
                        
                        detailed_answers.append({
                            'question': question['question'],
                            'user_answer': user_ans,
                            'correct_answer': question['answer'],
                            'is_correct': is_correct
                        })
                    
                    # Save results
                    save_exam_result(
                        st.session_state.username,
                        st.session_state.selected_category,
                        st.session_state.selected_subcategory,
                        score,
                        len(questions),
                        detailed_answers
                    )
                    
                    # Store results for display
                    st.session_state.exam_results = {
                        'score': score,
                        'total': len(questions),
                        'percentage': (score / len(questions)) * 100,
                        'detailed_answers': detailed_answers
                    }
                    
                    # Reset exam state
                    st.session_state.exam_started = False
                    st.session_state.show_results = True
                    st.rerun()