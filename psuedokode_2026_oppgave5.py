count = 0

for h in range(100, 1000):
    t = h
    s = 0

    while h != 0:
        r = h % 10
        s = s * 10 + r
        h = h // 10
    if t == s:
        count += 1
        
print(count)