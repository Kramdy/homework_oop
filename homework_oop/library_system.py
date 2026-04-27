# 6) Створіть класи Book і Library, які будуть взаємодіяти між собою.
#    Клас Book:
#    назва
#    автор
#    кількість сторінок
#    ідентифікатор книги
#    Методи:
#    виводити інформацію про книгу
#
#    Клас Library:
#    список книг у бібліотеці
#    Методи:
#    додати книгу до бібліотеки
#    видалити книгу за ідентифікатором
#    шукати книгу за назвою та повертати її інформацію
class Book:
    def __init__(self, book_id, title, author, pages):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.pages = pages

    def show_info(self):
        return (
            f"Book id: {self.book_id}\n"
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Pages: {self.pages}"
        )


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def delete_book_by_id(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                return f"Book with id {book_id} was deleted."
        return f"Book with id {book_id} was not found."

    def find_book_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.show_info()
        return "Book not found."

    def show_all_books(self):
        if len(self.books) == 0:
            return "Library is empty."

        result = ""
        for book in self.books:
            result += book.show_info() + "\n" + "-" * 20 + "\n"
        return result.strip()


def demo_library_system():
    print("Task 6:")
    library = Library()

    library.add_book(Book(1, "Flowers for Algernon", "Daniel Keyes", 311))
    library.add_book(Book(2, "The Minds of Billy Milligan", "Daniel Keyes", 456))
    library.add_book(Book(3, "The Fifth Sally", "Daniel Keyes", 267))

    print("All books:")
    print(library.show_all_books())

    print("\nFind book:")
    print(library.find_book_by_title("The Minds of Billy Milligan"))

    print("\nDelete book:")
    print(library.delete_book_by_id(3))
    print(library.show_all_books())
