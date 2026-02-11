customer={
    "name":"john doe",
    "age":20,
    "is_verified":True
}
print(customer.get("birthdate","jan 1 1967"))
phone=input("Phone:")
digits_mapping={
    "1":"one",
    "2":"two",
    "3":"three",
    "4":"four",
}
output=""
for ch in phone:
    output +=digits_mapping.get(ch,"!")+" "
print(output)