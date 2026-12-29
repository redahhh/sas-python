Prixcompteur=float(input("entre le prix de compteur"))
Heure=int(input("entre l haure de demerage de course"))
if Prixcompteur < 0:
    print("erreur")
elif Heure < 0 or Heure > 23:
        print("erreur")
if Heure >=20 or Heure <6:
        PrixPayer=Prixcompteur*1.5
        print(f"le prix a payer est:{PrixPayer:.2f}")
elif Heure >=6 and Heure <20:
        PrixPayer=Prixcompteur
        print(f"le prix a payer est:{PrixPayer:.2f}")
else:
        print("erreur")