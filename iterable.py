print("====== Iterable objects & Range ======")
# Iterable object > string dict tuple list range map filter

range_object = range(3)  # [0, dan  3 gacha lekin 3 ni olmaydi]
print("range_object:", range_object)

for letter in "OGAYNI":
    print(f"the letter: {letter}")

for ele in range_object:
    print(f"the element: {ele}")


print("====== Dictionary ======")
# Dictionary is JSon object!

person = {"name": "Justin", "age": 25, "single": True}
person_obj = dict(name="Justin", age=26, single=True)
print(f"the person {person}")
print(f"the person_obj {person_obj}")

# name2 = person_obj ["hobby"]
# print("name2:", name) bu holatda  logda error chiqadi va none chiqmaydi

# method: get() bu object ichida mavjud bolmagan value olib beradi

name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance:", 0)
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")


del person_obj["single"]
for key in person_obj:
    print(f"the key: {key} > value {person_obj.get(key)}")
