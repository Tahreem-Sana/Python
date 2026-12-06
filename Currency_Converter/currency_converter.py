with open('C:\\Users\\Admin\\Documents\\GitHub\\Python\\Currency_Converter\\currency.txt', "r") as f:
    lines = f.readlines()

CurrencyDic ={}

for line in lines:
    parsed = line.split("\t")
    CurrencyDic[parsed[0]] = parsed[1]

amount =int(input("Enter the amount of PKR which u want to convert:\n"))
print("Enter the currency which u convert the amount from these possible:Avaliable options:\n")
[print(item) for item in CurrencyDic.keys()]
currency = input("please Enter one of these values:")
print(f"the {amount} PKR is equal to {amount * float(CurrencyDic[currency])} {currency}")
