class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn})"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book}")

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print(f"Removed: {book}")
                return
        print("Book not found.")

    def list_books(self):
        if not self.books:
            print("No books in the library.")
        else:
            print("Books in the library:")
            for book in self.books:
                print(book)


# Example usage
if __name__ == "__main__":
    library = Library()
    
    book1 = Book("1984", "George Orwell", "123456789")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "987654321")
    
    library.add_book(book1)
    library.add_book(book2)
    
    library.list_books()  # Should list all books
    
    library.remove_book("123456789")  # Remove book with ISBN 123456789
    library.list_books()  # Should list remaining books
