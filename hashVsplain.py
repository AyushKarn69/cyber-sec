import hashlib


def hash_pass(password):
    return hashlib.sha256(password.encode()).hexdigest()

def plain_text_store():
    print("\n Plaintext Password Storage")
    password = input("enter password: ")

    stored_pass =password

    print("Stored password: ", stored_pass)


def hash_store():
    print("\n Hashed Password Storage")
    password = input("Enter Password: ")
    hashed_pass = hash_pass(password)
    print("Hashed Password: ", hashed_pass)
    login_password = input("\nEnter password again to login: ")
    login_hash = hash_pass(login_password)

    if login_hash == hashed_pass:
        print("Login Successful")
    else:
        print("Incorrect Password")


def main():
    n=True
    while(n):
        print("1. Plaintext Password Storage")
        print("2. Hashed Password Storage")

        choice = input("Enter choice: ")

        if choice == "1":
            plain_text_store()
            print("\n")
        elif choice == "2":
            hash_store()
            print("\n")
        else:
            print("Invalid choice")
            n=False

if __name__ == "__main__":
    main()
