import json
import os
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Tuple

def load_json_data(filename: str) -> Dict:
    """Load data from JSON file"""
    if not os.path.exists(filename):
        return {}
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_json_data(filename: str, data: Dict) -> bool:
    """Save data to JSON file"""
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=2)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def hash_password(password: str) -> str:
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def initialize_database():
    """Initialize the database with sample questions and empty user/results files."""
    questions_data = {
        "technical": {
            "AI": [
                {"question": "What is Machine Learning?", "options": ["A) A subset of AI", "B) A programming language", "C) A database", "D) An operating system"], "answer": "A"},
                {"question": "Which algorithm is used for classification?", "options": ["A) Linear Regression", "B) Decision Tree", "C) K-means", "D) PCA"], "answer": "B"},
                {"question": "What does GPU stand for?", "options": ["A) General Processing Unit", "B) Graphics Processing Unit", "C) Global Processing Unit", "D) Game Processing Unit"], "answer": "B"},
                {"question": "What is Deep Learning?", "options": ["A) Surface learning", "B) Neural networks with multiple layers", "C) Simple algorithms", "D) Database management"], "answer": "B"},
                {"question": "What is TensorFlow?", "options": ["A) A database", "B) An ML framework", "C) An operating system", "D) A web browser"], "answer": "B"},
                {"question": "What is supervised learning?", "options": ["A) Learning with labeled data", "B) Learning without data", "C) Learning with unlabeled data", "D) No learning"], "answer": "A"},
                {"question": "What is a neural network?", "options": ["A) A computer network", "B) A biological network", "C) A computational model", "D) A social network"], "answer": "C"},
                {"question": "What is NLP?", "options": ["A) Natural Language Processing", "B) Network Layer Protocol", "C) New Learning Process", "D) Neural Learning Pattern"], "answer": "A"},
                {"question": "What is overfitting?", "options": ["A) Model performs well on training data but poorly on test data", "B) Model performs poorly on all data", "C) Model is too simple", "D) Model has no parameters"], "answer": "A"},
                {"question": "What is cross-validation?", "options": ["A) A validation technique", "B) A sorting algorithm", "C) A database operation", "D) A network protocol"], "answer": "A"}
            ],
            "ML": [
                {"question": "What is regression?", "options": ["A) Classification technique", "B) Predicting continuous values", "C) Clustering technique", "D) Data preprocessing"], "answer": "B"},
                {"question": "What is K-means clustering?", "options": ["A) Supervised learning", "B) Unsupervised clustering algorithm", "C) Classification algorithm", "D) Regression technique"], "answer": "B"},
                {"question": "What is feature selection?", "options": ["A) Selecting relevant features", "B) Creating new features", "C) Removing all features", "D) Copying features"], "answer": "A"},
                {"question": "What is gradient descent?", "options": ["A) An optimization algorithm", "B) A sorting algorithm", "C) A search algorithm", "D) A compression algorithm"], "answer": "A"},
                {"question": "What is the purpose of training data?", "options": ["A) To test the model", "B) To train the model", "C) To validate the model", "D) To deploy the model"], "answer": "B"},
                {"question": "What is ensemble learning?", "options": ["A) Using single model", "B) Combining multiple models", "C) Using no models", "D) Using simple rules"], "answer": "B"},
                {"question": "What is bias in ML?", "options": ["A) Error due to overly simplistic assumptions", "B) Error due to complexity", "C) Error due to data size", "D) Error due to programming"], "answer": "A"},
                {"question": "What is variance in ML?", "options": ["A) Error due to sensitivity to small fluctuations", "B) Error due to simplicity", "C) Error due to bias", "D) Error due to overfitting"], "answer": "A"},
                {"question": "What is regularization?", "options": ["A) Technique to prevent overfitting", "B) Technique to increase accuracy", "C) Technique to reduce data size", "D) Technique to speed up training"], "answer": "A"},
                {"question": "What is ROC curve?", "options": ["A) A performance measurement tool", "B) A data structure", "C) A sorting algorithm", "D) A network protocol"], "answer": "A"}
            ],
            "Cyber": [
                {"question": "What is cybersecurity?", "options": ["A) Internet security", "B) Computer security", "C) Protection of digital information", "D) All of the above"], "answer": "D"},
                {"question": "What is malware?", "options": ["A) Good software", "B) Malicious software", "C) System software", "D) Application software"], "answer": "B"},
                {"question": "What is phishing?", "options": ["A) Catching fish", "B) Social engineering attack", "C) Network protocol", "D) Programming language"], "answer": "B"},
                {"question": "What is encryption?", "options": ["A) Data compression", "B) Data encoding for security", "C) Data deletion", "D) Data copying"], "answer": "B"},
                {"question": "What is a firewall?", "options": ["A) Physical wall", "B) Network security system", "C) Software application", "D) Hardware component"], "answer": "B"},
                {"question": "What is SQL injection?", "options": ["A) Database optimization", "B) Security vulnerability", "C) Programming technique", "D) Data analysis method"], "answer": "B"},
                {"question": "What is two-factor authentication?", "options": ["A) Single security layer", "B) Two security layers", "C) Three security layers", "D) No security"], "answer": "B"},
                {"question": "What is a VPN?", "options": ["A) Virtual Private Network", "B) Very Personal Network", "C) Visual Programming Network", "D) Variable Process Network"], "answer": "A"},
                {"question": "What is social engineering?", "options": ["A) Building social networks", "B) Manipulating people for information", "C) Engineering social platforms", "D) Social media management"], "answer": "B"},
                {"question": "What is penetration testing?", "options": ["A) Testing network speed", "B) Testing security vulnerabilities", "C) Testing software bugs", "D) Testing user interface"], "answer": "B"}
            ],
            "Data Science": [
                {"question": "What is data science?", "options": ["A) Study of data", "B) Interdisciplinary field using scientific methods", "C) Database management", "D) Data entry"], "answer": "B"},
                {"question": "What is big data?", "options": ["A) Large datasets", "B) Small datasets", "C) No data", "D) Compressed data"], "answer": "A"},
                {"question": "What is data mining?", "options": ["A) Extracting patterns from data", "B) Storing data", "C) Deleting data", "D) Compressing data"], "answer": "A"},
                {"question": "What is statistical analysis?", "options": ["A) Analyzing data using statistics", "B) Collecting data", "C) Storing data", "D) Visualizing data"], "answer": "A"},
                {"question": "What is data visualization?", "options": ["A) Hiding data", "B) Graphical representation of data", "C) Storing data", "D) Deleting data"], "answer": "B"},
                {"question": "What is Python used for in data science?", "options": ["A) Web development only", "B) Data analysis and ML", "C) Gaming only", "D) Mobile development only"], "answer": "B"},
                {"question": "What is pandas in Python?", "options": ["A) An animal", "B) Data manipulation library", "C) Web framework", "D) Game engine"], "answer": "B"},
                {"question": "What is NumPy?", "options": ["A) Numerical computing library", "B) Web framework", "C) Database", "D) Operating system"], "answer": "A"},
                {"question": "What is data cleaning?", "options": ["A) Removing irrelevant data", "B) Adding more data", "C) Copying data", "D) Backing up data"], "answer": "A"},
                {"question": "What is exploratory data analysis?", "options": ["A) Initial data investigation", "B) Final data report", "C) Data storage", "D) Data deletion"], "answer": "A"}
            ]
        },
        "non-technical": {
            "Sales": [
                {"question": "What is B2B sales?", "options": ["A) Business to Business", "B) Business to Customer", "C) Customer to Business", "D) Customer to Customer"], "answer": "A"},
                {"question": "What is a sales funnel?", "options": ["A) A kitchen tool", "B) Customer journey visualization", "C) A database", "D) A website"], "answer": "B"},
                {"question": "What is lead generation?", "options": ["A) Creating potential customers", "B) Managing existing customers", "C) Closing sales", "D) After-sales service"], "answer": "A"},
                {"question": "What is CRM?", "options": ["A) Customer Relationship Management", "B) Customer Resource Management", "C) Company Resource Management", "D) Customer Revenue Management"], "answer": "A"},
                {"question": "What is cross-selling?", "options": ["A) Selling across borders", "B) Selling additional products", "C) Selling at discount", "D) Selling online"], "answer": "B"},
                {"question": "What is upselling?", "options": ["A) Selling more expensive products", "B) Selling cheaper products", "C) Selling online", "D) Selling internationally"], "answer": "A"},
                {"question": "What is sales conversion rate?", "options": ["A) Percentage of leads that become customers", "B) Number of sales calls", "C) Revenue per sale", "D) Time to close sale"], "answer": "A"},
                {"question": "What is cold calling?", "options": ["A) Calling in winter", "B) Calling potential customers without prior contact", "C) Calling existing customers", "D) Calling suppliers"], "answer": "B"},
                {"question": "What is sales pipeline?", "options": ["A) Physical pipeline", "B) Visual representation of sales process", "C) Sales team structure", "D) Sales territory"], "answer": "B"},
                {"question": "What is customer retention?", "options": ["A) Keeping existing customers", "B) Finding new customers", "C) Selling more products", "D) Reducing prices"], "answer": "A"}
            ],
            "Marketing": [
                {"question": "What is digital marketing?", "options": ["A) Traditional marketing", "B) Online marketing strategies", "C) Print marketing", "D) Radio marketing"], "answer": "B"},
                {"question": "What is SEO?", "options": ["A) Search Engine Optimization", "B) Social Engine Optimization", "C) Sales Engine Optimization", "D) System Engine Optimization"], "answer": "A"},
                {"question": "What is content marketing?", "options": ["A) Creating valuable content", "B) Selling content", "C) Buying content", "D) Copying content"], "answer": "A"},
                {"question": "What is brand awareness?", "options": ["A) Knowledge of brand existence", "B) Brand sales", "C) Brand profits", "D) Brand employees"], "answer": "A"},
                {"question": "What is target audience?", "options": ["A) Random people", "B) Specific group of potential customers", "C) Employees", "D) Competitors"], "answer": "B"},
                {"question": "What is ROI in marketing?", "options": ["A) Return on Investment", "B) Rate of Interest", "C) Revenue of Industry", "D) Risk of Investment"], "answer": "A"},
                {"question": "What is social media marketing?", "options": ["A) Traditional advertising", "B) Marketing through social platforms", "C) Email marketing", "D) Print advertising"], "answer": "B"},
                {"question": "What is email marketing?", "options": ["A) Sending promotional emails", "B) Reading emails", "C) Deleting emails", "D) Forwarding emails"], "answer": "A"},
                {"question": "What is market segmentation?", "options": ["A) Dividing market into groups", "B) Combining all customers", "C) Ignoring customers", "D) Selling to everyone"], "answer": "A"},
                {"question": "What is conversion rate?", "options": ["A) Percentage of visitors who take desired action", "B) Number of visitors", "C) Website traffic", "D) Social media followers"], "answer": "A"}
            ],
            "Management": [
                {"question": "What is strategic planning?", "options": ["A) Daily task planning", "B) Long-term organizational planning", "C) Event planning", "D) Personal planning"], "answer": "B"},
                {"question": "What is team leadership?", "options": ["A) Working alone", "B) Guiding and motivating team members", "C) Following others", "D) Avoiding responsibility"], "answer": "B"},
                {"question": "What is project management?", "options": ["A) Managing projects from start to finish", "B) Starting projects only", "C) Avoiding projects", "D) Delegating everything"], "answer": "A"},
                {"question": "What is performance evaluation?", "options": ["A) Ignoring employee performance", "B) Assessing employee performance", "C) Promoting everyone", "D) Firing employees"], "answer": "B"},
                {"question": "What is delegation?", "options": ["A) Doing everything yourself", "B) Assigning tasks to others", "C) Avoiding work", "D) Working overtime"], "answer": "B"},
                {"question": "What is organizational culture?", "options": ["A) Company values and behaviors", "B) Office building design", "C) Employee salaries", "D) Company products"], "answer": "A"},
                {"question": "What is change management?", "options": ["A) Resisting change", "B) Managing organizational transitions", "C) Changing jobs frequently", "D) Changing office location"], "answer": "B"},
                {"question": "What is conflict resolution?", "options": ["A) Avoiding conflicts", "B) Resolving disputes effectively", "C) Creating more conflicts", "D) Ignoring problems"], "answer": "B"},
                {"question": "What is decision making?", "options": ["A) Avoiding decisions", "B) Process of choosing best alternative", "C) Making random choices", "D) Following others' decisions"], "answer": "B"},
                {"question": "What is employee motivation?", "options": ["A) Discouraging employees", "B) Inspiring employees to perform well", "C) Ignoring employees", "D) Criticizing employees"], "answer": "B"}
            ],
            "Accounting": [
                {"question": "What is accounting?", "options": ["A) Recording financial transactions", "B) Counting money", "C) Banking", "D) Shopping"], "answer": "A"},
                {"question": "What is a balance sheet?", "options": ["A) A gym equipment", "B) Financial statement showing assets and liabilities", "C) A work schedule", "D) A shopping list"], "answer": "B"},
                {"question": "What is profit and loss statement?", "options": ["A) Statement showing revenues and expenses", "B) Employee list", "C) Inventory list", "D) Customer list"], "answer": "A"},
                {"question": "What is cash flow?", "options": ["A) Water flow", "B) Movement of money in and out", "C) Employee movement", "D) Inventory movement"], "answer": "B"},
                {"question": "What is depreciation?", "options": ["A) Increase in asset value", "B) Decrease in asset value over time", "C) Asset purchase", "D) Asset sale"], "answer": "B"},
                {"question": "What is accounts receivable?", "options": ["A) Money owed by customers", "B) Money owed to suppliers", "C) Company assets", "D) Company expenses"], "answer": "A"},
                {"question": "What is accounts payable?", "options": ["A) Money owed by customers", "B) Money owed to suppliers", "C) Company revenue", "D) Company profit"], "answer": "B"},
                {"question": "What is audit?", "options": ["A) Examination of financial records", "B) Counting inventory", "C) Hiring employees", "D) Marketing activity"], "answer": "A"},
                {"question": "What is budget?", "options": ["A) Financial plan", "B) Employee schedule", "C) Product catalog", "D) Customer database"], "answer": "A"},
                {"question": "What is tax?", "options": ["A) Government charge on income/goods", "B) Employee salary", "C) Company profit", "D) Customer payment"], "answer": "A"}
            ]
        }
    }

    save_json_data('questions.json', questions_data)

    # Initialize empty users database
    if not os.path.exists('users.json'):
        save_json_data('users.json', {})

    # Initialize empty results database
    if not os.path.exists('results.json'):
        save_json_data('results.json', {})

def register_user(username: str, password: str, role: str = "user") -> Tuple[bool, str]:
    """Register a new user"""
    users = load_json_data('users.json')

    if username in users:
        return False, "Username already exists"

    users[username] = {
        'password': hash_password(password),
        'role': role,
        'created_at': datetime.now().isoformat()
    }

    if save_json_data('users.json', users):
        return True, "User registered successfully"
    return False, "Failed to register user"

def authenticate_user(username: str, password: str) -> Tuple[bool, Optional[Dict]]:
    """Authenticate user login"""
    users = load_json_data('users.json')

    if username not in users:
        return False, None

    if users[username]['password'] == hash_password(password):
        return True, users[username]
    return False, None

def save_exam_result(username: str, category: str, subcategory: str, score: int, total: int, answers: List[Dict]) -> bool:
    """Save exam result"""
    results = load_json_data('results.json')

    if username not in results:
        results[username] = []

    result = {
        'category': category,
        'subcategory': subcategory,
        'score': score,
        'total': total,
        'percentage': (score / total) * 100,
        'answers': answers,
        'timestamp': datetime.now().isoformat()
    }

    results[username].append(result)
    return save_json_data('results.json', results)

def get_user_results(username: str) -> List[Dict]:
    """Get all results for a user"""
    results = load_json_data('results.json')
    return results.get(username, [])

def get_all_results() -> Dict:
    """Get all results (admin function)"""
    return load_json_data('results.json')

def get_questions_for_category(category: str, subcategory: str) -> List[Dict]:
    """Get questions for specific category and subcategory"""
    questions = load_json_data('questions.json')
    return questions.get(category, {}).get(subcategory, [])

def get_performance_insights(results: List[Dict]) -> Dict:
    """Generate performance insights for a user"""
    if not results:
        return {}

    insights = {
        'total_exams': len(results),
        'average_score': sum(r['percentage'] for r in results) / len(results),
        'best_performance': max(results, key=lambda x: x['percentage']),
        'worst_performance': min(results, key=lambda x: x['percentage']),
        'category_performance': {}
    }

    # Calculate category-wise performance
    for result in results:
        category_key = f"{result['category']} - {result['subcategory']}"
        if category_key not in insights['category_performance']:
            insights['category_performance'][category_key] = []
        insights['category_performance'][category_key].append(result['percentage'])

    # Calculate average for each category
    for category, scores in insights['category_performance'].items():
        insights['category_performance'][category] = {
            'average': sum(scores) / len(scores),
            'attempts': len(scores),
            'best': max(scores),
            'latest': scores[-1]  # Most recent attempt
        }

    return insights
