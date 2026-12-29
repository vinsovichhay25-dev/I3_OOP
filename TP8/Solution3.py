class Animal:
    def sound(self):
        print("Animal makes a sound.")


class Dog(Animal):
    def sound(self):
        print("Woof!!!")


class Cat(Animal):
    def sound(self):
        print("Meow!!!")


class Cow(Animal):
    def sound(self):
        print("Mooo!!!")


class Duck(Animal):
    def sound(self):
        print("Wekkkk!!!")


class Lion(Animal):
    def sound(self):
        print("Roarrrrr!!!")



def make_sound(animal):
    animal.sound()


animals = [Dog(), Cat(), Cow(), Duck(), Lion()]

for animal in animals:
    make_sound(animal)
