#string function

str = "tahreem sana"
print(str.endswith("sana"))       #True
print(str.startswith("tahreem"))       #True

str2 = "husnain"
print(str2.capitalize())    #Husnain #capitalize first letter of string
print(str2)                 #husnain #original string is not changed because string is immutable (agr krna chah rahy hain to str2 ko kisi or k = rakh do

str3 = "I im learning python language"
print(str3.replace("e","a"))            #replace the value in string (e ko a kr do)
print(str3)   

str4="My name is Tahreem"
print(str4.replace("Tahreem","Sana"))    #My name is Sana #replace the value in string (Tahreem ko Sana kr do)
print(str4)                             #My name is Tahreem #original string is not changed because string is immutable (agr krna chah rahy hain to str4

str5 = "i live in faisalabad"
print(str5.find("live"))       #2  #find the index of first occurrence of live
print(str5.find("a"))          #11

str6="agri live in faisalabad"
print(str6.count("a"))      #5

