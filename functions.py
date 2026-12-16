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
