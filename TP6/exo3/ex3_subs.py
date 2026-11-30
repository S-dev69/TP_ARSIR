from random import shuffle
from string import ascii_uppercase as ALPHA

# de l'exo 2
FREQ_FR = [8.15, 0.97, 3.15, 3.73, 17.39, 1.12, 0.97, 0.85, 7.31, 0.45,
           0.02, 5.69, 2.87, 7.12, 5.28, 2.80, 1.21, 6.64, 8.14, 7.22,
           6.38, 1.64, 0.03, 0.41, 0.28, 0.15]


def frequences(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return [100 * lettres.count(l) / n for l in ALPHA]


def indice_coincidence(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return sum(lettres.count(l) * (lettres.count(l) - 1) for l in ALPHA) / (n * (n - 1))


# Q1
class Subs:
    def __init__(self, key=None):
        if key is None:
            lettres = list(ALPHA)
            shuffle(lettres)
            key = dict(zip(ALPHA, lettres))
        self.key = {l: key.get(l, l) for l in ALPHA}
        self.key_inv = {v: k for k, v in self.key.items()}

    def _traduire(self, text, table):
        return "".join(table.get(c, c) for c in text.upper())

    def encode(self, plain):
        return self._traduire(plain, self.key)

    def decode(self, cipher):
        return self._traduire(cipher, self.key_inv)

    # alias pour le test du notebook
    encrypt = encode
    decrypt = decode


# Q2
def chosen_cipher(subs):
    assert isinstance(subs, Subs)
    res = subs.decode(ALPHA)
    key = {res[i]: ALPHA[i] for i in range(26)}
    print("la clé de chiffrement est : {}".format(key))
    return key


def chosen_plain(subs):
    assert isinstance(subs, Subs)
    res = subs.encode(ALPHA)
    key = {ALPHA[i]: res[i] for i in range(26)}
    print("la clé de chiffrement est : {}".format(key))
    return key


def known_plain(plain, cipher):
    key = {}
    for p, c in zip(plain.upper(), cipher.upper()):
        if p in ALPHA:
            key[p] = c
    libres = [c for c in ALPHA if c not in key.values()]
    for p in ALPHA:
        if p not in key:
            key[p] = libres.pop(0)
    print("la clé de chiffrement est : {}".format(key))
    return key


# Q3
def cipher_only(cipher):
    freq_c = frequences(cipher)
    tri_c = sorted(ALPHA, key=lambda l: freq_c[ALPHA.index(l)], reverse=True)
    tri_fr = sorted(ALPHA, key=lambda l: FREQ_FR[ALPHA.index(l)], reverse=True)
    key = {tri_fr[i]: tri_c[i] for i in range(26)}
    plain = Subs(key).decode(cipher)
    return plain, key, indice_coincidence(cipher)


def lettres_justes(a, b):
    paires = [(x, y) for x, y in zip(a, b) if x in ALPHA]
    return 100 * sum(x == y for x, y in paires) / len(paires)


if __name__ == "__main__":
    subs = Subs({'A': 'R', 'B': 'Y', 'C': 'B', 'D': 'Z', 'E': 'W', 'F': 'S', 'G': 'U', 'H': 'D', 'I': 'F', 'J': 'I', 'K': 'H', 'L': 'T', 'M': 'N', 'N': 'L', 'O': 'A', 'P': 'E', 'Q': 'K', 'R': 'G', 'S': 'C', 'T': 'P', 'U': 'Q', 'V': 'X', 'W': 'O', 'X': 'V', 'Y': 'M', 'Z': 'J'})
    print(subs.encrypt("LA CIGALE AYANT CHANTE TOUT LETE SE TROUVA FORT DEPOURVUE QUAND LA BISE FUT VENUE"))
    print(subs.decrypt("TR BFURTW RMRLP BDRLPW PAQP TWPW CW PGAQXR SAGP ZWEAQGXQW KQRLZ TR YFCW SQP XWLQW"))

    s = Subs()
    assert chosen_cipher(s) == s.key
    assert chosen_plain(s) == s.key
    msg = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    assert known_plain(msg, s.encode(msg)) == s.key

    court = "LA CIGALE AYANT CHANTE TOUT LETE SE TROUVA FORT DEPOURVUE QUAND LA BISE FUT VENUE"
    long = ("MAITRE CORBEAU SUR UN ARBRE PERCHE TENAIT EN SON BEC UN FROMAGE "
            "MAITRE RENARD PAR LODEUR ALLECHE LUI TINT A PEU PRES CE LANGAGE "
            "HE BONJOUR MONSIEUR DU CORBEAU QUE VOUS ETES JOLI QUE VOUS ME SEMBLEZ BEAU "
            "SANS MENTIR SI VOTRE RAMAGE SE RAPPORTE A VOTRE PLUMAGE "
            "VOUS ETES LE PHENIX DES HOTES DE CES BOIS "
            "A CES MOTS LE CORBEAU NE SE SENT PAS DE JOIE "
            "ET POUR MONTRER SA BELLE VOIX IL OUVRE UN LARGE BEC LAISSE TOMBER SA PROIE "
            "LE RENARD SEN SAISIT ET DIT MON BON MONSIEUR "
            "APPRENEZ QUE TOUT FLATTEUR VIT AUX DEPENS DE CELUI QUI LECOUTE "
            "CETTE LECON VAUT BIEN UN FROMAGE SANS DOUTE "
            "LE CORBEAU HONTEUX ET CONFUS JURA MAIS UN PEU TARD QUON NE LY PRENDRAIT PLUS")
    for nom, texte in [("court", court), ("long", long)]:
        s = Subs()
        plain, key, ic = cipher_only(s.encode(texte))
        print("\n{} : indice {:.4f}, {:.0f}% de lettres justes".format(
            nom, ic, lettres_justes(texte, plain)))
        print(plain)