from melli_code import is_valid, validate, InvalidNationalCode
import re
import jdatetime
from persiantools.jdatetime import JalaliDate
import datetime
from Time import subscription_time

def check_national_id(members):
    while True:
        code = input("Please enter your national code: ")
        try:
            validate(code)
        except InvalidNationalCode:
            print("Please enter a valid national code !!")
            continue

        is_duplicate = False
        for member in members:
            if code == member.national_id:
                print("The national ID has already been entered.")
                is_duplicate = True
                break

        if is_duplicate:
            continue



        return code


def email_check(members):
    """
    Receive email from user and validate it
    """
    while True:
        email = input("Please enter your email address: ")


        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

        if not re.match(pattern, email):
            print("Email is not valid. Please enter a valid email address !!")
            continue


        is_duplicate = False
        for member in members:
            if email == member.email:
                print("This email is already registered!")
                is_duplicate = True
                break

        if is_duplicate:
            continue

        return email
def check_phone(members):
    """
    Checks the phone number and the existence of the phone number
    """
    while True:

        phone_input = input("Please enter your phone number: ")

        if not phone_input.isdigit():
            print("Please enter a valid phone number !!")
            continue
        if phone_input[0] != 0 and phone_input[1] != 9 and len(phone_input) != 11:
            print("Phone number must start with 09 and have 11 digits (e.g., 09123456789)")
            continue

        is_duplicate = False
        for member in members:
            if phone_input == member.phone_number:
                print("This number has already been registered.")
                is_duplicate = True
                break

        if not is_duplicate:
            return phone_input
def chek_time(member_id):
    today = JalaliDate.today()
    ent_time =member_id.subscription[1]
    if ent_time > today:
        return True
    elif ent_time == today:
        print("Your subscription will expire today")
        return False
    else:
        print("Your subscription has expired")
        return False


def book_check(books, member_id):
    today = JalaliDate.today()
    while True:
        my_book = input("Please enter your book: ")
        for book in books:
            if my_book == book.title:
                if len(member_id.the_book_of_trusts) >= 5:
                    print("You already have more than three borrowed books. You cannot borrow another book.")
                    return False
                else:
                    while True:
                        print("__Book borrowing time__")
                        print("One month, 50 thousand")
                        print("Two  month, 100 thousand")
                        print("Three month, 150 thousand")
                        print("Four month, 200 thousand")
                        while True:
                            try:
                                num = int(input("Enter the desired code for the month of trust"))
                                break
                            except ValueError:
                                print("Please enter a valid code !!")
                        book.stock-=1
                        if num == 1 :
                            print("The book loan has been extended for one month for you")
                            print("Each day of delay incurs a penalty of 1 Toman")
                            future_date = today + datetime.timedelta(days=30)
                            return [book.title,"1 month", future_date]
                        elif num == 2 :
                            print("The book loan has been extended for two month for you")
                            print("Each day of delay incurs a penalty of 1 Toman")
                            future_date = today + datetime.timedelta(days=60)
                            return [book.title,"2 month", future_date]
                        elif num == 3 :
                            print("The book loan has been extended for three month for you")
                            print("Each day of delay incurs a penalty of 1 Toman")
                            future_date = today + datetime.timedelta(days=90)
                            return [book.title,"3 month", future_date]
                        elif num == 4 :
                            print("The book loan has been extended for four month for you")
                            print("Each day of delay incurs a penalty of 1 Toman")
                            future_date = today + datetime.timedelta(days=120)
                            return [book.title,"4 month", future_date]
                        else:
                            print("Please Enter Number of range 1 or 4")

            else:
                print("This book does not exist")

