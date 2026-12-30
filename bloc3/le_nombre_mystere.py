SecretN=37
count=0
while True:
    N=int(input("Entrez un nombre entre 1 et 100: "))
    count += 1
    if N<1 or N>100:
        print("Erreur: le nombre doit être entre 1 et 100.")
        continue
    if N>SecretN:
        print("trop grand")
    elif N<SecretN:
        print("trop petit")
    else:
        print("Bravo!  trouvé en", count, "essais.")
        break

    
        
      
