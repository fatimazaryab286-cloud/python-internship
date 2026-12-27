from helpers import validate_email,generate_password,calculate_tip,count_words

def main():
    while True:
       print("--Python ToolKit--")
       print("1. Email Validator")
       print("2. Password Generator")
       print("3. Word Counter")
       print("4. Tip Calculator")
       print("5. Exit")
       try:
            choice = input("Enter your choice: ")      #take user's input
            if choice == "1":
                email = input("Enter your email: ")
                result = validate_email(email)  #checking the email using our helper function
                if result:          
                   print("Email is valid!")
                else:
                   print("Email is invalid!")
            elif choice == "2":
                length = int(input("Enter password length (8-32): "))
                password = generate_password(length)  #generating password using the given length
                if password:
                    print("Generated password:", password)
                else:
                    print("Password length must be between 8 and 32.")
            elif choice == "3":
                text = input("Enter a sentence: ")
                total_words = count_words(text)  #counting words using our helper function
                print("Total words:", total_words)  #displaying the word count
            elif choice == "4":
                bill_amount = float(input("Enter bill amount: "))
                tip_percentage = float(input("Enter tip percentage: "))
                result = calculate_tip(bill_amount, tip_percentage)  #calculating tip and total bill
                if result:
                   tip, total = result  #separating the two returned values
                   print("Tip amount:", tip)
                   print("Total bill:", total)
                else:
                   print("Bill amount and tip percentage cannot be negative.")
            elif choice== "5":
                print("Thank you for using Python Toolkit!")
                break
            else:
                 print("Invalid choice. Please select from 1 to 5.")
       except ValueError:
            print("Invalid input. Please enter the correct value.")

if __name__ == "__main__":
    main()