# моё решение
unused_flag = False
def check(text):
    letters = []
    for ch in text:
        if ch.isalpha() or ch.isdigit():
            letters.append(ch.lower())
    left, right = (0, len(letters) - 1)
    while left < right:
        if letters[left] != letters[right]:
            return False
        left += 1
        right -= 1
    return True
print(check(input()))

def extra_check():
    total = 0
    return total

