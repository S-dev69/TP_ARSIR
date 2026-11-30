from random import randint, choice
from string import ascii_uppercase as ALPHA

A = ord('A')

FREQ_FR = [8.15, 0.97, 3.15, 3.73, 17.39, 1.12, 0.97, 0.85, 7.31, 0.45,
           0.02, 5.69, 2.87, 7.12, 5.28, 2.80, 1.21, 6.64, 8.14, 7.22,
           6.38, 1.64, 0.03, 0.41, 0.28, 0.15]


# ---------- Q1 : la classe ----------
class Vigenere:
    def __init__(self, key=None):
        if key is None:
            key = "".join(choice(ALPHA) for _ in range(randint(2, 8)))
        self.key = key.upper()

    def _shift(self, text, sign):
        out, i = "", 0
        for c in text:
            if 'A' <= c <= 'Z':
                k = ord(self.key[i % len(self.key)]) - A
                out += chr((ord(c) - A + sign * k) % 26 + A)
                i += 1  # la clé n'avance que sur les lettres
            else:
                out += c
        return out

    def encode(self, plain):
        return self._shift(plain, 1)

    def decode(self, cipher):
        return self._shift(cipher, -1)

    encrypt = encode
    decrypt = decode


# ---------- outils ----------
def lettres(texte):
    return "".join(c for c in texte.upper() if c in ALPHA)


def _periode(shifts):
    """Plus petite période de la liste de décalages."""

    for p in range(1, len(shifts) + 1):
        if all(shifts[i] == shifts[i % p] for i in range(len(shifts))):
            return shifts[:p]


def _vers_cle(shifts):
    return "".join(ALPHA[s] for s in shifts)


# ---------- Q2 : attaques avec accès à la clé (via l'objet) ----------
def chosen_cipher(vig, n=200):
    """Texte chiffré choisi : on a le droit de déchiffrer."""

    res = vig.decode("A" * n)  # donne (-clé) répétée
    shifts = [(-(ord(c) - A)) % 26 for c in res]
    key = _vers_cle(_periode(shifts))
    print("la clé est :", key)
    return key


def chosen_plain(vig, n=200):
    """Texte clair choisi : on a le droit de chiffrer."""
    res = vig.encode("A" * n)  # donne la clé répétée
    shifts = [ord(c) - A for c in res]
    key = _vers_cle(_periode(shifts))
    print("la clé est :", key)
    return key


def known_plain(plain, cipher):
    """Texte clair connu : il faut un clair au moins aussi long que la clé."""
    p, c = lettres(plain), lettres(cipher)
    shifts = [(ord(y) - ord(x)) % 26 for x, y in zip(p, c)]
    key = _vers_cle(_periode(shifts))
    print("la clé est :", key)
    return key


# ---------- Q2 : texte chiffré seul ----------
def frequences(msg):
    l = lettres(msg)
    n = len(l)
    return [100 * l.count(x) / n for x in ALPHA] if n else [0] * 26


def distance(freq, ref=FREQ_FR):
    return sum(abs(a - b) for a, b in zip(freq, ref))


def indice_coincidence(msg):
    l = lettres(msg)
    n = len(l)
    if n < 2:
        return 0
    return sum(l.count(x) * (l.count(x) - 1) for x in ALPHA) / (n * (n - 1))


# Attaque 1 : indice de coïncidence -> longueur de la clé
def longueur_ic(chiffre, maxlen=20, seuil=0.06):
    l = lettres(chiffre)
    meilleure, meilleur_ic = 1, 0
    for L in range(1, maxlen + 1):
        cols = [l[i::L] for i in range(L)]
        moy = sum(indice_coincidence(c) for c in cols) / L
        if moy > seuil:  # le français vaut ~0.074, l'aléatoire ~0.038
            return L
        if moy > meilleur_ic:
            meilleure, meilleur_ic = L, moy
    return meilleure


# Attaque 2 : Kasiski -> longueur de la clé
def longueur_kasiski(chiffre, maxlen=20, taille=3):
    l = lettres(chiffre)
    vus, distances = {}, []
    for i in range(len(l) - taille + 1):
        seq = l[i:i + taille]
        if seq in vus:
            distances.append(i - vus[seq])
        vus[seq] = i  # on garde la dernière occurrence
    if not distances:
        return None
    scores = {L: sum(d % L == 0 for d in distances) for L in range(2, maxlen + 1)}
    m = max(scores.values())
    # le plus grand L presque aussi fréquent que le meilleur (évite de rester sur les diviseurs)
    return max(L for L, s in scores.items() if s >= 0.7 * m)


# Une fois la longueur connue : chaque colonne est un César (exo 2)
def _cesar_dec(texte, k):
    return "".join(ALPHA[(ALPHA.index(c) - k) % 26] for c in texte)


def cle_colonne(col):
    return min(range(26), key=lambda k: distance(frequences(_cesar_dec(col, k))))


def attaque_chiffre_seul(chiffre, methode="ic"):
    L = longueur_ic(chiffre) if methode == "ic" else longueur_kasiski(chiffre)
    l = lettres(chiffre)
    key = "".join(ALPHA[cle_colonne(l[i::L])] for i in range(L))
    print("longueur :", L, "| clé :", key)
    return key


if __name__ == "__main__":
    msg = ("LA CIGALE AYANT CHANTE TOUT L ETE SE TROUVA FORT DEPOURVUE QUAND LA BISE FUT VENUE "
           "PAS UN SEUL PETIT MORCEAU DE MOUCHE OU DE VERMISSEAU ELLE ALLA CRIER FAMINE "
           "CHEZ LA FOURMI SA VOISINE LA PRIANT DE LUI PRETER QUELQUE GRAIN POUR SUBSISTER "
           "JUSQU A LA SAISON NOUVELLE JE VOUS PAIERAI DIT ELLE AVANT L AOUT FOI D ANIMAL "
           "INTERET ET PRINCIPAL LA FOURMI N EST PAS PRETEUSE C EST LA SON MOINDRE DEFAUT")
    v = Vigenere("CLE")
    c = v.encode(msg)
    assert v.decode(c) == msg

    print("Clé utilisée :", v.key)
    # print("Chiffré      :", c[:50], "...")
    print("Chiffré      :", c)

    print("\n--- Attaques avec accès à l'objet ---")
    print("Texte chiffré choisi ->", end=" ")
    chosen_cipher(v)
    print("Texte clair choisi   ->", end=" ")
    chosen_plain(v)
    print("Texte clair connu    ->", end=" ")
    known_plain(msg, c)

    print("\n--- Texte chiffré seul ---")
    print("IC du clair   :", round(indice_coincidence(msg), 3))
    print("IC du chiffré :", round(indice_coincidence(c), 3))
    print("Méthode IC      ->", end=" ")
    attaque_chiffre_seul(c, "ic")
    print("Méthode Kasiski ->", end=" ")
    attaque_chiffre_seul(c, "kasiski")