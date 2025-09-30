def greet(name):
    return f"Hello, {name}!"

say_hello=greet
print(say_hello("Alice")) 
 # 👉 In Java, methods can’t be stored in variables directly — here you can.

#---------------------------------------------------------------------------------
def introduce(name,role="developer"):
    return f"My name is {name} and I am a {role}."
print(introduce("Bob"))
print(introduce("Bob","designer"))
#👉 You don’t need function overloading like in Java — just use defaults.
#---------------------------------------------------------------------------------
#Variable Arguments (*args, **kwargs)
# *args = multiple positional arguments (tuple)
# **kwargs = multiple keyword arguments (dict)
def order_summary(customer,*items,**details):
    print(f"order for {customer}:")
    for i in items:
        print(f"- {i}")
    print("Details:")
    for k,v in details.items():
        print(f"{k}: {v}")
order_summary("Charlie","pizza","soda",address="123 Main St",priority="high")
#👉 Java needs varargs syntax, but Python makes it super easy.
#---------------------------------------------------------------------------------
#Functions Inside Functions (Closures)
#A closure is a function that remembers the environment in which it was created, even if it is called outside that environment.
#In simple words:
#A function inside another function that remembers the variables of the outer function, even after the outer function has finished executing.
def outer(multiplier):
    def inside(x):
        return x*multiplier
    return inside
double=outer(3)
print(double(5))

#example 2
def make_counter():
    count=0
    def counter():
        nonlocal count
        count+=1
        return count
    return counter
my_counter=make_counter()
print(my_counter())

#example 3
def power(exponent):
    def raise_to(base):
        return base**exponent
    return raise_to
square=power(2)
print(square(45))
cube=power(3)
print(cube(12))