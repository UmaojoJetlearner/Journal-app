def add_entries():
    add=input("please add the name of your journal entry")
    with open("jornal.txt","a")as file:
        file.write(add)
    print("Entry saved!")


def main():
    print("Welcome to my Journal App")
    print("Please pick an option \n 1. Add an entry \n 2. View an entry \n 3. exit")
    choice=input("please enter your choice:")
    
    if choice=="1":
        add_entries()


main()