class myclass():
    #creating a private variable(use __)
    __var1= 14

    #private method
    def __method1(self):
        print("Private functions and private variables")

    def public(self):
        print("Public functions")
        print(self.__var1)

obj= myclass()
obj.public()
#obj.__method1()
print(obj.__var1)

        