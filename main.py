# 1) Jumladan maxfiy kod
sentence = input("Jumla kiriting: ")
words = sentence.split()
secret = ""

for w in words:
    secret += w[0]

print("Maxfiy kod:", secret)

# 2) Harflarni tartib bilan chiqarish
text = input("So'z kiriting: ")

for i in range(len(text)):
    print(f"{i+1} - {text[i]}")

# 3) Ismni maskalash
name = input("Ism kiriting: ")

if len(name) <= 2:
    print(name)
else:
    middle = "X" * (len(name) - 2)
    print(name[0] + middle + name[-1])
