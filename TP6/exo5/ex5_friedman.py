import os
import sys
from string import ascii_uppercase as ALPHA

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "exo4"))
from vigenere import Vigenere

# de l'exo 2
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


def frequences(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return [100 * lettres.count(l) / n for l in ALPHA]


def distance(freq, ref=FREQ_FR):
    return sum(abs(a - b) for a, b in zip(freq, ref))


def indice_coincidence(msg):
    lettres = [c for c in msg.upper() if c in ALPHA]
    n = len(lettres)
    return sum(lettres.count(l) * (lettres.count(l) - 1) for l in ALPHA) / (n * (n - 1))


def attaque_chiffre_seul(chiffre):
    meilleure_cle, meilleure_dist = 0, float("inf")
    for cle in range(26):
        d = distance(frequences(dechiffrer(chiffre, cle)))
        if d < meilleure_dist:
            meilleure_cle, meilleure_dist = cle, d
    return meilleure_cle


def sous_messages(cipher, k):
    lettres = [c for c in cipher.upper() if c in ALPHA]
    return ["".join(lettres[i::k]) for i in range(k)]


# Q1
def friedman_length(cipher, kmax=20):
    n = len([c for c in cipher.upper() if c in ALPHA])
    moyennes = {}
    for k in range(1, min(kmax, n // 2) + 1):
        ics = [indice_coincidence(s) for s in sous_messages(cipher, k)]
        moyennes[k] = sum(ics) / k
    meilleur = max(moyennes.values())
    for k in moyennes:
        if moyennes[k] >= meilleur - 0.005:
            return k


# Q2
def cipher_only(cipher, length_key):
    key = ""
    for s in sous_messages(cipher, length_key):
        key += ALPHA[attaque_chiffre_seul(s)]
    return key, Vigenere(key).decode(cipher)


if __name__ == "__main__":
    texte = ("MAITRE CORBEAU SUR UN ARBRE PERCHE TENAIT EN SON BEC UN FROMAGE "
             "MAITRE RENARD PAR LODEUR ALLECHE LUI TINT A PEU PRES CE LANGAGE "
             "HE BONJOUR MONSIEUR DU CORBEAU QUE VOUS ETES JOLI QUE VOUS ME SEMBLEZ BEAU "
             "SANS MENTIR SI VOTRE RAMAGE SE RAPPORTE A VOTRE PLUMAGE "
             "VOUS ETES LE PHENIX DES HOTES DE CES BOIS "
             "A CES MOTS LE CORBEAU NE SE SENT PAS DE JOIE "
             "ET POUR MONTRER SA BELLE VOIX IL OUVRE UN LARGE BEC LAISSE TOMBER SA PROIE "
             "LE RENARD SEN SAISIT ET DIT MON BON MONSIEUR "
             "APPRENEZ QUE TOUT FLATTEUR VIT AUX DEPENS DE CELUI QUI LECOUTE "
             "CETTE LECON VAUT BIEN UN FROMAGE SANS DOUTE "
             "LE CORBEAU HONTEUX ET CONFUS JURA MAIS UN PEU TARD QUON NE LY PRENDRAIT PLUS "
             "LA CIGALE AYANT CHANTE TOUT LETE SE TROUVA FORT DEPOURVUE "
             "QUAND LA BISE FUT VENUE PAS UN SEUL PETIT MORCEAU DE MOUCHE OU DE VERMISSEAU "
             "ELLE ALLA CRIER FAMINE CHEZ LA FOURMI SA VOISINE LA PRIANT DE LUI PRETER "
             "QUELQUE GRAIN POUR SUBSISTER JUSQUA LA SAISON NOUVELLE "
             "JE VOUS PAIERAI LUI DIT ELLE AVANT LAOUT FOI DANIMAL INTERET ET PRINCIPAL "
             "LA FOURMI NEST PAS PRETEUSE CEST LA SON MOINDRE DEFAUT "
             "QUE FAISIEZ VOUS AU TEMPS CHAUD DIT ELLE A CETTE EMPRUNTEUSE "
             "NUIT ET JOUR A TOUT VENANT JE CHANTAIS NE VOUS DEPLAISE "
             "VOUS CHANTIEZ JEN SUIS FORT AISE EH BIEN DANSEZ MAINTENANT")

    for cle in ["ABC", "MUSIQUE", "SECRET", "CLE"]:
        chiffre = Vigenere(cle).encode(texte)
        k = friedman_length(chiffre)
        key, plain = cipher_only(chiffre, k)
        print("clé {} : longueur trouvée {}, clé trouvée {}, texte retrouvé {}".format(
            cle, k, key, plain == texte))