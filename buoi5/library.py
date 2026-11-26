class Book:
    def __init__ (self , title , author):
        self.title = title
        self.author = author
        self._is_borrowed = False
    @property
    def is_borrowed(self):
        return self._is_borrowed
    def borrow(self):
        if not self._is_borrowed:
            self._is_borrowed = True
            return True
        else : return False
    def return_book(self):
        if self._is_borrowed:
            self._is_borrowed = False
            return True
        else: return False
    def describe(self):
        return f"{self.title} - {self.author}"
a = Book("Python cơ bản", "Linh")
b = Book("Git thực hành", "Hà")
print(a.describe())
print(b.describe())
print(a.borrow())
print(a.borrow())
print(b.is_borrowed)
print(a.return_book())
print(a.is_borrowed)
print(a.return_book())

