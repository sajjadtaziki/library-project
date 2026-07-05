class BookDetails:
    def __init__(self, title, author, publication_year, price, stock):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.price = price
        self.stock = stock

    def __str__(self):
        return (f"Name Book : {self.title}\n"
                f"Book author : {self.author}\n"
                f"Publication date : ({self.publication_year}) \n"
                f"price : {self.price} T \n"
                f"Stock: {self.stock}\n"
                "____________________________________________________________________")