from typing import Dict, List

def display_welcome():
    """Display welcome message"""
    print("\n" + "="*50)
    print("    ONLINE EXAMINATION SYSTEM")
    print("="*50)

def display_menu():
    """Display main menu"""
    print("\n1. Login")
    print("2. Register")
    print("3. Exit")

def display_user_menu():
    """Display user menu after login"""
    print("\n1. Take Exam")
    print("2. View My Results")
    print("3. Logout")

def display_admin_menu():
    """Display admin menu"""
    print("\n1. Take Exam")
    print("2. View My Results")
    print("3. View All Results")
    print("4. View System Statistics")
    print("5. Logout")

def display_categories():
    """Display exam categories"""
    print("\nSelect Category:")
    print("1. Technical")
    print("2. Non-Technical")

def display_technical_subcategories():
    """Display technical subcategories"""
    print("\nTechnical Subcategories:")
    print("1. AI (Artificial Intelligence)")
    print("2. ML (Machine Learning)")
    print("3. Cyber (Cybersecurity)")
    print("4. Data Science")

def display_non_technical_subcategories():
    """Display non-technical subcategories"""
    print("\nNon-Technical Subcategories:")
    print("1. Sales")
    print("2. Marketing")
    print("3. Management")
    print("4. Accounting")

def display_question(question_num: int, question_data: Dict):
    """Display a single question"""
    print(f"\nQuestion {question_num}: {question_data['question']}")
    for option in question_data['options']:
        print(f"  {option}")

def display_result(score: int, total: int, percentage: float):
    """Display exam result"""
    print(f"\n{'='*50}")
    print("EXAM RESULT")
    print(f"{'='*50}")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 80:
        print("Grade: Excellent! 🌟")
        print("Feedback: Outstanding performance! You have strong knowledge in this area.")
        print("Recommendation: Consider advanced courses or specialization in this field.")
    elif percentage >= 60:
        print("Grade: Good 👍")
        print("Feedback: Good understanding of the concepts.")
        print("Recommendation: Practice more and focus on weak areas for improvement.")
    elif percentage >= 40:
        print("Grade: Average 📚")
        print("Feedback: Basic understanding present, but needs improvement.")
        print("Recommendation: Study fundamental concepts and practice regularly.")
    else:
        print("Grade: Needs Improvement 📖")
        print("Feedback: Requires significant study and practice.")
        print("Recommendation: Start with basics and build foundation knowledge.")

def display_user_history(results: List[Dict], username: str):
    """Display user's exam history"""
    if not results:
        print(f"\nNo exam history found for {username}")
        return

    print(f"\n{'='*60}")
    print(f"EXAM HISTORY FOR {username.upper()}")
    print(f"{'='*60}")

    for i, result in enumerate(results, 1):
        print(f"\n{i}. {result['category'].title()} - {result['subcategory']}")
        print(f"   Score: {result['score']}/{result['total']} ({result['percentage']:.2f}%)")
        print(f"   Date: {result['timestamp'][:19]}")

def display_admin_statistics(all_results: Dict):
    """Display system statistics for admin"""
    total_users = len(all_results)
    total_exams = sum(len(user_results) for user_results in all_results.values())

    print(f"\n{'='*50}")
    print("SYSTEM STATISTICS")
    print(f"{'='*50}")
    print(f"Total Registered Users: {total_users}")
    print(f"Total Exams Taken: {total_exams}")

    if total_exams > 0:
        # Calculate category wise statistics
        category_stats = {}
        all_scores = []

        for user_results in all_results.values():
            for result in user_results:
                category = f"{result['category']} - {result['subcategory']}"
                if category not in category_stats:
                    category_stats[category] = {'count': 0, 'total_score': 0}
                category_stats[category]['count'] += 1
                category_stats[category]['total_score'] += result['percentage']
                all_scores.append(result['percentage'])

        print(f"Average Score Across All Exams: {sum(all_scores)/len(all_scores):.2f}%")
        print("\nCategory-wise Statistics:")
        for category, stats in category_stats.items():
            avg_score = stats['total_score'] / stats['count']
            print(f"  {category}: {stats['count']} exams, Avg: {avg_score:.2f}%")

def display_detailed_result(answers: List[Dict]):
    """Display detailed result with correct/incorrect answers"""
    print(f"\n{'='*60}")
    print("DETAILED ANSWER REVIEW")
    print(f"{'='*60}")

    for i, answer_data in enumerate(answers, 1):
        status = "✓ CORRECT" if answer_data['is_correct'] else "✗ INCORRECT"
        print(f"\nQ{i}: {answer_data['question']}")
        print(f"Your Answer: {answer_data['user_answer']} | Correct Answer: {answer_data['correct_answer']} | {status}")

def display_performance_insights(username: str, insights: Dict):
    """Display detailed performance insights for a user"""
    if not insights:
        print("No performance data available!")
        return

    print(f"\n{'='*60}")
    print(f"PERFORMANCE INSIGHTS FOR {username.upper()}")
    print(f"{'='*60}")
    print(f"Total Exams Taken: {insights['total_exams']}")
    print(f"Overall Average Score: {insights['average_score']:.2f}%")
    print(f"Best Performance: {insights['best_performance']['percentage']:.2f}% in {insights['best_performance']['subcategory']}")
    print(f"Area for Improvement: {insights['worst_performance']['subcategory']} ({insights['worst_performance']['percentage']:.2f}%)")

    print(f"\nCategory-wise Performance:")
    print("-" * 40)
    for category, perf_data in insights['category_performance'].items():
        trend = "↗️" if perf_data['latest'] > perf_data['average'] else "↘️" if perf_data['latest'] < perf_data['average'] else "➡️"
        print(f"{category}:")
        print(f"  Average: {perf_data['average']:.2f}% | Best: {perf_data['best']:.2f}% | Latest: {perf_data['latest']:.2f}% {trend}")
        print(f"  Attempts: {perf_data['attempts']}")

def generate_study_recommendations(username: str, insights: Dict):
    """Generate personalized study recommendations"""
    if not insights:
        print("No data available for recommendations!")
        return

    print(f"\n{'='*60}")
    print("PERSONALIZED STUDY RECOMMENDATIONS")
    print(f"{'='*60}")

    # Find weakest areas
    weak_areas = []
    strong_areas = []

    for category, perf_data in insights['category_performance'].items():
        if perf_data['average'] < 60:
            weak_areas.append((category, perf_data['average']))
        elif perf_data['average'] >= 80:
            strong_areas.append((category, perf_data['average']))

    if weak_areas:
        print("🎯 PRIORITY AREAS FOR IMPROVEMENT:")
        weak_areas.sort(key=lambda x: x[1])  # Sort by score (lowest first)
        for category, score in weak_areas[:3]:  # Top 3 weak areas
            print(f"  • {category} (Current: {score:.1f}%)")
            print(f"    Recommendation: Focus on fundamental concepts and take practice tests")

    if strong_areas:
        print("\n⭐ YOUR STRONG AREAS:")
        strong_areas.sort(key=lambda x: x[1], reverse=True)  # Sort by score (highest first)
        for category, score in strong_areas[:3]:  # Top 3 strong areas
            print(f"  • {category} (Current: {score:.1f}%)")
            print(f"    Recommendation: Consider advanced topics or help others in this area")

    # General recommendations based on overall performance
    overall_avg = insights['average_score']
    print(f"\n📚 GENERAL RECOMMENDATIONS (Based on {overall_avg:.1f}% overall average):")

    if overall_avg >= 85:
        print("  • Excellent performance! Consider specialized certifications")
        print("  • Share knowledge through mentoring or teaching")
        print("  • Explore advanced topics in your strong areas")
    elif overall_avg >= 70:
        print("  • Good foundation! Focus on consistency across all topics")
        print("  • Take more practice tests to improve weak areas")
        print("  • Set target of 85%+ for future exams")
    elif overall_avg >= 50:
        print("  • Build stronger fundamentals in core concepts")
        print("  • Increase study time and practice regularly")
        print("  • Consider additional learning resources or courses")
    else:
        print("  • Focus on basics and fundamental understanding")
        print("  • Consider seeking help from tutors or study groups")
        print("  • Create a structured study plan with daily practice")
