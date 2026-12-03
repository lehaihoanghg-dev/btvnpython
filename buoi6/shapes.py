import math
from abc import ABC , abstractmethod
class Shape(ABC):
    def __init__ (self , size):
        if(size <= 0) : raise ValueError("kich thuoc sai")
        self._size = size
    @property#dong goi
    def size(self):
        return self._size
    @abstractmethod#truu tuong
    def area(self):
        pass
class Square(Shape):#ke thua
    def area(self):#da hinh
        return self._size * self._size
class Circle(Shape):#ke thua
    def area(self):#da hinh
        return self._size * self._size * math.pi
def total_area(shapes):
    tong = 0
    for s in shapes:
        tong += s.area()
    return tong
    
print(Square(3).area())
print(round(Circle(2).area() , 2))

try:
    Circle(0)
except ValueError as a:
    print("Circle(0) bao loi" , a)


try:
    Circle(-1)
except ValueError as a:
    print("Circle(-1) bao loi" , a)



print(total_area([Square(3) , Circle(2)]))
print(total_area([])) 

try:
    Shape(3)
except ValueError as a:
    print("Shape(3) khong tao duoc" , a)