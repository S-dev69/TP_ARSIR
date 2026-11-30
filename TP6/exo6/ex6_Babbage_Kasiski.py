import os
import sys
from math import gcd
from functools import reduce

base = os.path.dirname(__file__)
sys.path.append(os.path.join(base, "..", "exo4"))
sys.path.append(os.path.join(base, "..", "exo5"))

from vigenere import Vigenere, lettres
from ex5_friedman import friedman_length

# Q1 : sous-mots d'au moins p lettres qui apparaissent plusieurs fois
def repetitions(msg, p=3):
    """Renvoie {sous-mot: [positions]} pour les sous-mots de p lettres répétés."""
    l = lettres(msg)
    pos = {}
    for i in range(len(l) - p + 1):
        pos.setdefault(l[i:i + p], []).append(i)
    return {s: ps for s, ps in pos.items() if len(ps) > 1}


def ecarts_repetitions(chiffre, p=3):
    """Écarts entre occurrences consécutives de chaque répétition."""
    reps = repetitions(chiffre, p)
    return [b - a for ps in reps.values() for a, b in zip(ps, ps[1:])]


# Q2 (version 1) : pgcd de tous les écarts
def longueur_babbage(chiffre, p=3):
    ec = ecarts_repetitions(chiffre, p)
    return reduce(gcd, ec) if ec else None


# Q2 (version 2) : vote, robuste aux faux positifs
def longueur_babbage_tolerant(chiffre, p=3, maxlen=20, seuil=0.7):
    ec = ecarts_repetitions(chiffre, p)
    if not ec:
        return None
    # score(L) = nombre d'écarts multiples de L
    scores = {L: sum(e % L == 0 for e in ec) for L in range(2, maxlen + 1)}
    m = max(scores.values())
    # un multiple de la vraie longueur a toujours un score <= à celui de la vraie
    # longueur : on prend donc le plus grand L presque aussi bien noté que le meilleur
    return max(L for L, s in scores.items() if s >= seuil * m)


# Q3 : tests
if __name__ == "__main__":
    msg = ("LA CIGALE AYANT CHANTE TOUT L ETE SE TROUVA FORT DEPOURVUE QUAND LA BISE FUT VENUE "
           "PAS UN SEUL PETIT MORCEAU DE MOUCHE OU DE VERMISSEAU ELLE ALLA CRIER FAMINE "
           "CHEZ LA FOURMI SA VOISINE LA PRIANT DE LUI PRETER QUELQUE GRAIN POUR SUBSISTER "
           "JUSQU A LA SAISON NOUVELLE JE VOUS PAIERAI DIT ELLE AVANT L AOUT FOI D ANIMAL "
           "INTERET ET PRINCIPAL LA FOURMI N EST PAS PRETEUSE C EST LA SON MOINDRE DEFAUT")

    c = Vigenere("CLE").encode(msg)
    reps = repetitions(c, 4)
    print("Répétitions (p=4) :", reps)
    print("Écarts            :", ecarts_repetitions(c, 4))

    print(f"\n{'Clé':<10}{'vraie L':<9}{'IC':<5}{'pgcd':<7}{'tolérant':<10}{'OK ?'}")
    for k in ["CLE", "SOLEIL", "CRYPTO", "POLYTECH"]:
        cc = Vigenere(k).encode(msg)
        ic = friedman_length(cc)
        pg = longueur_babbage(cc, 4)
        tol = longueur_babbage_tolerant(cc, 4)
        ok = "oui" if tol == len(k) else "non"
        print(f"{k:<10}{len(k):<9}{ic!s:<5}{pg!s:<7}{tol!s:<10}{ok}")