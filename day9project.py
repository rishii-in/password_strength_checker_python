print("------- 🔐 Password Strength Analyzer 🔐 -------")
print()
password=input("enter password : ")

length=len(password)>=8
upper=False
lower=False
digit=False
spchar=False

for i in password:
    if i.islower():
        lower=True
    elif i.isupper():
        upper=True
    elif i.isdigit():
        digit=True
    else:
        spchar=True

score=sum([length,upper,lower,digit,spchar])
print()
print("---Analysis Result---")
print()
if score<=2:
    print("Strength : Weak❌ ")
elif score<=4:
    print("Strength : Medium ⚠️")
else:
    print("Strength : Strong 💪")
print()
print("------Suggestions for Improvement 👍------") 
print()
if not upper:
    print("Password should contains uppercase (A-Z)\n")
if not lower:
    print("Password should contains lowercase (a-z)\n")
if not digit:
    print("Password should contain digits (1,2,3,etc...)\n")
if not spchar:
    print("Password should contain special charcters (@, $ , etc.)\n")
if not length:
    print("Password should contain 8 characters\n")
if score == 5:
    print("✅ Your password is strong \n")
