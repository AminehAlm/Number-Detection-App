# Number Detections App 🧮  

A simple yet comprehensive Python program that detects various special types of numbers — such as Prime, Armstrong, Happy, Palindrome, and more.  
This project demonstrates object-oriented programming (OOP) principles and user interaction through terminal input/output.

---

## 📘 Table of Contents
1. [Features](#features)
2. [How It Works](#how-it-works)
3. [Installation and Setup](#installation-and-setup)
4. [Example Gameplay](#example-gameplay)
5. [File Structure](#file-structure)
6. [Tech Stack](#tech-stack)
7. [Future Improvements](#future-improvements)
8. [Author](#author)
9. [License](#license)

---

## 🌟 Features
- Detects **8 types** of special numbers:
  1. Happy Numbers  
  2. Prime Numbers  
  3. Perfect, Abundant & Deficient Numbers  
  4. Armstrong Numbers  
  5. Palindrome Numbers  
  6. Fibonacci Numbers  
  7. Harshad Numbers  
  8. Automorphic Numbers  
- Uses **Object-Oriented Programming (OOP)** principles for modular design.  
- Robust input validation (handles invalid or negative entries).  
- Clear and friendly command-line interface.  
- Allows continuous testing of multiple numbers in one session.  

---

## ⚙️ How It Works
1. When the program starts, the user selects which type of number to detect.  
2. The program asks for a numeric input.  
3. Based on the selected mode, the respective method checks whether the number matches the criteria.  
4. After displaying the result, the program asks if the user wants to check another number.  
5. The process continues until the user chooses to exit.

### Example of logic (Prime Number Check)
- A number is prime if it has no divisors other than 1 and itself.  
- The program iterates from `2` to `sqrt(n)` and checks divisibility.  
- If divisible, it’s **not prime**; otherwise, it’s **prime**.

---

## 🧩 Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/number-detections-app.git
cd number-detections-app
```

### 2. Create and activate a virtual environment *(optional but recommended)*
```bash
python -m venv venv
source venv/bin/activate   # on macOS/Linux
venv\Scripts\activate      # on Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python main.py
```

---

## 🎮 Example Gameplay

```
Welcome to Number Detections App!
Which kind of numbers you want to detect?
1: Happy Numbers
2: Prime Numbers
3: Perfect, Abundant and Deficient Numbers
4: Armstrong Numbers
5: Palindrome Numbers
6: Fibonacci Numbers
7: Harshad Numbers
8: Automorphic Numbers
> 2

Write the number you want to check:
> 23

This is a Prime number! :)

Do you want to check another number? (y/n)
> y
```

---

## 📂 File Structure

```
number-detections-app/
│
├── main.py                 # Main application file (all class logic)
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files and folders
└── README.md               # Documentation (this file)
```

---

## 🛠 Tech Stack
- **Language:** Python 3.10+
- **Libraries:**  
  - `math` → for square root calculations  
  - `sys` → for graceful program exit  
- **Programming Paradigm:** Object-Oriented Programming (OOP)

---

## 🚀 Future Improvements
- Add a **Graphical User Interface (GUI)** using `tkinter` or `streamlit`.
- Add **statistical tracking** for how many numbers of each type were detected.  
- Include **unit tests** for each number-checking method.  
- Extend to detect **new types of numbers** (e.g., Catalan, Mersenne, or Smith numbers).  
- Allow **batch input** from a file.  

---

## 👩‍💻 Author
**Amineh Alimohammadi**  
📧 [amineh.alimohammadi@gmail.com]  
💼 [GitHub Profile](https://github.com/AminehAlm)

---

## 📄 License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.