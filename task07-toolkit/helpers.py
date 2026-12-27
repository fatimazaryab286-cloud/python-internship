import string               #provides different character calculations
import secrets


def validate_email(email):
    """Check if an email address follows basic formatting rules"""
    if not email:            #if email is empty 
        return False
    if email.count("@")!=1:   #if email does not contain exactly one '@'
        return False
    parts = email.split("@")       #checks if there is any word before and after @
    if parts[0]=="" or parts[1]=="":
        return False
    if "." not in parts[1]:     #if there is no dot in the domain
        return False
    if parts[1].endswith("."):    #if email endswith dot instead of 'com' or other domain name
        return False
    if parts[1].startswith("."):    #if there is dot immediately after @
        return False
    return True

def generate_password(length):
    """Generate a random password with the given length."""
    if length<8 or length>32:     #if given length is less than 8 or greater than 32
        return False
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""                 #empty string to store our password
    for _ in range(length):              #here we don't actually need the loop variable so using ' _'
        password += secrets.choice(characters)     #chooses random character and adds it to the password
    return password

def count_words(text):
    """Count the number of words in a text."""
    separator=text.split()          #separates the words in a text 
    return len(separator)            #counts them and returns the total length 

def calculate_tip(bill_amount, tip_percentage):
    """Calculate the tip and total bill."""
    if bill_amount<0 or tip_percentage<0:     #if bill amount or tip percentage is negative
        return False
    tip_amount=bill_amount*(tip_percentage/100)     #calculation of tip amount
    tip_amount=round(tip_amount,2)                  #rounding the tip amount to 2 decimal places
    total_bill=tip_amount+bill_amount               #calculation of total bill after adding tip 
    total_bill=round(total_bill,2)                   #rounding the total bill amount to two decimal places
    return tip_amount,total_bill


 
