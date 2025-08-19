from Crypto.PublicKey import RSA

def gerar_chaves():
    key = RSA.generate(2048)
    private_key = key.export_key()
    with open("privada.pem", "wb") as f:
        f.write(private_key)

    public_key = key.publickey().export_key()
    with open("publica.pem", "wb") as f:
        f.write(public_key)
    return

