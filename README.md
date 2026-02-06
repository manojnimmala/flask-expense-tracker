# Flask Expense Tracker 💰

A simple full-stack **Expense Tracker** web application built using **Flask** and **MySQL**.  
Users can register, log in, and manage their daily expenses securely.

---

## 🚀 Features

- User registration & login
- Secure password hashing
- Add, edit, and delete expenses
- Category-wise expense tracking
- Total expense calculation
- Session-based authentication
- Clean UI with HTML & CSS
- Environment variable–based configuration (no secrets in code)

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask  
- **Database:** MySQL  
- **Frontend:** HTML, CSS  
- **Security:** Werkzeug password hashing  
- **Version Control:** Git & GitHub  

---

## 📁 Project Structure

expense-tracker/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
│
├── templates/
│ ├── login.html
│ ├── register.html
│ ├── dashboard.html
│ ├── add_expense.html
│ └── edit_expense.html
│
└── static/
└── style.css

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/flask-expense-tracker.git
cd flask-expense-tracker
2️⃣ Create virtual environment
python -m venv env
env\Scripts\activate   # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Configure environment variables

Create a .env file in the project root:
DB_HOST=localhost
DB_USER=expense_user
DB_PASSWORD=your_password
DB_NAME=expense_tracker_db
SECRET_KEY=your_secret_key
⚠️ .env is ignored by Git for security.
5️⃣ Database setup (MySQL)
CREATE DATABASE expense_tracker_db;
USE expense_tracker_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(255)
);

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    title VARCHAR(100),
    amount DECIMAL(10,2),
    category VARCHAR(50),
    expense_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
Grant privileges to the database user:
GRANT ALL PRIVILEGES ON expense_tracker_db.* TO 'expense_user'@'localhost';
FLUSH PRIVILEGES;

6️⃣ Run the application
python app.py

Open in browser:
http://127.0.0.1:5000

🔐 Security Practices

Passwords are stored using hashing (not plain text)

Database credentials are stored in environment variables

.env file is excluded from GitHub using .gitignore

📌 Future Improvements

Category-wise charts

Monthly expense summary

Export expenses to CSV

Role-based access

Deployment to cloud (AWS / Render)

👤 Author

MANOJ NIMMALA
B.Tech – Computer Science
Python | Flask | MySQL
