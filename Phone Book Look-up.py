#Lists
_list = {}

loop_val = 1
while loop_val <= 3:
    _name=input("Enter a name: ")
    _phone=input("Enter a phone number: ")
    _phone=int(_phone)
    _list[_name] = _phone
    loop_val += 1
print(_list)


_name = input("Enter a name to look up: ")
print(f"{_name}'s number is {_list[_name]}")

_phone = int(input("Enter in a phone number to look up: "))
for name, phone in _list.items():
    if phone == _phone:
        print(f"That is {name}'s phone number.")
        break

