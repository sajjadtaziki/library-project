from Time import subscription_time
from Member_Class import Member
import check

def add_member(members : list):
    name_member = input("Enter your name: ")
    last_name = input("Enter your last name: ")
    national_id = check.check_national_id(members)
    email=check.email_check(members)
    n_phone=check.check_phone(members)


    subscription = subscription_time()
    the_book_of_trusts = []
    new_member = Member(name_member,last_name ,national_id , n_phone , email ,subscription ,the_book_of_trusts)
    members.append(new_member)
def show_members(members : list):
    if not members:
        print("No members registered")
        return
    else:
        print("__Show All Members__")
        for member in members:
            print(member)

