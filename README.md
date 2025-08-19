# 🔐 Sistema de Criptografia RSA em Python

Este projeto demonstra o uso de criptografia assimétrica (RSA) em Python para **geração de chaves**, **encriptação** e **decriptação** de mensagens no terminal.

---

## 📂 Estrutura do projeto

```
├── crip_decrip.py   # Funções de encriptação e decriptação
├── gerar_key.py     # Função para gerar chaves pública e privada
├── main.py          # Menu interativo no terminal
├── teste.py         # Script de teste (gera chaves, encripta e decripta)
├── privada.pem      # (gerado automaticamente) chave privada RSA
├── publica.pem      # (gerado automaticamente) chave pública RSA
├── texto_encriptado.bin  # (gerado automaticamente) mensagem encriptada
```

---

## ⚙️ Instalação

Clone o repositório e instale a biblioteca necessária:

```bash
git clone https://github.com/caduoliveira-dev/atividade-criptografia-assimetrica
cd atividade-criptografia-assimetrica
pip install pycryptodome
```

> O projeto utiliza a biblioteca [`pycryptodome`](https://pypi.org/project/pycryptodome/) para criptografia RSA.

---

## ▶️ Uso

### 1. Rodar o teste automático

```bash
python teste.py
```

Saída esperada:

```
=== TESTE DE ENCRIPTAÇÃO E DECRIPTAÇÃO ===
✅ Chaves geradas (privada.pem, publica.pem)
📜 Texto original: Segredo muito importante!
🔒 Texto encriptado (bytes): b"..."
🔑 Texto decriptado: Segredo muito importante!
```

---

### 2. Executar o menu principal

```bash
python main.py
```

Menu disponível:

```
===== MENU =====
1. Gerar novas chaves
2. Encriptar mensagem
3. Decriptar mensagem
4. Sair
```

## 🛠️ Funcionalidades

- Geração de **chave pública** (`publica.pem`) e **chave privada** (`privada.pem`)
- Encriptação de mensagens com a **chave pública**
- Decriptação de mensagens com a **chave privada**
- Menu interativo no terminal
- Script de teste automatizado

---

👨‍💻 Desenvolvido em Python 3 + PyCryptodome