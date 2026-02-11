class Person:
    def __init__(self,name):
        self.name = name
    def talk(self):
        print(f"Hello  I am {self.name}")

john=Person("Bani kaur")
print(john.name)
john.talk()

bob=Person("Bob smith")
bob.talk()

