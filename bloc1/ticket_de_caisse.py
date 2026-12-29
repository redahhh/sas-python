article=str(input("qulle votre article?"))
prix=float(input("handle me the price"))
quantite=int(input("handle me the quantite"))
print(f"({quantite} x {article})")
total=prix*quantite
itemremise=float(input("handle me the remise en %"))
remise=itemremise*total/100
Apayer=total-remise


