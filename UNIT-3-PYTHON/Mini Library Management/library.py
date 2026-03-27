books = ["Python", "Java", "C++"]

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. View Available Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Books in library:", books)

    elif choice == 2:
        book = input("Enter book name to borrow: ")
        if book in books:
            books.remove(book)
            print("Book borrowed successfully!")
        else:
            print("Book not available")

    elif choice == 3:
        book = input("Enter book name to return: ")
        books.append(book)
        print("Book returned successfully!")

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
