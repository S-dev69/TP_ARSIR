from string import ascii_uppercase as ALPHA

#frequence s des lettres en français (en %)
FREQ_FR = [8.15, 0.97, 3.15, 3.73, 17.39, 1.12, 0.97, 0.85, 7.31, 0.45,
           0.02, 5.69, 2.87, 7.12, 5.28, 2.80, 1.21, 6.64, 8.14, 7.22,
           6.38, 1.64, 0.03, 0.41, 0.28, 0.15]  


def dechiffrer(texte, cle):
    res = ""
    for c in texte.upper():
        if c in ALPHA:
            res += ALPHA[(ALPHA.index(c) - cle) % 26]
        else:
            res += c
    return res


# Q1 
def frequences(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return [100 * lettres.count(l) / n for l in ALPHA]


# Q2
def distance(freq, ref=FREQ_FR):
    return sum(abs(a - b) for a, b in zip(freq, ref))


# Q3
def indice_coincidence(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return sum(lettres.count(l) * (lettres.count(l) - 1) for l in ALPHA) / (n * (n - 1))


# Q4
def attaque_chiffre_seul(chiffre):
    meilleure_cle, meilleure_dist = 0, float("inf")
    for cle in range(26):
        d = distance(frequences(dechiffrer(chiffre, cle)))
        if d < meilleure_dist:
            meilleure_cle, meilleure_dist = cle, d
    return meilleure_cle


# Q5
if __name__ == "__main__":
    msg = "VK MSQKVO KIKXD MRKXDO DYED VODO CO DBYEFK PYBD NOZYEBFEO AEKXN VK LSCO PED FOXEO"
    cle = attaque_chiffre_seul(msg)
    print("Clé trouvée :", cle)
    print(dechiffrer(msg, cle))
    print("Indice de coïncidence :", indice_coincidence(dechiffrer(msg, cle)))