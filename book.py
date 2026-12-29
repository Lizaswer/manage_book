from decimal import Decimal
from datetime import datetime


class Book:
    def __init__(self, title: str, author: str, year: int, price: Decimal) -> None:
        self.__title: str = title
        self.__author: str = author

        self.__year: int = datetime.now().year
        self.__price: Decimal = Decimal('0.00')

        self.__MINIMAL_PRICE: Decimal = Decimal('0.00')
        self.__MINIMAL_PERCENT: Decimal = Decimal('0.00')
        self.__MAXIMAL_PERCENT: Decimal = Decimal('100.00')

        self.set_year(year)
        self.set_price(price)

    def set_year(self, year: int) -> bool:
        current_year = datetime.now().year

        if year <= current_year:
            self.__year = year
            return True
        else:
            return (False, "Ошибка! Год издания не может быть больше текущего")

    def set_price(self, price: Decimal) -> bool:
        decimal_price = Decimal(str(price))
        decimal_minimal_price = Decimal(str(self.__MINIMAL_PRICE))

        if decimal_minimal_price > decimal_price:
            return (False, 'Стоимость не может быть отрицательна!')

        self.__price = decimal_price
        return True

    def apply_discount(self, percent: float) -> None:
        if self.__MINIMAL_PERCENT <= percent <= self.__MAXIMAL_PERCENT:
            decimal_percent = Decimal(str(percent))
            discount_amount = self.__price * decimal_percent / Decimal('100')
            self.__price = (self.__price - discount_amount).quantize(Decimal('0.01'))
            print(f"Применена скидка {percent}%. Новая цена: {self.__price} руб.")
        else:
            print(f"Некорректный процент скидки ({percent}%). Допустимо от 0 до 100.")

    def get_book_info(self) -> str:
        book_info = f"Название: {self.__title} | Автор: {self.__author} | Год издания: {self.__year} | Стоимость: {self.__price} руб."
        return book_info
