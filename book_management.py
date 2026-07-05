from Book_Details import BookDetails
import jdatetime


def add_books(books: list):
    # گرفتن عنوان کتاب
    while True:
        title = input("Please enter book title: ")
        # بررسی وجود کتاب بر اساس عنوان
        exists = False
        for book in books:
            if book.title == title:
                print(f"Book '{title}' already exists!")
                exists = True
                break
        if not exists:
            break

    author = input("Please enter author: ")

    # تاریخ
    while True:
        date_str = input("Please enter publication date (1405-6-15): ")
        try:
            date_obj = jdatetime.datetime.strptime(date_str, '%Y-%m-%d')
            break
        except ValueError:
            print("Invalid date format!")

    # قیمت (عدد)
    while True:
        try:
            price = int(input("Please enter price: "))
            break
        except ValueError:
            print("Please enter a valid number!")

    # موجودی (عدد)
    while True:
        try:
            stock = int(input("Please enter stock: "))
            break
        except ValueError:
            print("Please enter a valid number!")


    date = str (date_obj)
    new_book = BookDetails(title, author, date, price, stock)
    books.append(new_book)
    print(f"✅ Book '{title}' added successfully!")
    print(books)


def show_books(books: list):
    if not books:
        print("No books in library!")
        return

    print("\n--- All Books ---")
    for book in books:
        print(book)  # __str__ به صورت خودکار صدا زده می‌شود

def remove_books(books: list):
    found = False
    name_remove_nook=input("Please enter book name to remove: ")
    for book in books:
        if name_remove_nook == book.title:
            books.remove(book)
            print(f"Book '{book.title}' removed successfully!")
            found = True
            break
    if not found:
        print("This book does not exist!")
