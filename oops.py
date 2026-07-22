#accecc modifiers
class A:
    def __init__(self,name,age,gender):#constructor
        self.__name=name#private variable can aaccessed inside of same class which defines with
        self._age=age#protected variable can aaccessed inside of same class which defines with
        self.gender=gender#public variable can aaccess inside of same class which defines with
a1=A("likitha",20,"female")#a1 represents 'self'
a2=A("Niharika",20,"female")
print(a1.__name)
print(a1._age)
print(a2.gender)