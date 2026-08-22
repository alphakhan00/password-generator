import string
import secrets


def get_yes_no(question):
    while True:
        answer = input(question).strip().upper()

        if answer in ("Y", "N"):
            return answer

        print("Invalid input! Please enter only Y or N.")


def get_password_length():
    while True:
        try:
            length = int(input("Enter the password length: "))

            if length > 0:
                return length

            print("Password length must be greater than 0.")

        except ValueError:
            print("Invalid input! Please enter a number.")


def generate_password(length, use_upper, use_lower, use_numbers, use_special):
    character_pool = ""

    if use_upper == "Y":
        character_pool += string.ascii_uppercase

    if use_lower == "Y":
        character_pool += string.ascii_lowercase

    if use_numbers == "Y":
        character_pool += string.digits

    if use_special == "Y":
        character_pool += string.punctuation

    if not character_pool:
        return None

    return "".join(secrets.choice(character_pool) for _ in range(length))


def main():
    print("""
==================================
       PASSWORD GENERATOR
==================================
Welcome! Let's create a strong password.
""")

    while True:
        length = get_password_length()

        use_upper = get_yes_no("Do you want uppercase letters? (Y/N): ")
        use_lower = get_yes_no("Do you want lowercase letters? (Y/N): ")
        use_numbers = get_yes_no("Do you want numbers? (Y/N): ")
        use_special = get_yes_no("Do you want special characters? (Y/N): ")

        password = generate_password(
            length,
            use_upper,
            use_lower,
            use_numbers,
            use_special
        )

        if password is None:
            print("\nYou must select at least one character type.")
            continue

        print("\n==================================")
        print("Password generated successfully!")
        print("Generated Password:")
        print(f"\n{password}\n")
        print("==================================")

        again = get_yes_no("Would you like to generate another password? (Y/N): ")

        if again == "N":
            print("Thank you for using Password Generator!")
            break


if __name__ == "__main__":
    main()
