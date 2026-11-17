dic ={
    "name": "Amna",
    "Degree" : "bsit",
    "age": 18,
    "is_student": True,
    "marks": 72.3,
    12 : 19
}
#dictionary methods
print(dic.keys())       
print(list(dic.keys()))   
print(len(list(dic.keys())))  #6

#dictonary values
print(dic.values())     
print(list(dic.values())) 
print(len(list(dic.values()))) #6

#dictionary items
print(dic.items())       
print(list(dic.items())) 

pairs = list(dic.items())
print(pairs[0])  
print(pairs[0][0]) 
print(pairs[0][1])  

#dictionary get method # return the value of the specified key if the key is in the dictionary, else return None or a default value if provided.
print(dic.get("name")) 
#it does not return an error if the key is not found in the dictionary, it returns None or a default value if provided.

#Update method # it updates the dictionary with the key value pairs from another dictionary or from an iterable of key value pairs.
print(dic) 
#agr purani key den gy to usi ki value update ho jayegi aur agr nayi key den gy to wo nayi key value pair add ho jayegi dictionary me.

