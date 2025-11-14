def pgcd(a, b):
    """
    Calcule le PGCD de a et b en utilisant l'algorithme d'Euclide.
    :param a: Premier entier
    :param b: Deuxième entier
    :return: PGCD de a et b
    """
    a = abs(a)  # Assurer que a est positif
    b = abs(b)  # Assurer que b est positif
    while b != 0:
        a, b = b, a % b
    return a

def euclide_etendu(a, b):
    """
    Algorithme d'Euclide étendu pour trouver d, x0, y0 tels que a*x0 + b*y0 = d.
    :param a: Premier entier
    :param b: Deuxième entier
    :return: Tuple (d, x0, y0)
    """
    if a == 0:
        return b, 0, 1
    else:
        d, x1, y1 = euclide_etendu(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return d, x, y

# Interaction avec l'utilisateur
print("Solveur d'équations diophantiennes linéaires")
a = int(input("Entrez la valeur de a : "))
b = int(input("Entrez la valeur de b : "))
c = int(input("Entrez la valeur de c : "))

# Étape 1 : Calcul du PGCD
d = pgcd(a, b)

print(f"PGCD(a, b) = d = {d}")

# Étape 3 : Vérification d'existence
if c % d != 0:
    print("Pas de solution entière.")
else:
    print("Il existe des solutions entières.")
    
    # Étape 2 : Solution particulière
    d_ext, x0, y0 = euclide_etendu(a, b)
    # Normaliser le signe de d si nécessaire (euclide_etendu retourne d positif)
    if d_ext != d:
        # Cela ne devrait pas arriver avec abs, mais pour sécurité
        x0 = -x0
        y0 = -y0
        d_ext = -d_ext
    
    xp = x0 * (c // d)
    yp = y0 * (c // d)
    
    # Étape 4 : Forme générale
    alpha = b // d
    beta = - (a // d)
    
    print(f"Solution particulière (xp, yp) = ({xp}, {yp})")
    print(f"Solution générale : (x, y) = ({xp} + {alpha}k, {yp} + {beta}k), pour k ∈ ℤ")
    print(f"où d = {d}")