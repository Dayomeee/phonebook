from storage import load_contacts, save_contacts, log


def main():
    my_contacts = load_contacts()
    while True:
        print(
            "Choose operation:",
            "1. Add contact",
            "2. Find by name",
            "3. Delete contact",
            "4. Show all",
            "5. Exit",
            sep="\n",
        )
        operation = input()
        if operation == "1":
            print("How you want to call contact:", end=" ")
            name = input().lower()
            print(f"Which number {name} have:", end=" ")
            number = input()
            my_contacts[name] = number
            print("Contact added!")
            log("Contact added")
        elif operation == "2":
            print("Enter the name of the contact you would like to find:", end=" ")
            name = input().lower()
            try:
                print(name + ":", my_contacts[name])
                log("Contact was found by name")
            except KeyError:
                print("Contact not found")
        elif operation == "3":
            print("Choose contact to delete:", end=" ")
            contact = input().lower()
            try:
                del my_contacts[contact]
                print("Contact has been deleted")
                log("Contact was deleted")
            except KeyError:
                print("Contact not found")
        elif operation == "4":
            for key, value in my_contacts.items():
                print(f"Name: {key} | Number: {value}")
            log("All contacts were shown")
        elif operation == "5":
            log("The program has been closed")
            break
        else:
            print("Unknown option")
    save_contacts(my_contacts)


if __name__ == "__main__":
    main()
