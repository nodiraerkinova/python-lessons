# Amaliyot
# 1. 
dictionary = {
    'integer': 'Butun son',
    'if': 'shartlarni bajarish operatori',
    'float': 'onlik son',
    'for': 'Takrorlanish operatori',
    'boolean': 'mantiqiy qiymat'
}
for key, value in sorted(dictionary.items()):
    print(f"{key.title()} - {value}")

# 2
davlatlar = {
    "o'zbekiston": "toshkent",
    "rossiya": "moskva",
    'italiya': 'rim',
    "fransiya": 'parij',
    'germaniya': 'berlin'
}
print("Davlatlar")
for davlat in sorted(davlatlar.keys()):
    print(davlat.title())
print("\nPoytaxtlar")
for poytaxt in sorted(davlatlar.values()):  
    print(poytaxt.title())

# 3 

# 1 - usul
kalit = input("Qaysi davlatning poytaxtini bilishni istaysiz? ")
if kalit in davlatlar:
    print(f"{kalit.title()}ning poytaxti {davlatlar[kalit].title()}")
else:
    print("Kechirasiz, bizda bu davlat haqida ma'lumot yo'q")

# 2 - usul
if davlatlar.get(kalit) == None:
    print("Kechirasiz, bizda bu davlat haqida ma'lumot yo'q")
else:
    print(f"{kalit.title()}ning poytaxti {davlatlar[kalit].title()}")
