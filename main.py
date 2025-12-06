IF ELIF ELSE

1 - misol

docs = input("Hujjat topshirganmisiz ? (ha/yoq): ")
interview = input("Suhbatdan otdingizmi ? (ha/yoq): ")
test = input("Testdan o'tdingizmi ? (ha/yoq): ")

if docs == "ha" and interview == "ha" and test == "ha":
    print("Siz ishga qabul qilindingiz!")

elif docs == "yoq":
    print("Avvallo hujattingizni topshiring!")

elif docs == "ha" and interview == "yoq":
    print("Suxbatdan o'tmagansiz!")

elif docs == "ha" and interview == "ha" and test == "yoq":
    print("Test natijalari yetarli emas!")

else:
    print("Jarayon davom etmoqda")

2 - misol

lst = input("Matn kirit: ")

words = lst.split()
secret = ""

for w in words:
    secret += w[0]

print(secret)
