class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []


class Librarian:
    def issue_book(self, book, member):
        if book.is_issued:
            print("Book is already issued.")
        else:
            book.is_issued = True
            member.borrowed_books.append(book)
            print(f"{book.title} issued to {member.name}.")

    def return_book(self, book, member):
        if book in member.borrowed_books:
            member.borrowed_books.remove(book)
            book.is_issued = False
            print(f"{book.title} returned successfully.")
        else:
            print("This member has not borrowed this book.")


book1 = Book("Python Basics", "John")
member1 = Member("Arun")
librarian = Librarian()

librarian.issue_book(book1, member1)
librarian.issue_book(book1, member1)
librarian.return_book(book1, member1)
