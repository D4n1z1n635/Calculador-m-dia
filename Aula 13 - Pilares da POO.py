class A:
    a = 1 # atributo público
    __b = 2 # atributo privado a class A

class B(A):
    __c = 3 # atributo privado a B

    def __init__(self):
        print(self.a)
        print(self.__c)

a = A()
print(a.a)

b = B()
print(b.__b)
print(b.__c)