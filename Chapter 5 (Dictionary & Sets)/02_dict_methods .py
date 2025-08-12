Marks =  {
    "harry" : 00,
    "pratham":-20,
    "keshav":50,
    0:"harry"
}
# print(Marks.items())
# print(Marks.keys())
# print(Marks.values())
# Marks.update({"harry":100,"renuka":101}) # this line proves that dictionary is mutable 
# print(Marks)
# print(Marks.get("harry"))
# print(Marks["harry"]) # if key does not exist in the dictionary it will give error
# print(Marks.get("harry1")) if key does not exist in the dictionary it will return none
print(Marks.pop("harry")) # this will remove the key from the dictionary and return the value
