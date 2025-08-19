from gerar_key import gerar_chaves
from crip_decrip import encriptar_mensagem, descriptar_mensagem

def teste():
    print("=== TESTE DE ENCRIPTAÇÃO E DECRIPTAÇÃO ===")

    gerar_chaves()
    print("✅ Chaves geradas (privada.pem, publica.pem)")

    texto_original = "Segredo muito importante!"
    print("📜 Texto original:", texto_original)

    encriptar_mensagem(texto_original.encode("utf-8"))
    with open("texto_encriptado.bin", "rb") as f:
        texto_encriptado = f.read()
    print("🔒 Texto encriptado (bytes):", texto_encriptado)

    texto_decriptado = descriptar_mensagem("texto_encriptado.bin")
    print("🔑 Texto decriptado:", texto_decriptado)

if __name__ == "__main__":
    teste()
