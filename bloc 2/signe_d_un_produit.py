n1=float(input("donnez moi le premier nombre"))
n2=float(input("donnez moi le deuxieme nombre"))
if n1>0 and n2>0:
    print(f"positif")
elif n1<0 and n2<0:
    print(f" positif")
elif n1==0 or n2==0:
    print(f" nul")
else:
    print(f"négatif")
