"""
Daily learning journal logger:

Build a python script that allow you to maintain daily learning jornal. Each entry will be saved into .txt file along with timestamp.'

Your program should :
1- Ask the user what they should learn today
2- Add the entry to the file called learning_journal.txt
3- Each learning should include date and time it was written
4- The journal should **append** new entry instead of overwrite .

Bonus :
- Add option rating (1-5) for how the productive the day was.
- Show a confirmation message after saving the entry
- make sure the format is clean and easy to read when opening the file

"""
import datetime

user_prod_name = input("Entry your productivity :").strip()
rating = input("Enter rating between (1-5)  :").strip()

now = datetime.datetime.now()
formatted_time = now.strftime("%Y-%m-%d - %I:%M %p")

journal_entry = f'\n{formatted_time} {user_prod_name}\n'

if journal_entry:
    journal_entry += f'\n Productivity Rating : {rating}'
journal_entry +='\n' + "-" * 50    

with open("learning_journal.txt", 'a', encoding='utf-8') as f: # for append file use "a"
    f.write(journal_entry)

print("your journal entry have been saved in learning_journal.txt")


