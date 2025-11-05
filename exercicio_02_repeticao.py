# Exercício 2 - Repetindo Textos ✏️
# Descrição: Solicitar uma string e um número inteiro, retornando a string repetida

def repetir_texto():
    """
    Função que solicita uma string e um número, repetindo a string o número de vezes especificado
    """
    print("=== REPETINDO TEXTOS ===")
    print("Este programa irá repetir um texto o número de vezes que você especificar.\n")
    
    try:
        # Solicitando a string do usuário
        texto = input("Digite o texto que deseja repetir: ")
        
        # Solicitando o número de repetições
        numero_repeticoes = int(input("Digite quantas vezes deseja repetir o texto: "))
        
        # Verificando se o número é positivo
        if numero_repeticoes < 0:
            print("Por favor, digite um número positivo.")
            return
        
        # Repetindo o texto
        resultado = texto * numero_repeticoes
        
        # Exibindo o resultado
        print(f"\nTexto repetido {numero_repeticoes} vezes:")
        print(resultado)
        
        # Versão alternativa com separação por linha
        print(f"\nVersão com quebra de linha:")
        for i in range(numero_repeticoes):
            print(f"{i+1}. {texto}")
            
    except ValueError:
        print("Erro: Por favor, digite um número inteiro válido.")

if __name__ == "__main__":
    repetir_texto()