def square(*n):
    for i in n:
        return i * i
print(square(5))  # 25
print(square(2, 3, 4))  # 4
print(square(10, 20, 30))  # 100    
# Using map to apply square function to a list
numbers = [1, 2, 3, 4, 5]       
squared_numbers = list(map(square, numbers))
print(squared_numbers)  # [1, 4, 9, 16, 25]
