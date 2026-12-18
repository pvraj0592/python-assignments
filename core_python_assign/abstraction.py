#abstraction> show only neccessary feature to the user
#hide internal details from user
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay_method(self,amount):
        pass
class Gpay(Payment):
    def pay_method(self,amount):
        print(amount,"pay by Gpay method")
class Phonepe(Payment):
    def pay_method(self,amount):
        print(amount,"pay by Phonepe method")
g=Gpay()
g.pay_method(500)
p=Phonepe()
p.pay_method(1000)

