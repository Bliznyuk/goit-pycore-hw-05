def input_error(func):
    """
    Decorator that handles common user input errors for wrapped functions.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, IndexError):
            return "Invalid command usage. Please see the correct usage and try again"

    return inner


@input_error
def parse_input(user_input):
    """
    Parse user input into a command and its arguments.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts: dict[str, str]):
    """
    Add a new contact to the phonebook.
    """
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts: dict[str, str]):
    """
    Change an existing contact's phone number.
    """
    if args[0] not in contacts:
        return "Contact does not exist."

    contacts[args[0]] = args[1]
    return "Contact updated."


@input_error
def show_phone(args, contacts: dict[str, str]):
    """
    Show a contact's phone number by name.
    """
    if args[0] not in contacts:
        return "Contact does not exist."

    return contacts[args[0]]


def show_all(contacts: dict[str, str]):
    """
    Display all contacts in the phonebook.
    """
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])


def main():
    """
    Entry point of the assistant bot.
    """
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print(
                """
                Invalid command. Available commands:
                hello
                add <name> <phone>
                change <name> <new_phone>
                phone <name>
                all
                close
                exit
                """.strip()
            )


if __name__ == "__main__":
    main()
