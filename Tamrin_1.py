import re
import getpass


while True:
    username = input("Please enter your username:")
    if username :
        break
    print("⚠️ Username cannot be empty. Please try again.")
while True:
    password = getpass.getpass("Please enter your password: ").strip()
    if password:
        break
    print("⚠️ Password cannot be empty. Please try again.")
# for new line
print()

special_words = set("@$!")
print("✅ Filter checks:")
n = 8
# strengths of password
strengths = []
#-----------------------1--------------------------
if len(password) < 8 :
    n = n-1
    print("❌ Password is shorter than 8 characters.")

else : 
    print ("✅ Password length is sufficient.")
    strengths.append("✅ more than 8 character ")
#--------------------2------------------------------
if re.search(r"[A-Za-z]" , password):
    print("✅ Contains at least one English letter.")
else :
    print("❌ Password does not contain any English letters.")
    n = n-1
#--------------------3-------------------------------
count = sum(1 for ch in password if ch in special_words)
if count>=1:
    print("✅ Contains at least one special character.")
    strengths.append("✅has specialwords ")
else:
    print("❌ Password does not contain any uppercase letters.")
    n = n-1 
#----------------------4---------------------------
if any( c.isupper()for c in password):
    print("✅ Contains at least one uppercase letter.")
    strengths.append("✅has uppercase letter ")

else: 
    print("❌ Password does not contain any uppercase letters.")
    n = n-1
#-----------------------5-----------------------------
if password == username :
    print("❌ Password is  identical to the username")
    n = n-1
else:
    print("✅ Password is not identical to the username.")
    strengths.append("✅the password and username are not same and thats good ")

#------------------------6------------------------------
if password == username.swapcase():
    n= n-1
    print("❌ is the swapcase version of the username.")
else:
    print("✅ Not the swapcase version of the username.")
    strengths.append("✅Not the swapcase version of the username")


#---------------------------7---------------------------
#  این قسمت کمک گرفته شده از هوش مصنوعی
user = username.lower()
pwd = password.lower()

reverse_map = {
    '@': 'a',
    '$': 's',
    '!': 'i',
    '0': 'o'
}

converted = ""
reasons = []

for ch in pwd:
    if ch in reverse_map:
        converted += reverse_map[ch]
        reasons.append(f"{reverse_map[ch]} → {ch}")
    else:
        converted += ch
if user in converted and reasons:
    print(f"❌ Is a special-character version of the username ({', '.join(reasons)})")
    n = n - 1
else:
    print("✅ Not a special-character version of the username.")
    strengths.append("✅ Not a special-character version of the username.")
    


#----------------------------------------8-------------------------

list_repeat =["123456", "12345678", "12345", "111111", "123456789", "qwerty", "asdfgh", "zxcvbnm", "password", "admin", "P@s$w0rd"]


if password in list_repeat:
        print("❌ Password is one of the most common passwords.")
        n = n-1

else :
    print("✅ Not a common password.")
    strengths.append("✅Not a common password.")
#-----------------------------------------------------------------

print()


print(f"🔐 Final Score: {n} out of 8")

if n == 8 :
    print("🔒 Security Level: Strong")
    print("🎉 Congratulations! Your password is highly secure and passed all security checks.")
elif n<8 and n>5 :
    print("🔒 Security Level: Medium")
    print("📌 Tip: Your password is fairly secure, but try to avoid using patterns based on your sername.")
else:
    print("🔒 Security Level: Very Weak")
    print("📌 Tip: Your password is too simple and easy to guess. Use a mix of letters, numbers, and symbols.")

print(f"your pasword  sternghts is : {strengths}")