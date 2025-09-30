def start_end(func):
    def wrapper(*args,**kwargs):
        print("Starting")
        result=func(*args,**kwargs)
        print("Ending")
        return result
    return wrapper

@start_end
def say_hello(name):
    print(f"Hello, {name}!")
say_hello("Mahesh")
print("-" * 30)

#Function call counter decorator
def call_counter(func):
    count=0
    def wrapper(*args,**kwargs):
        nonlocal count
        count+=1
        print(f"{func.__name__} has been called {count} times")
        return func(*args,**kwargs)
    return wrapper
@call_counter
def greet(name,additional_greeting="Good Morning",message="Have a nice day"):
    print(f"{additional_greeting}, {name},{message}!")

greet("Mahesh")
greet("Santosh")  
print("-" * 30)      

#admin-only decorator
def require_admin(func):
    def wrapprer(user,*args,**kwargs):
        if user!='admin':
            return "Access denied - Admins only"
        return func(user,*args,**kwargs)
    return wrapprer

@require_admin
def delete_database(user):
    return f"Database deleted!  by {user}"  
print(delete_database("guest"))  # Access denied - Admins only
print(delete_database("admin"))  # Database deleted! by admin   
print("-" * 30)

#retry on failure decorator
import random
from urllib import request
def retry(max_attempts):
    def decorator(func):
        def wrapper():
            attempts=0
            while attempts<max_attempts:
                try:
                    return func()
                except Exception as e:
                    attempts+=1
                    print(f"Attempt {attempts} failed: {e}")
            return "All attempts failed"
        return wrapper
    return decorator
@retry(3)
def unstable_function():
    if random.random()<0.7:
        raise ValueError("Random failure!")
    return "Success!"
print(unstable_function())
print("-" * 30)
