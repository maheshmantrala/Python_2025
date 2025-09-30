# ------------------------------
# Closure Mastery Drill — Solutions
# ------------------------------

# ------------------------------
# Level 1: Basic Understanding
# ------------------------------

# 1️⃣ Simple Closure — Add fixed number
def add_fixed(x):
    def inner(y):
        return x + y
    return inner

add_10 = add_fixed(10)
print("Add 10 + 5 =", add_10(5))  # 15

# 2️⃣ Closure with Multiple Calls (remembers last result)
def running_total():
    total = 0
    def add_to_total(x):
        nonlocal total
        total += x
        return total
    return add_to_total

rt = running_total()
print("Running total 5:", rt(5))   # 5
print("Running total 10:", rt(10)) # 15

# ------------------------------
# Level 2: Encapsulation / Private Data
# ------------------------------

# 3️⃣ Counter Closure
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

c = make_counter()
print("Counter:", c())  # 1
print("Counter:", c())  # 2

# 4️⃣ Bank Account Closure
def bank_account(initial_balance=0):
    balance = initial_balance
    def account(action, amount=0):
        nonlocal balance
        if action == "deposit":
            balance += amount
            return balance
        elif action == "withdraw":
            if amount <= balance:
                balance -= amount
                return balance
            else:
                return "Insufficient balance"
        else:
            return "Invalid action"
    return account

acc = bank_account(1000)
print("Deposit 500:", acc("deposit", 500))      # 1500
print("Withdraw 200:", acc("withdraw", 200))    # 1300
print("Withdraw 2000:", acc("withdraw", 2000))  # Insufficient balance

# ------------------------------
# Level 3: Dynamic Function Generation
# ------------------------------

# 5️⃣ Power Function Generator
def power(n):
    def calculate(x):
        return x ** n
    return calculate

square = power(2)
cube = power(3)
print("Square 5:", square(5))  # 25
print("Cube 2:", cube(2))      # 8

# 6️⃣ Multiplier Closure
def multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = multiplier(2)
triple = multiplier(3)
print("Double 7:", double(7))  # 14
print("Triple 4:", triple(4))  # 12

# ------------------------------
# Level 4: Advanced Use Cases
# ------------------------------

# 7️⃣ Memoization (Fibonacci)
def memo_fib():
    cache = {}
    def fib(n):
        if n in cache:
            return cache[n]
        if n <= 1:
            result = n
        else:
            result = fib(n-1) + fib(n-2)
        cache[n] = result
        return result
    return fib

fib = memo_fib()
print("Fib(10):", fib(10))  # 55

# 8️⃣ Greeting Generator
def greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet

hello = greeter("Hello")
hi = greeter("Hi")
print(hello("Mahesh"))  # Hello, Mahesh!
print(hi("Alice"))      # Hi, Alice!

# ------------------------------
# Level 5: Real-World Pythonic Closures
# ------------------------------

# 9️⃣ Logging Decorator
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

add(5, 10)

#  🔟 Rate Limiter Closure
def rate_limiter(max_calls):
    calls = 0
    def wrapper():
        nonlocal calls
        if calls < max_calls:
            calls += 1
            return "Function executed"
        else:
            return "Rate limit reached"
    return wrapper

limited_func = rate_limiter(3)
print(limited_func())  # Function executed
print(limited_func())  # Function executed
print(limited_func())  # Function executed
print(limited_func())  # Rate limit reached
