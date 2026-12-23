# Customer Management System

A command-line Customer Management System built with Python.

This project allows users to manage customer records through a simple menu-driven interface. Users can add, view, search, update, and delete customer information.

Customer data is stored in a JSON file, so records are preserved between program executions.

## Features

- Add new customers
- Display all customers
- Search for customers by ID
- Update customer information
- Delete customer records
- Validate user inputs (name, phone number, email, and age)
- Save and load customer data using JSON
- Handle missing or invalid JSON files

## Technologies Used

- Python
- JSON
- Object-Oriented Programming (OOP)

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/USERNAME/customer-management-system.git
cd customer-management-system
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Run the application

```bash
python main.py
```

## Project Structure

```text
customer_manager/
├── data/
│   └── customers.json
├── main.py
├── models.py
├── services.py
├── storage.py
└── README.md
```

## Data Storage

Customer records are stored in `data/customers.json` using JSON format.

The application automatically loads existing customer records when it starts and saves changes when customers are added, updated, or deleted.

## Future Improvements

- Add automated unit tests using pytest
- Improve error handling
- Add a graphical user interface

## Author

[Astro Dev]