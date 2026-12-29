note=float(input("entre votre note"))
if note <0 or note >20:
    print("invalide")
elif note >=0 and note <10:
    print("non admis")
elif note >=10 and note <12:
    print("passable")

elif note >=12 and note <14:
    print("assez bien")
elif note >=14 and note <16:
    print("bien")
else:
    print("très bien")