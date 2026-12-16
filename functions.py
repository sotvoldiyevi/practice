'''FUNCTIONS
  (1) Define vs Call
  (2) Parametir va Argumentlar
  (3) Kyword & Default arguments
  (4) Scope
'''

print("====== (Define) Parametir vs (Call) Argument ======")
# build in function > print() type()
# Function - reusable block of code
# Instead of block {} in Java, Python uses indentation!

# Define - parametir


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# Call
result1 = greet('Robin')
print("result1:", result1)

result2 = greeting('Kevin')
print("result2:", result2)

print("===== Kyword & Default Arguments =====")


def give_greeting(name, age=22):
    print("give_greeting is executed")
    return f"Hi {name}, you are {age} years old!"


# Call
result3 = give_greeting('Alex')
print("result3:", result3)

result4 = give_greeting(name="Mrtin", age=25)
print("result4:", result4)

print("===== Scope =====")
b = 200  # 3

# Define


def calculate(a):  # 2
    c = a * b  # 1
    print(f"the c value {c}")


# Call
calculate(5)
