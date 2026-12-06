contact_book=[]         #empty list to store contact dictionaries
while True:
    print("Type the action that you want to perform.")
    print("Following actions can be performed:'Add','Search','list','Delete'.")
    print("To quit the program press 'quit'.")
    choice=input("Enter your choice: ").lower()      #taking input from user about the action 
    if choice=='add':                             #if user enters option add
        name=input('Enter the name of contact: ').strip()        #ask user to enter name of contact 
        phone_number=input('Enter the phone number of contact: ').strip()       #ask user to enter phone number of contact
        email=input('Enter the email of contact: ').strip()                    #ask user to enter email of contact
        if not name or not phone_number or not email:       #if user enters anything empty 
            print("All fields are required! Contact not added.")
        else:
            contact={'name':name,'phone_number':phone_number,'email':email}  #store the name,phone number and email in a dictionary that  user entered
            contact_book.append(contact)      #add that dictionary to above list 
            print("Contact Added Successfully!")
    elif choice=='list':                  #if user enters option 'list'
            if not contact_book:            #if list is empty 
                print("Your contact book is empty!")   #print the empty list
            for list_items in contact_book:     #go through all the dictionaries in the list 
               print(list_items)               #print all the dictionaries in the list 
    elif choice=='search':                    #if user enters the option 'search'
        find_contact=input('Type the contact that you want to search.Enter full name: ')  #ask the user to enter the name of contact that they want to search 
        contact_found=False             #initialize a boolean variable to check if you found that name later
        for searching in contact_book:       #searching the dictionaries in the contact book
            if searching["name"].lower()==find_contact.lower():   #if name found as the value of 'name' key in any dictionary
                   print("match",searching)                     #return that name
                   contact_found=True                         #change that boolean variable to True 
        if contact_found:                                   #if the boolean variable is changed to True
            print("Contact Found!")                          #print Contact found
        else:                                                #if boolean variable is not changed to True
            print("Contact Not Found!")                       #print contact not found
     

    elif choice == 'delete':                                  #if user enters the option 'delete'
        contact_to_delete = input("Enter the name of contact to delete: ")     #ask the user to enter the name of contact that they want to delete
        matches = []                                          #initialize a new list to store the matched names to store duplicate names

        for check_name in contact_book:                       #check the dictionaries for that name in the original list 
            if check_name["name"].lower() == contact_to_delete.lower():  #if that name is found
                matches.append(check_name)                          #store it to new list named matches

        if not matches:                                            #if matches is still empty 
            print("Contact Not Found!")                           #no contact found

        else:                                                    #otherwise
            for number, one_contact in enumerate(matches, start=1):     #loops through the matches list printing their ids too
                print(number, one_contact)                               #print conatact dictionaries with their id that were found in matches
            try:
               number_choice = int(input("Which Contact do you want to delete? "))      #ask the user to enter the contact that they want to delete

               if 1 <= number_choice <= len(matches):                 #if the number that user entered is within the range of total contact dictionaries found in matches
                   contact_book.remove(matches[number_choice-1])       #remove the contact by subtracting one from user's choice
                   print("Contact Deleted Successfully!")               #print successful message
               else:                                                   #otherwise
                   print("Invalid Selection!")                          #invalid selection 
            except ValueError:
                print("Please enter a valid number.")
    elif choice=='quit':                                        #if user chooses the option 'quit'
        break                                                    #break out of loop and quit
    else:                                                     #otherwise
        print("Not an option.Please choose from the given actions.")     #print invalid message