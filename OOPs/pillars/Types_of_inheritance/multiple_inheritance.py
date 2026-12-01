class A:
    varA = "welcone to class A"

class B:
    varB = "welcone to class B"

class C(A, B):
    varC = "welcone to class C"

c1 = C()
print(c1.varA)
print(c1.varB)
print(c1.varC)

#ye multiple inheritance ka example hai jisme class C ne class A aur class B dono 
#ko inherit kiya hai. Iska matlab hai ki class C ke objects ke paas class A aur class B ke 
#attributes aur methods dono available honge.
