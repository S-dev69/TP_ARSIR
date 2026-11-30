import os
import random
import sys
import time
import unicodedata
from itertools import combinations
from string import ascii_uppercase as ALPHA

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "exo3"))
from ex3_subs import Subs, cipher_only as attaque_frequences, lettres_justes

FICHIER = os.path.join(os.path.dirname(__file__), "liste_francais.txt")


# Q1
def nettoyer(mot):
    mot = mot.replace("œ", "oe").replace("Œ", "OE").replace("æ", "ae")
    mot = unicodedata.normalize("NFD", mot).upper()
    return "".join(c for c in mot if c in ALPHA)


def charger(fichier):
    mots = set()
    with open(fichier, encoding="cp1252") as f:
        for ligne in f:
            for morceau in ligne.replace("-", " ").split():
                mot = nettoyer(morceau)
                if mot:
                    mots.add(mot)
    mots.update(["A", "Y", "SE", "ME", "ES", "TOUTE", "FAIRE"])
    return mots


dico = charger(FICHIER)
debuts = {mot[:i] for mot in dico for i in range(1, len(mot) + 1)}


# Q2
def recherche(mot):
    return mot in dico


def proportion(message):
    mots = [nettoyer(m) for m in message.split()]
    mots = [m for m in mots if m]
    if not mots:
        return 0.0
    return sum(recherche(m) for m in mots) / len(mots)


# Q3
def decoder(cipher, key):
    return cipher.translate(str.maketrans({v: k for k, v in key.items()}))


def score(texte):
    # lettres dans des mots du dico, un début de mot compte pour moitié
    total = 0
    for mot in texte.split():
        if mot in dico:
            total += len(mot)
        else:
            i = len(mot)
            while i > 0 and mot[:i] not in debuts:
                i -= 1
            total += i / 2
    return total / max(1, len(texte.replace(" ", "")))


def monter(cipher, key):
    # on garde les transpositions qui font monter le score
    key = dict(key)
    meilleur = score(decoder(cipher, key))
    progres = True
    while progres:
        progres = False
        for a, b in combinations(ALPHA, 2):
            key[a], key[b] = key[b], key[a]
            s = score(decoder(cipher, key))
            if s > meilleur:
                meilleur = s
                progres = True
            else:
                key[a], key[b] = key[b], key[a]
    return key, meilleur


def cipher_only(cipher):
    cle = attaque_frequences(cipher)[1]
    cle, meilleur = monter(cipher, cle)
    # plus le texte est court, plus on relance
    tours = max(30, 25000 // len(cipher))
    for _ in range(tours):
        essai = dict(cle)
        for _ in range(random.randint(2, 6)):
            a, b = random.sample(ALPHA, 2)
            essai[a], essai[b] = essai[b], essai[a]
        essai, s = monter(cipher, essai)
        if s > meilleur:
            cle, meilleur = essai, s
    return cle, decoder(cipher, cle)


if __name__ == "__main__":
    print("mots dans le dictionnaire :", len(dico))
    print("BONJOUR :", recherche("BONJOUR"), " ZZZZ :", recherche("ZZZZ"))
    print("proportion :", proportion("LA CIGALE AYANT CHANTE TOUT LETE SE TROUVA FORT DEPOURVUE"))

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
             "LE CORBEAU HONTEUX ET CONFUS JURA MAIS UN PEU TARD QUON NE LY PRENDRAIT PLUS")

    chiffre = Subs().encode(texte)
    plain0 = attaque_frequences(chiffre)[0]
    debut = time.time()
    cle, plain = cipher_only(chiffre)
    duree = time.time() - debut

    print("\nfréquences seules : {:.0f}% de lettres justes, {:.0%} de mots français".format(
        lettres_justes(texte, plain0), proportion(plain0)))
    print("avec le dictionnaire : {:.0f}% de lettres justes, {:.0%} de mots français, {:.1f} s".format(
        lettres_justes(texte, plain), proportion(plain), duree))
    print(plain[:200])