import os
from typing import Dict, List, Optional, Tuple

import models
import views

def get_user_input(prompt: str) -> str:
    """Get user input with prompt"""
    return input(prompt).strip()

def validate_input(prompt: str, valid_options: List[str]) -> str:
    """Validate user input against valid options"""
    while True:
        user_input = get_user_input(prompt).strip()
        if user_input in valid_options:
            return user_input
        print(f"Invalid input! Please enter one of: {', '.join(valid_options)}")

def conduct_exam(category: str, subcategory: str) -> Tuple[int, List[Dict]]:
    """Conduct the exam and return score and answers"""
    questions = models.get_questions_for_category(category, subcategory)

    if not questions:
        print("No questions found for this category!")
        return 0, []

    print(f"\n{'='*50}")
    print(f"STARTING EXAM: {category.upper()} - {subcategory.upper()}")
    print(f"Total Questions: {len(questions)}")
    print(f"{'='*50}")

    score = 0
    user_answers = []

    for i, question in enumerate(questions, 1):
        views.display_question(i, question)

        while True:
            answer = get_user_input("\nYour answer (A/B/C/D): ").upper()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("Please enter A, B, C, or D")

        is_correct = answer == question['answer']
        if is_correct:
            score += 1

        user_answers.append({
            'question': question['question'],
            'user_answer': answer,
            'correct_answer': question['answer'],
            'is_correct': is_correct
        })

    return score, user_answers

def handle_login() -> Tuple[bool, Optional[str], Optional[str]]:
    """Handle user login process"""
    print("\n--- LOGIN ---")
    username = get_user_input("Username: ")
    password = get_user_input("Password: ")

    success, user_data = models.authenticate_user(username, password)
    if success:
        print(f"Login successful! Welcome, {username}")
        return True, username, user_data['role']
    else:
        print("Invalid username or password!")
        return False, None, None

def handle_registration() -> bool:
    """Handle user registration process"""
    print("\n--- REGISTRATION ---")
    username = get_user_input("Enter username: ")
    password = get_user_input("Enter password: ")

    print("Select role:")
    print("1. User")
    print("2. Admin")

    role_choice = get_user_input("Enter choice (1-2): ")
    role = "admin" if role_choice == "2" else "user"

    success, message = models.register_user(username, password, role)
    print(message)
    return success

def handle_exam_selection() -> Tuple[Optional[str], Optional[str]]:
    """Handle exam category and subcategory selection"""
    views.display_categories()
    category_choice = get_user_input("Enter choice (1-2): ")

    if category_choice == "1":
        category = "technical"
        views.display_technical_subcategories()
        sub_choice = get_user_input("Enter choice (1-4): ")
        subcategory_map = {"1": "AI", "2": "ML", "3": "Cyber", "4": "Data Science"}
    elif category_choice == "2":
        category = "non-technical"
        views.display_non_technical_subcategories()
        sub_choice = get_user_input("Enter choice (1-4): ")
        subcategory_map = {"1": "Sales", "2": "Marketing", "3": "Management", "4": "Accounting"}
    else:
        print("Invalid choice!")
        return None, None

    subcategory = subcategory_map.get(sub_choice)
    if not subcategory:
        print("Invalid choice!")
        return None, None

    return category, subcategory

def export_results_to_file(username: str):
    """Export user results to a text file"""
    results = models.get_user_results(username)
    if not results:
        print("No results to export!")
        return

    filename = f"{username}_exam_results.txt"
    try:
        with open(filename, 'w') as file:
            file.write(f"EXAM RESULTS FOR {username.upper()}\n")
            file.write("="*50 + "\n\n")

            for i, result in enumerate(results, 1):
                file.write(f"Exam {i}:\n")
                file.write(f"Category: {result['category']} - {result['subcategory']}\n")
                file.write(f"Score: {result['score']}/{result['total']} ({result['percentage']:.2f}%)\n")
                file.write(f"Date: {result['timestamp'][:19]}\n")
                file.write("-" * 30 + "\n")

        print(f"Results exported to {filename}")
    except Exception as e:
        print(f"Error exporting results: {e}")

def advanced_session_handler(username: str, role: str):
    """Advanced user menu with additional options"""
    while True:
        print(f"\n{'='*50}")
        print(f"WELCOME {username.upper()} ({role.upper()})")
        print(f"{'='*50}")

        if role == "admin":
            print("1. Take Exam")
            print("2. View My Results")
            print("3. Performance Analysis")
            print("4. Export My Results")
            print("5. Study Recommendations")
            print("6. View All Results (Admin)")
            print("7. System Statistics (Admin)")
            print("8. Add New Questions (Admin)")
            print("9. Logout")
            valid_choices = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        else:
            print("1. Take Exam")
            print("2. View My Results")
            print("3. Performance Analysis")
            print("4. Export My Results")
            print("5. Study Recommendations")
            print("6. Logout")
            valid_choices = ['1', '2', '3', '4', '5', '6']

        choice = validate_input("Enter your choice: ", valid_choices)

        if choice == "1":  # Take Exam
            category, subcategory = handle_exam_selection()
            if category and subcategory:
                score, answers = conduct_exam(category, subcategory)
                total_questions = len(answers)
                percentage = (score / total_questions) * 100 if total_questions > 0 else 0

                views.display_result(score, total_questions, percentage)

                # Ask if user wants detailed review
                review = get_user_input("\nWould you like to see detailed answer review? (y/n): ").lower()
                if review == 'y':
                    views.display_detailed_result(answers)

                models.save_exam_result(username, category, subcategory, score, total_questions, answers)

        elif choice == "2":  # View My Results
            results = models.get_user_results(username)
            views.display_user_history(results, username)

        elif choice == "3":  # Performance Analysis
            results = models.get_user_results(username)
            insights = models.get_performance_insights(results)
            views.display_performance_insights(username, insights)

        elif choice == "4":  # Export My Results
            export_results_to_file(username)

        elif choice == "5":  # Study Recommendations
            results = models.get_user_results(username)
            insights = models.get_performance_insights(results)
            views.generate_study_recommendations(username, insights)

        elif choice == "6" and role == "admin":  # View All Results (Admin)
            all_results = models.get_all_results()
            print(f"\n{'='*60}")
            print("ALL USER RESULTS")
            print(f"{'='*60}")
            for user, results in all_results.items():
                print(f"\nUser: {user}")
                for result in results:
                    print(f"  {result['category']} - {result['subcategory']}: {result['score']}/{result['total']} ({result['percentage']:.2f}%)")

        elif choice == "7" and role == "admin":  # System Statistics (Admin)
            all_results = models.get_all_results()
            views.display_admin_statistics(all_results)

        elif choice == "8" and role == "admin":  # Add New Questions (Admin)
            print("Feature coming soon: Add New Questions")

        elif (choice == "6" and role == "user") or (choice == "9" and role == "admin"):  # Logout
            print(f"Goodbye, {username}! Thanks for using the Online Examination System.")
            break
        
        input("\nPress Enter to continue...") # Added to pause after each action

