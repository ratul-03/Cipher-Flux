# 🎯 Cipher Flux 

A simple command-line number guessing game built using Python. The player selects a difficulty level and attempts to guess a randomly generated number with feedback after each attempt.

---

## 📌 Features

* Welcomes The User

* Three difficulty levels:

  * Easy (1–10)
  * Medium (1–50)
  * Hard (1–100)
* Random number generation
* Continuous guessing until the correct answer
* Instant feedback:

  * "Number is low"
  * "Number is high"
* Input validation (basic)

---

## 🛠️ Technologies Used

* Python 3
* Built-in `random` module

---

## 🚀 How It Works

1. The user selects a difficulty level.
2. The program generates a random number within the selected range.
3. The user keeps guessing until the correct number is found.
4. After each guess, the program provides feedback:

   * If the guess is too low
   * If the guess is too high
5. The game ends when the correct number is guessed.

---

## ▶️ How to Run

1. Make sure Python is installed:

   ```bash
   python --version
   ```

2. Clone or download this project.

3. Run the script:

   ```bash
   python main.py
   ```

---

## 📂 Project Structure

```
.
├── main.py
└── README.md
```

---

## 🧠 Example

```
Choose difficulty: 
1. Easy (1 - 10)
2. Medium (1 - 50)
3. Hard (1 - 100)

Enter your choice: 1
Enter your guessed number: 5
Number is low
Enter your guessed number: 8
Number is high
Enter your guessed number: 7
Hurrah! You have guessed right number
```

---

## ⚠️ Known Limitations

* No attempt counter
* No replay option
* Basic input validation (can be improved further)

---

## 🔮 Future Improvements

* Add attempt counter
* Add scoring system
* Add replay feature
* Improve input validation
* Convert to GUI (Tkinter / Web app)

---

## 📄 License

This project is open-source and free to use.

---

## 👨‍💻 Author

Developed as a beginner Python project for learning purposes.
