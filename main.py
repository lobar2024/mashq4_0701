# 8. UNLI HARFLAR SANAQI
text = input("Matn kiriting: ")    # matn kiritish
vowels = "aeiouAEIOU"              # unli harflar
count = 0                          # hisoblagich

for c in text:                     # har bir belgini tekshirish
    if c in vowels:                # agar unli bo‘lsa
        count += 1                 # sanash

print(count)                       # natijani chiqarish
