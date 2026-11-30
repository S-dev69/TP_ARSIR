from random import randint, choice
from string import ascii_uppercase as ALPHA

A = ord('A')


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


# ---------- Q2 : les 3 attaques ----------
def chosen_cipher(vig, n=200):
    """Texte chiffré choisi : on peut déchiffrer, on envoie AAAA..."""
    res = vig.decode("A" * n)  # donne (-clé) répétée
    shifts = [(-(ord(c) - A)) % 26 for c in res]
    key = _vers_cle(_periode(shifts))
    print(key)
    return key


def chosen_plain(vig, n=200):
    """Texte clair choisi : on peut chiffrer, on envoie AAAA..."""
    res = vig.encode("A" * n)  # donne la clé répétée
    shifts = [ord(c) - A for c in res]
    key = _vers_cle(_periode(shifts))
    print(key)
    return key


def known_plain(plain, cipher):
    """Texte clair connu : le clair doit être au moins aussi long que la clé."""
    p, c = lettres(plain), lettres(cipher)
    shifts = [(ord(y) - ord(x)) % 26 for x, y in zip(p, c)]
    key = _vers_cle(_periode(shifts))
    print(key)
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
    print("Chiffré      :", c[:50], "...")

    print("\n--- Attaques ---")
    print("Texte chiffré choisi ->", end=" ")
    chosen_cipher(v)
    print("Texte clair choisi   ->", end=" ")
    chosen_plain(v)
    print("Texte clair connu    ->", end=" ")
    known_plain(msg, c)