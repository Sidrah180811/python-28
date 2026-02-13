class computer():
    def __init__(self):
        self.__maxp= 900
    def pay(self):
        print("The price of the computer is: ", self.__maxp)
    def change(self, price):
        self.__maxp= price 

c= computer()
c.pay()
c.__maxp= 800
c.pay()
c.change(1000)
c.pay()