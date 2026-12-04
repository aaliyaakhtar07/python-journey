#Create a class "programmer" for storing information of few programmers working at Microsoft
class Programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pin):
        self.name = name 
        self.salary = salary
        self.pin = pin

p = Programmer("Harry", 500000, 1234)
print(p.name, p. salary, p.pin)
r = Programmer("Rohan", 600000, 5678)
print(r.name, r.salary, r.pin)