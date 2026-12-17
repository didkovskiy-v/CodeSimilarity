word = input().lower().replace(' ', '')
ok = True
i = 0
while i < len(word) // 2:
    if word[i] != word[-1 - i]:
        ok = False
        break
    i += 1
print('yes' if ok else 'no')
