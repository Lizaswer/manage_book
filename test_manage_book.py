from decimal import Decimal
from book import Book

book = Book("Война и мир", "Толстой", 1869, Decimal("1000.00"))

book.get_book_info()

book.apply_discount(10)
book.get_book_info()

book.apply_discount(0)
book.get_book_info()

print(book.set_year(2021))
book.get_book_info()

print(book.set_year(3000))
book.get_book_info()

print(book.set_price(Decimal("-50")))
book.get_book_info()