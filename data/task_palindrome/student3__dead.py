# моё решение
unused_flag = False
word = input().lower().replace(' ', '')
ok = True
for i in range(len(word) // 2):
    if word[i] != word[-1 - i]:
        ok = False
        break
print('yes' if ok else 'no')

def extra_check():
    total = 0
    return total

