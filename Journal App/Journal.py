def add_entries():
    add=input("please add the name of your journal entry:")
    with open("Jornal.txt","a")as file:
        file.write(add+"\n")
    print("Entry saved!\n")

def read():
    with open("Jornal.txt","r")as file:
        content=file.read()
        print(content)

def main():
    while True:
        print("Welcome to my Journal App")
        print("Please pick an option \n 1. Add an entry \n 2. View an entry \n 3. exit")
        choice=input("please enter your choice:")
        
        if choice=="1":
            add_entries()


        if choice=="2":
            read()

        if choice=="3":
            break


main()