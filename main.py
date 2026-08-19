import random



print("""
==================================
      PASSWORD GENERATOR
==================================
Welcome! Let's create a strong password.
""")

while True:
    try:
        password_length = int(input("Enter the password length: "))
        break
    except ValueError:
        print(" Invalid input! Please enter a number.")


while True:
    upper_case = input("Do you want uppercase letters? (Y/N): ").upper()

    if upper_case in ("Y", "y", "N", "n"):
        break
    else:
        print(" Invalid input! Please enter only Y or N.")
        
        
while True:
    lower_case = input("Do you want lowercase letters? (Y/N): ").upper()

    if lower_case in ("Y", "y", "N", "n"):
        break
    else:
        print(" Invalid input! Please enter only Y or N.")
        
while True:
    number = input("Do you want number? (Y/N): ").upper()

    if number in ("Y", "y", "N", "n"):
        break
    else:
        print(" Invalid input! Please enter only Y or N.")
        
while True:
    special_character = input("Do you want special characters? (Y/N): ").upper()

    if special_character in ("Y", "y", "N", "n"):
        break
    else:
        print(" Invalid input! Please enter only Y or N.")
        
        
character_pool = ""
if upper_case == "Y":
    character_pool += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
  
if lower_case == "Y":
    character_pool += "abcdefghijklmnopqrstuvwxyz"
if number == "Y":
    character_pool += "0123456789"
    
if special_character == "Y":
    character_pool += "!@#$%^&*()_+-=[]{}|;:,.<>?"
   
    
if character_pool=="":
    print("You must select at least one charachter.")
    
while True:
       
    password = ""
    for i in range(password_length):
    
        random_character = random.choice(character_pool)
        password += random_character
 
    print("==================================   PASSWORD GENERATOR     ==================================")
    print("✅ Your password has been generated successfully!")
    print("Generated Password:")
    print(f"*     ",password,"     *")
    print("==================================")


    while True:
        again=input("Would you like to generate the password again? Y/N").upper()
        if again=="Y":
            break
        elif again == "N":
            print("Thank you for using Password Generator!")
            exit()

        else:
            print(" Invalid input! Please enter only Y or N.")