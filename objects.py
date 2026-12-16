''' OBJECTS
    (1) Object nima? state & method ega property data type
		(2) Iterable objects & Range
		(3) Dictionary
		(4) Error handling system
'''
import array  # package/ modulle ikkovi bitta tushuncha anglatadi
import math  # package
from math import ceil, asin
print("====== What is Object ======")
#  An object has state and method properties.
#  Everthing is object in Python!

print(type('Hello World!'))
print(type(100))
print(type(array))
print(type(True))
print(type(math))


# Paradigma Functional programm and Object orented programm OOP
# OOP 4 concepts > Abstraction, Encapsulation, Inheritence, Polimorphism
result1 = math.ceil(97.8)  # Call
print("result1:", result1)


result2 = ceil(99.6)
print("result2:", result2)


print("===== Error handling system =====")
car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print('passed here')
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print('General Error:', err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")

# try:
#     print('passed here')
#     a = car_dict.speed
#     result = car_dict["origin"]
#     print("result:", result)
# except KeyError as err:
#     print("No origin state property found:", err)
# except AttributeError as err:
#     print("No speed found:", err)
# else:
#     print("Executed successfully without errors")
# finally:
#     print("Final closing logic")

# try:
#     print('passed here')
#     result = car_dict["year"]
#     print("result:", result)
# except KeyError as err:
#     print("No origin state property found:", err)
# else:
#     print("Executed successfully without errors")
# finally:
#     print("Final closing logic")
