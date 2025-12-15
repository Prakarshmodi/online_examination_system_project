import models
import views
import controllers

def main_application_loop():
    """Enhanced main function with better user experience"""
    # Initialize database with sample questions
    models.initialize_database()

    # Create default admin user if doesn't exist
    users = models.load_json_data('users.json')
    if 'admin' not in users:
        models.register_user('admin', 'admin123', 'admin')
        print("Default admin user created - Username: admin, Password: admin123")

    views.display_welcome()
    print("Welcome to the comprehensive Online Examination System!")
    print("Features: Multiple categories, detailed analytics, performance insights, and more!")

    while True:
        views.display_menu()
        choice = controllers.validate_input("Enter your choice (1-3): ", ['1', '2', '3'])

        if choice == "1":  # Login
            success, username, role = controllers.handle_login()
            if success:
                controllers.advanced_session_handler(username, role)

        elif choice == "2":  # Register
            controllers.handle_registration()

        elif choice == "3":  # Exit
            print("\n" + "="*50)
            print("Thank you for using Online Examination System!")
            print("Keep learning and stay curious! 🚀")
            print("="*50)
            break

# Run the application
if __name__ == "__main__":
    try:
        main_application_loop()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please restart the application.")
