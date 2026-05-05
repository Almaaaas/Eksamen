h = input("Skriv: ")
t = h
s = 0
r = 0

while h != 0:
    r = h % 10
    s = s * 10 + r
    h = h // 10

if t == s:
    print(True)
else:
    print(False)