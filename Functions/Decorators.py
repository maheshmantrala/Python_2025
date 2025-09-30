def wrapper(func):
    def inner():
        print("Before function run")
        func()
        print("After function run")
    return inner
@wrapper
def say_hello():
    print("Hello!")
say_hello()
print(say_hello.__name__)  # inner
# To preserve metadata
#Timing Decorator (useful in ML training loops)
import time
def timer(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(f"Function {func.__name__} took {end-start:.4f} seconds")
        return result
    return wrapper  

@timer
def compute_square(n):
    return [i*i for i in range(n)]   

print(compute_square(1000000))
#Key Uses in AI & Real Projects
#Logging (track model training steps)
#Timing (measure performance of ML algorithms)
#Authorization (check if user has permission to call a function)
#Caching (store expensive computations like API calls or ML predictions)