# Exercício 4 - Verificando Números Pares e Ímpares 🧮
# Descrição: Receber um número inteiro e verificar se é par ou ímpar

def verificar_par_impar():
    """
    Função que verifica se um número é par ou ímpar usando o operador módulo
    """
    print("=== VERIFICANDO NÚMEROS PARES E ÍMPARES ===")
    print("Este programa irá verificar se um número é par ou ímpar.\n")
    
    try:
        # Solicitando o número do usuário
        numero = int(input("Digite um número inteiro: "))
        
        # Verificando se é par ou ímpar usando o operador módulo (%)
        if numero % 2 == 0:
            resultado = "PAR"
            explicacao = f"O número {numero} é divisível por 2 (resto = {numero % 2})"
        else:
            resultado = "ÍMPAR"
            explicacao = f"O número {numero} não é divisível por 2 (resto = {numero % 2})"
        
        # Exibindo o resultado
        print(f"\n=== RESULTADO ===")
        print(f"O número {numero} é {resultado}")
        print(f"Explicação: {explicacao}")
        
        # Informação adicional sobre números pares e ímpares
        print(f"\n=== DICA ===")
        if numero > 0:
            print(f"Números pares próximos: {numero-2 if numero > 2 else 0}, {numero if numero % 2 == 0 else numero-1}, {numero+2 if numero % 2 == 0 else numero+1}")
        
    except ValueError:
        print("Erro: Por favor, digite um número inteiro válido.")

def verificar_multiplos_numeros():
    """
    Função adicional para verificar múltiplos números
    """
    print("\n=== VERIFICAÇÃO EM LOTE ===")
    numeros = input("Digite vários números separados por espaço: ").split()
    
    try:
        for num_str in numeros:
            num = int(num_str)
            tipo = "PAR" if num % 2 == 0 else "ÍMPAR"
            print(f"{num} é {tipo}")
    except ValueError:
        print("Erro: Certifique-se de digitar apenas números inteiros.")

if __name__ == "__main__":
    verificar_par_impar()
    
    # Pergunta se o usuário quer verificar mais números
    continuar = input("\nDeseja verificar múltiplos números de uma vez? (s/n): ").lower()
    if continuar == 's':
        verificar_multiplos_numeros()