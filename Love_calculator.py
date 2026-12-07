'''
Love Calculator Challenge

Instructions:
Write a function called calculate_love_score() that tests the compatibility between two names.
To work out the love score between two people:
1. Take both people's names and check for the number of times the letters in the word TRUE occur.
2. Check for the number of times the letters in the word LOVE occur.
3. Combine these numbers to make a 2-digit number and print it out.

Example Input:
calculate_love_score("Kanye West", "Kim Kardashian")

Example Output:
42 '''
#-----------------------------------------------------------------------------------------"
def calculate_love_score(name_1, name_2):
    combined_names = (name_1 + name_2).lower()
    
    true_total = 0
    love_total = 0
    
    for letter in "true":
        true_total += combined_names.count(letter)
        
    for letter in "love":
        love_total += combined_names.count(letter)
        
    print(f"{true_total}{love_total}")
calculate_love_score(name_1="gopikrishna",name_2="python")
