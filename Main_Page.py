import book_management
import member_management
import borrowing_a_book
books = []
members = []

while True:
    print("\n__ Welcome to my library __")
    print("1_ Add a new book")
    print("2_ Remove a book")
    print("3_ Show all books")
    print("4_ Register a new member")
    print("5_ Show all Member")
    print("6_ Borrowing a book")
    print("7_ Exit")

    while True:
        try:
            number = int(input("Enter a number: "))
            break
        except ValueError:
            print("Please enter a number!")

    if number == 1:
        book_management.add_books(books)
    elif number == 2:
        book_management.remove_books(books)
    elif number == 3:
        book_management.show_books(books)
    elif number == 4:
        member_management.add_member(members)
    elif number == 5:
        member_management.show_members(members)
    elif number == 6:
        borrowing_a_book.borrowing_a_book(books, members)
    elif number == 7:
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")