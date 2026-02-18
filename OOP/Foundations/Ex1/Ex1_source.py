class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author 
        self.pages = pages
        self.price = price

    def display_info(self):
        print(f"Title: {self.title:12} | Author: {self.author:7} |" f"Pages: {self.pages:3} | Price: {self.price}")


    def discount_price(self, percentage):
        discount_amount = self.price * (percentage / 100)
        self.price -= discount_amount

    def is_long(self):
        return self.pages > 300
    
book1 = Book("Hope is the light of feather", "Penacony", 999, 30000)
book2 = Book("Who am I", "Archeron", 66, 66000)
book3 = Book("Tao quan 2024", "Peak", 1000, 2024000)
book4 = Book("Will you still love me", "Meow", 2705, 2705000)
book5 = Book("In the end of the tunnel", "Lamlight", 1202, 1202000)

def main():
    acp_opt = [1,2,3,0]
    while True:
        print("Option Board:")
        print("1. Display book info")
        print("2. Apply discount")
        print("3. Is this book long")
        print("0. Exit program")
        user_choice = input("Insert your option: ")
        if 



if "__main__" == __name__:
    main()


