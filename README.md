# 💰 Personal Expense Tracker CLI

A clean, modular, and persistent Command-Line Interface (CLI) application built with Python to track daily expenses, analyze spending habits, and manage personal budgets effortlessly.

---

## ✨ Features

- **Interactive CLI Menu:** Easy-to-navigate menu loop (`Add`, `View`, `Summary`, `Delete`, `Exit`).
- **Expense Recording:** Log expenses with **Amount**, **Category**, **Date**, and an optional **Note**.
- **Robust Input Validation:** Prevents crashes by validating numeric inputs and date formats using `try/except` blocks.
- **Persistent Storage:** Automatically saves and loads all expense records in a local `expenses.json` file.
- **Smart Analytics & Summary:**
  - Calculates total overall spending.
  - Breaks down expenses **category-wise**.
  - Highlights your **highest spending category** and **most frequent expense category**.
- **Monthly Filtering:** View or summarize expenses filtered by a specific month and year (e.g., `2026-11`).
- **Clean Architecture:** Built using **Object-Oriented Programming (OOP)** principles and modular functions for easy maintenance.

---

## 🛠️ Tech Stack & Concepts Used

This project demonstrates core and intermediate Python concepts:

| Feature / Task | Python Concepts Used |
| :--- | :--- |
| **Menu Navigation** | `while` loop, `if / elif / else`, `input()`, `print()` |
| **Data Modeling** | Dictionaries (`dict`), Lists (`list`), `datetime` module |
| **Error Handling** | `try / except`, `ValueError`, custom input validation |
| **Data Persistence** | File handling (`open`), `json` module (`json.load`, `json.dump`) |
| **Expense Analytics** | Loops, `sum()`, `max()`, `collections.Counter` |
| **Monthly Filtering** | List comprehensions, `datetime.strptime()` |
| **Code Structure** | Functions, Classes & Objects (**OOP**) |

---

## 📂 Project Structure

```text
expense-tracker/
│
├── main.py              # Entry point & CLI menu loop
├── tracker.py           # ExpenseTracker class (OOP logic, analytics, filtering)
├── storage.py           # JSON file read/write helper functions
├── expenses.json        # Auto-generated database file storing your records
└── README.md            # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites
- Python **3.8** or higher installed on your machine. (Uses only Python's built-in standard library—no external `pip` packages required!)

### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd expense-tracker
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

---

## 🖥️ Usage Example

```text
==============================
   PERSONAL EXPENSE TRACKER
==============================
1. Add Expense
2. View Expenses (All / Monthly Filter)
3. Expense Summary & Analytics
4. Delete Expense
5. Exit

Choose an option (1-5): 1

--- Add New Expense ---
Enter amount (PKR): 1500
Enter category (Food, Transport, Bills, Shopping, Other): Food
Enter date (YYYY-MM-DD) [Leave blank for today]: 
Enter note: Dinner with friends
✅ Expense added successfully!
```

### Sample Summary Output
```text
--- Expense Summary ---
Total Spent: PKR 12,450.00

Category Breakdown:
- Food      : PKR 5,500.00
- Transport : PKR 3,200.00
- Bills     : PKR 3,750.00

🔥 Highest Spending Category: Food (PKR 5,500.00)
📊 Most Frequent Category: Transport (4 transactions)
```

---

## 🔮 Future Improvements

- [ ] Export monthly reports to **CSV / Excel**.
- [ ] Add monthly budget limits with overspending alerts.
- [ ] Visualize category breakdowns using `matplotlib` charts.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit a pull request.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
