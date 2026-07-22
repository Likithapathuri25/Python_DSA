#accecc modifiers
"""class A:
    def __init__(self,name,age,gender):#constructor
        self.__name=name#private variable can aaccessed inside of same class which defines with
        self._age=age#protected variable can aaccessed inside of same class which defines with
        self.gender=gender#public variable can aaccess inside of same class which defines with
a1=A("likitha",20,"female")#a1 represents 'self'
a2=A("Niharika",20,"female")
print(a1.__name)
print(a1._age)
print(a2.gender)
def display(self):
    print(self.__name)
    print(self._age)
    print(self.gender)
def setAge(self, age):
    self._age=age
def getAge(self):
    return self.age
a1=A("likitha",20,"female")
print(a1.display())
a1=setAge(25)
print(a1.getAge())
a2=A("Niharika",20,"female")
print(a2.display())
a2=setAge(26)
print(a2.getAge())

from abc import ABC,abstractmethod
class BankAccount(ABC):
    def __init__(self, account_number, balance):
        self.__balance = balance  # Private attribute
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        self.__balance -= amount
    def getbalance(self):
        return self.__balance
    @abstractmethod
    def interestcalc(self):
        pass
class SavingsAccount(BankAccount):
    def interestrate(self):
        return  self.__balance*0.05  # 5% interest for savings account"""
    
#inheritance
class Animal:
    print("animal sound")
class Dog(Animal):
    def sound(self):
        print("woof")
class Cat(Animal):
    def sound(self):
        print("meow")