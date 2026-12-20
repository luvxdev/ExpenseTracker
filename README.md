# Expense Tracker

A simple web-based expense management application built using **Python, Flask, MySQL, HTML, and CSS**.

Expense Tracker helps users record, manage, and monitor their daily expenses through a clean and simple interface.

## Features

- Add new expenses with title, amount, category, and date.
- View all recorded expenses.
- Calculate total expenses automatically.
- Delete expense records.
- Store expense data in a MySQL database.
- Secure database configuration using environment variables.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| HTML | Page structure |
| CSS | Styling |
| Jupyter Notebook | Data analysis and experimentation |

## Project Structure

```text
ExpenseTracker/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── notebooks/
    └── expense_tracker.ipynb
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/luvxdev/ExpenseTracker.git
cd ExpenseTracker
```

### 2. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 3. Create the MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE expense_tracker;

USE expense_tracker;

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    amount DECIMAL(10,2),
    category VARCHAR(50),
    expense_date DATE
);
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=expense_tracker
```

Replace `your_mysql_password` with your local MySQL password.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 5. Run the application

```bash
python3 app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## Developed By

**Luv**

B.Tech Computer Science Engineering  
Academic Mini Project

## License

This project is available for educational and learning purposes.
