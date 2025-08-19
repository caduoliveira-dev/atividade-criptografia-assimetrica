from gerar_key import gerar_chaves
from crip_decrip import encriptar_mensagem, descriptar_mensagem

def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Gerar novas chaves")
        print("2. Encriptar mensagem")
        print("3. Decriptar mensagem")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            gerar_chaves()
            print("✅ Novas chaves geradas com sucesso!")

        elif opcao == "2":
            msg = input("Digite a mensagem que deseja encriptar: ")
            encriptar_mensagem(msg.encode("utf-8"))
            print("✅ Mensagem encriptada e salva em 'texto_encriptado.bin'")

        elif opcao == "3":
            texto = descriptar_mensagem("texto_encriptado.bin")
            print(f"✅ Mensagem decriptada: {texto}")

        elif opcao == "4":
            print("👋 Saindo...")
            break
        else:
            print("Opção inválida, tente novamente!")

if __name__ == "__main__":
    menu()
