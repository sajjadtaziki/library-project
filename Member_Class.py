class Member:
    def __init__(self, first_name, last_name,national_id, phone_number , email , subscription : list , the_book_of_trusts : list):
        self.first_name = first_name
        self.last_name = last_name
        self.national_id = national_id
        self.phone_number = phone_number
        self.email = email
        self.subscription = subscription
        self.the_book_of_trusts = the_book_of_trusts

    def __str__(self):
        return (
            f"Name: {self.first_name} {self.last_name}\n"
            f"National ID: {self.national_id}\n"
            f"Phone Number: {self.phone_number}\n"
            f"Email: {self.email}\n"
            f"Subscription Type: {self.subscription[2]}\n"
            f"Start Date: {self.subscription[0]}\n"
            f"End Date: {self.subscription[1]}\n"
            f"The books are on loan: {self.the_book_of_trusts}\n"
            f"_____________________________________________"
        )