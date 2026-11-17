#dictionary is a collection of key value pairs . it is unordered and mutable . 
#dic is unordered and mutable and don't allow duplicate keys but allow duplicate values.
# it is defined by using curly braces {} and key value pairs are separated by commas.
#  keys must be unique and immutable (string, number, tuple) and values can be of any data type and can be duplicated.

dic ={
    "name": "Tahreem Sana",
    "Degree" : "bsit",
    "age": 18,
    "is_student": True,
    "marks": 72.3,
    12 : 19
}
print(dic)                
print(dic["name"])        #accessing the value of a key by using the key name

dic["age"] = 19         #for updating the value of a key
print(dic)             

dic["me"] = "tS"        #for adding a new key value pair to the dictionary
print(dic)             
