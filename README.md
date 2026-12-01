<h1 align="center">🔐 PASSWORD GENERATOR</h1>

<h2 align="center">Create strong, secure passwords in seconds</h2>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white&style=for-the-badge" alt="Python 3">
  <img src="https://img.shields.io/badge/Module-secrets-green?style=for-the-badge" alt="secrets module">
  <img src="https://img.shields.io/badge/Interface-CLI-black?style=for-the-badge" alt="Command line">
  <img src="https://img.shields.io/badge/Status-Complete-success?style=for-the-badge" alt="Status">
</p>

<p align="center">
  <img src="YOUR-SCREENSHOT-NAME.png" alt="Password Generator running in the terminal" width="700">
</p>

---

<h1 align="center">📌 OVERVIEW</h1>

<h3 align="center">Weak passwords are one of the most common causes of hacked accounts.</h3>

This project lets you build a strong password in seconds, choosing exactly which character types to include. It uses Python's **`secrets`** module, which is designed for security-sensitive random choices, instead of the ordinary `random` module.

I built it as a practical project while learning Python, with a focus on clean functions, input validation and secure randomness.

---

<h1 align="center">✨ FEATURES</h1>

<h3>

- 🔢 Custom password length
- 🔠 Choose uppercase letters
- 🔡 Choose lowercase letters
- 🔟 Choose numbers
- 🔣 Choose special characters
- 🛡️ Secure random selection with `secrets`
- ✅ Input validation: wrong input is rejected and asked again
- 🔁 Generate as many passwords as you like in one run

</h3>

---

<h1 align="center">⚙️ HOW IT WORKS</h1>

```mermaid
flowchart TD
    A[Start] --> B[Enter password length]
    B -->|Not a number or 0 or less| B
    B --> C[Choose character types: Y/N]
    C -->|Invalid answer| C
    C --> D{At least one type chosen?}
    D -->|No| B
    D -->|Yes| E[Build the character pool]
    E --> F[Pick each character with secrets]
    F --> G[Show the password]
    G --> H{Generate another?}
    H -->|Y| B
    H -->|N| I[End]
```

---

<h1 align="center">🧰 TECHNOLOGIES USED</h1>

| Technology | Purpose |
|---|---|
| **Python 3** | Main language |
| **`secrets` module** | Secure random character selection |
| **`string` module** | Ready-made letter, digit and symbol sets |
| **Functions and loops** | Clean, reusable structure |
| **`try / except`** | Handling wrong input |

---

<h1 align="center">🚀 HOW TO RUN</h1>

<h3>Step 1: Clone the repository</h3>

```bash
git clone https://github.com/alphakhan00/password-generator.git
```

<h3>Step 2: Open the folder</h3>

```bash
cd password-generator
```

<h3>Step 3: Run the program</h3>

```bash
python main.py
```

> You need Python 3 installed. On some systems use `python3 main.py`.

---

<h1 align="center">💻 EXAMPLE</h1>

```text
==================================
       PASSWORD GENERATOR
==================================
Welcome! Let's create a strong password.

Enter the password length: 16
Do you want uppercase letters? (Y/N): Y
Do you want lowercase letters? (Y/N): Y
Do you want numbers? (Y/N): Y
Do you want special characters? (Y/N): Y

==================================
Password generated successfully!
Generated Password:

(your random password appears here)

==================================
Would you like to generate another password? (Y/N): N
Thank you for using Password Generator!
```

---

<h1 align="center">📚 WHAT I LEARNED</h1>

<h3>

- Organising a program into small functions
- Validating user input with loops and `try / except`
- Why `secrets` is the right choice for passwords, not `random`
- Building a character pool and selecting from it safely

</h3>

---

<h1 align="center">🔮 FUTURE IMPROVEMENTS</h1>

- [ ] Make sure every selected character type appears at least once
- [ ] Copy the password to the clipboard
- [ ] Show a password strength indicator
- [ ] Add a simple graphical interface

---

<h1 align="center">👤 AUTHOR</h1>

<h2 align="center">Alpha</h2>

<p align="center">Computer Science student, interested in cybersecurity.</p>

<p align="center">GitHub: <a href="https://github.com/alphakhan00">@alphakhan00</a></p>

---

<p align="center"><b>⭐ If you found this project useful, give it a star!</b></p>
