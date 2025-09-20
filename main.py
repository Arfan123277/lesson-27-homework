class Dog:
    species="Dog"
    def __init__(self,name,age):
        self.name=name
        self.age=age
TOMMY=Dog("TOMMY",10)
SIMBHA=Dog("SIMBHA",15)

print("TOMMY is a",Dog.species)
print("SIMBHA is a",Dog.species)

print(TOMMY.name,"is",TOMMY.age,"years old")
print(SIMBHA.name,"is",SIMBHA.age,"years old")