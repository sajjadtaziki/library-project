from melli_code import is_valid, validate, InvalidNationalCode

import check


def borrowing_a_book (books = list , members = list ):
    while True:

        while True:
            code = input("Please enter your national code: ")
            try:
                validate(code)
                break
            except InvalidNationalCode:
                print("Please enter a valid national code !!")
                continue
        a =False
        for member in members:
            if code == member.national_id:
                if check.chek_time(member):
                    new_book=check.book_check(books, member)
                    member.the_book_of_trusts.append(new_book)
                    return "The book has been added"
                    a = True
            if not a :
                return "Your national ID does not exist. Please register first"





