from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

def encriptar_mensagem(msg):
    chave_publica = RSA.import_key(open("publica.pem").read())
    cifra_rsa = PKCS1_OAEP.new(chave_publica)

    texto_encriptado = cifra_rsa.encrypt(msg)

    with open("texto_encriptado.bin", "wb") as f:
        f.write(texto_encriptado)
    return texto_encriptado

def descriptar_mensagem(msg):
    chave_privada = RSA.import_key(open("privada.pem").read())

    with open("texto_encriptado.bin", "rb") as f:
        texto_encriptado = f.read()

    cifra_rsa = PKCS1_OAEP.new(chave_privada)

    texto_descriptado = cifra_rsa.decrypt(texto_encriptado)
    return texto_descriptado.decode("utf-8")