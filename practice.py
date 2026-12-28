class Parent:
 name = "Rahul"

class Child(Parent):
 pass

obj = Child()
print(obj.name)

class Father:
 def skill1(self):
  print("Driving")

class Mother:
 def skill2(self):
  print("Cooking")

class Child(Father, Mother):
 pass

obj = Child()
obj.skill1()
obj.skill2()


class Animal:
    def sound(self):
        print("This animal makes a sound.")


class Dog(Animal):
    def bark(self):
        print("The dog barks: Woof! Woof!")


obj = Dog()
obj.sound()
obj.bark()

num0 = 7
num1 = 5
sum = num0 + num1
diff = num0 - num1
greater = num0 > num1
print("Number of sum is ", sum)
print("Number of difference is ", diff)
print("Number of greater than ", greater)










