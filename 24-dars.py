# insert -> aytilgan indksga oldiga qoshadi

# extend -> royhatni royhatga qoshadi

# remove -> roy`yhatdan sozni o`chiradi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat.remove("Anor")
# print(royxat)

# pop -> elementni ajratib oladi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# elment = royxat.pop(2)
# print(elment)

# clear -> royhatni tozalaydi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat.clear()
# print(royxat)

# reverse -> royhatni teskariga aylantiradi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat.reverse()
# print(royxat)

# index -> indeks aniqlaydi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# indeks = royxat.index("Uzum")
# print(indeks)

# count -> biror narsani royhatdan sanab beradi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat1 = royxat.count("Uzum")
# print(royxat1)

# copy -> boshqa royhatdan nuxsa oladi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat_2 = royxat.copy()
# print(royxat)

# sort -> royhatni alifbo boyicha tartiblaydi
# royxat = ["Olma", "Anor", "Uzum", "Gilos"]
# royxat.sort()
# print(royxat)

# suv = ["Snickers", "Twix", "Sprite", "Fanta"]
# shrinlik = ["Coca-Cola", "Kit-Kat", "Pepsi", "Alpen-Gold"]
#
# suv.append(shrinlik.pop(2))
# suv.append(shrinlik.pop(0))
# shrinlik.append(suv.pop(0))
# shrinlik.append(suv.pop(0))
# print(suv)
# print(shrinlik)

# royhat = ["Behi", "Anor", "Uzum"]
# royhat_2 = ["Limon", "Tarvuz", "Xurmo"]
#
# royhat.append(royhat_2.pop(0))
# royhat.append(royhat_2.pop(1))
# royhat.append(royhat_2.pop(0))
# royhat.sort()
# royhat_2.clear()
# print(royhat)
# print(royhat_2)

# mevalar = ["Uz12um", "Be20hi", "Gil23los", "Tar11vuz"]
# mevalar_1 = int(mevalar[0][2:4]) + int(mevalar[1][2:4]) + int(mevalar[2][3:5]) + int(mevalar[3][3:5])
# mevalar = [mevalar[0][0:2] + mevalar[0][-2:], mevalar[1][0:2] + mevalar[1][-2:], mevalar[2][0:3] + mevalar[2][-3:], mevalar[3][0:3] + mevalar[3][-3:]]
# mevalar.sort()
# print(mevalar)
# print(mevalar_1)

# royhat = ["Muzu", "Solig", "Zurvat"]
# royhat = [royhat[0][-1::-1].capitalize(), royhat[1][-1::-1].capitalize(), royhat[2][-1::-1].capitalize()]
# royhat.sort()
# print(royhat)