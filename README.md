Password Generator

Create strong, secure passwords in seconds using Python.

!Python !Module !Interface !Status

Overview

Weak passwords can make online accounts vulnerable to attacks.

This project allows users to generate random passwords by choosing their preferred password length and character types.

It uses Python's built-in secrets module, which is designed for generating cryptographically strong random values and is suitable for security-sensitive applications.

I built this project as part of my Python learning journey, focusing on functions, loops, input validation, and secure random password generation.

Features
Custom password length.
Option to include uppercase letters (A-Z).
Option to include lowercase letters (a-z).
Option to include numbers (0-9).
Option to include special characters.
Secure random selection using Python's secrets module.
Input validation for password length.
Input validation for Y/N responses.
Requires at least one character type to be selected.
Generate multiple passwords in one session.
How It Works
The program starts and welcomes the user.
The user enters the desired password length.
The program validates the entered length.
The user chooses which character types to include.
The program validates each response.
A character pool is created using the selected character types.
The program checks that at least one character type is selected.
The secrets.choice() function randomly selects characters from the pool.
The generated password is displayed.
The user can choose to generate another password or exit.
Technologies Used
Technology	Purpose
Python 3	Main programming language
secrets module	Secure random character selection
string module	Provides letters, digits, and special characters
Functions	Organise code into reusable sections
Loops	Repeat input prompts and password generation
Conditional statements	Handle character selection and validation
try / except	Handle invalid numerical input
How to Run
Step 1: Clone the Repository
bash
git clone https://github.com/alphakhan00/password-generator.git

Step 2: Open the Project Folder
bash
cd password-generator

Step 3: Run the Program
bash
python main.py


On some systems, use:

bash
python3 main.py

Requirements
Python 3 installed on your system.
No additional third-party packages are required.
Example Output
text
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

(your randomly generated password appears here)

==================================
Would you like to generate another password? (Y/N): N
Thank you for using Password Generator!

What I Learned
Organising Python programs using functions.
Using loops for repeated user input.
Validating user input with conditional statements.
Handling invalid input using try / except.
Understanding why secrets is more suitable than random for password generation.
Using Python's built-in string module.
Building a character pool based on user preferences.
Generating random passwords using secrets.choice().
Future Improvements
Ensure every selected character type appears at least once.
Add an option to copy passwords to the clipboard.
Add a password strength indicator.
Develop a simple graphical user interface (GUI).
Author

Muhammad Arshad

Computer Science student interested in cybersecurity.

GitHub: @alphakhan00

If you find this project useful, please consider giving it a star!
