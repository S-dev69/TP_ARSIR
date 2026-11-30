from random import randint

A = ord('A')


class Cesar:
    def __init__(self, key=None):
        self.key = randint(1, 25) if key is None else key % 26

    def _shift(self, text, k):
        out = ""
        for c in text:
            if 'A' <= c <= 'Z':
                out += chr((ord(c) - A + k) % 26 + A)
            else:
                out += c
        return out

    def encode(self, plain):
        return self._shift(plain, self.key)

    def decode(self, cipher):
        return self._shift(cipher, -self.key)

    # alias pour le test du notebook
    encrypt = encode
    decrypt = decode


def bruteforce_decrypt(cesar, cipher):
    assert isinstance(cesar, Cesar)
    print("Les possibilités de déchiffrement de {} sont :".format(cipher))
    for k in range(26):
        print("clé {:2d} : {}".format(k, Cesar(k).decode(cipher)))


def chosen_cipher(cesar):
    assert isinstance(cesar, Cesar)
    res = cesar.decode("A")
    key = (-(ord(res) - A)) % 26
    print("la clé de chiffrement est : {}".format(key))
    return key


def chosen_plain(cesar):
    assert isinstance(cesar, Cesar)
    res = cesar.encode("A")
    key = ord(res) - A
    print("la clé de chiffrement est : {}".format(key))
    return key


def known_plain(plain, cipher):
    for p, c in zip(plain, cipher):
        if 'A' <= p <= 'Z':
            key = (ord(c) - ord(p)) % 26
            print("la clé de chiffrement est : {}".format(key))
            return key
    return None


if __name__ == "__main__":
    # tests sur toutes les clés
    msg = "BONJOUR LE MONDE"
    for k in range(26):
        c = Cesar(k)
        assert c.decode(c.encode(msg)) == msg
        assert chosen_cipher(c) == k
        assert chosen_plain(c) == k
        assert known_plain(msg, c.encode(msg)) == k
    print("\nTous les tests passent.")
    print(Cesar(3).encode("BONJOUR LE MONDE"))
    bruteforce_decrypt(Cesar(), "ERQMRXU")