# Exercício 1 - Concatenando Dados 🐾
# Descrição: Receber dois dados diferentes do usuário e concatená-los em uma única string

def concatenar_dados():
    """
    Função que solicita dois dados do usuário e os concatena
    """
    print("=== CONCATENANDO DADOS ===")
    print("Este programa irá concatenar dois dados que você fornecer.\n")
    
    # Solicitando os dados do usuário
    dado1 = input("Digite o primeiro dado: ")
    dado2 = input("Digite o segundo dado: ")
    
    # Concatenando os dados
    resultado = dado1 + dado2
    
    # Exibindo o resultado
    print(f"\nResultado da concatenação: {resultado}")
    
    # Versão alternativa com espaço entre os dados
    resultado_com_espaco = dado1 + " " + dado2
    print(f"Resultado com espaço: {resultado_com_espaco}")

if __name__ == "__main__":
    concatenar_dados()