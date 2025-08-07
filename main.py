name = int(input("Son kiriting: "))

if name > 0:
    print("Bu musbat son.")
elif name < 0:
    print("Bu manfiy son.")
else:
    print("Bu 0.")



#ikkinchisi
years = int(input("Yoshingizni kiriting: "))

if years <= 6:
    print("Siz bog'chaga borasiz.")
elif years <= 16:
    print("Siz maktabga borasiz.")
elif years <= 22:
    print("Siz talabasiz.")
else:
    print("Siz ishlayotgan bo'lishingiz mumkin.")



#uchinchisi
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))

if a > b:
    print("1-son katta:", a)
elif b > a:
    print("2-son katta:", b)
else:
    print("Ikkala son teng.")



#tortinchsi
baho = int(input("Baho kiriting (1-5): "))

if baho == 5:
    print("A'lo")
elif baho == 4:
    print("Yaxshi")
elif baho == 3:
    print("Qoniqarli")
elif baho == 2:
    print("Yomon")
elif baho == 1:
    print("Juda yomon")
else:
    print("Noto‘g‘ri baho kiritildi.")



#beshinchisi
login = input("Login kiriting: ")
parol = input("Parol kiriting: ")

if login == "admin" and parol == "1234":
    print("Xush kelibsiz!")
else:
    print("Login yoki parol noto‘g‘ri.")