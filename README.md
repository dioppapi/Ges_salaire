# Salary Management System (Flask)

A simple web application built with Flask to manage employees and calculate their net salary.

---

## 📌 Features

* Add new employees
* View list of employees
* Edit employee information
* Delete employees
* Login & session system

---

## 🛠️ Tech Stack

* Python (Flask)
* MySQL
* HTML / CSS (Templates)

---

## ⚙️ Setup Instructions

### 1. Clone the project

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

### 2. Install dependencies

```bash
pip install flask mysql-connector-python werkzeug python-dotenv
```

### 3. Configure database

Create a MySQL database named:

```
slr
```

Create required tables (example structure):

```sql
CREATE TABLE employe (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100),
    prenom VARCHAR(100),
    grade VARCHAR(50),
    cnss FLOAT,
    cnam FLOAT,
    salaire FLOAT,
    net FLOAT
);
```

### 4. Run the app

```bash
python app.py
```

Then open:

```
http://127.0.0.1:3500
```

---

## 🔐 Notes

* This project uses a local MySQL database (`localhost`).
* Make sure MySQL server is running before starting the app.
* For production, move secrets to `.env`.

---

## 🧠 Future Improvements

* Deploy to cloud (Render / Railway)
* Improve authentication security
* Add better UI design
* Use ORM (like SQLAlchemy)

---

## 👨‍💻 Author

Built as a learning project using Flask + MySQL.
