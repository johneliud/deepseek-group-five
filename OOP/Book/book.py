import datetime

class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        
    def display_book_information(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Publication Year: {self.publication_year}")
        
    def is_book_a_classic(self):
        current_year = datetime.datetime.now().year
        print(f"Current Year: {current_year}")
        age = current_year - self.publication_year
        return age > 50
        
book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
book.display_book_information()
print(f"Is book a classic? {book.is_book_a_classic()}")

print()

book2 = Book("To Kill a Mockingbird", "Harper Lee", 2020)
book2.display_book_information()
print(f"Is book a classic? {book2.is_book_a_classic()}")