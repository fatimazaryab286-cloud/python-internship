secret_number=33              #secret number 
num_of_guesses=0              #initially number of guesses are zero 
print("You have 5 chances to guess the secret number")      
while num_of_guesses<5:                   #loop condition 
    user_input=int(input("Enter the secret number: "))      #taking user input
    num_of_guesses+=1                              #increment the guess number in every attempt    
    if user_input==secret_number:             #if user enters the same number as secret number
        print(f"Correct secret number is {secret_number}.You guessed it in {num_of_guesses} counts.")
        break                                  #loop ends
    elif user_input<secret_number:             #if user input is lower than secret number
        print("Too Low!")   
    elif user_input>secret_number:          #if user input is greater than secret number
        print("Too High!")    
else:                       #this else statement executes if the loop finishes naturally and the condition of loop becomes false
    print(f"You have run out of guesses.The correct number is {secret_number}")          
    

      
        
    
