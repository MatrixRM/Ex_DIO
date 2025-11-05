# Exercício 3 - Operações Matemáticas Simples 📐
# Descrição: Solicitar dois números e realizar operações matemáticas básicas

def operacoes_matematicas():
    """
    Função que solicita dois números e realiza operações matemáticas básicas
    """
    print("=== OPERAÇÕES MATEMÁTICAS SIMPLES ===")
    print("Este programa irá realizar operações básicas entre dois números.\n")
    
    try:
        # Solicitando os números do usuário
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        
        # Realizando as operações
        soma = numero1 + numero2
        subtracao = numero1 - numero2
        multiplicacao = numero1 * numero2
        
        # Exibindo os resultados
        print(f"\n=== RESULTADOS ===")
        print(f"{numero1} + {numero2} = {soma}")
        print(f"{numero1} - {numero2} = {subtracao}")
        print(f"{numero1} × {numero2} = {multiplicacao}")
        
        # Divisão (com verificação de divisão por zero)
        if numero2 != 0:
            divisao = numero1 / numero2
            print(f"{numero1} ÷ {numero2} = {divisao:.2f}")
        else:
            print(f"{numero1} ÷ {numero2} = Impossível (divisão por zero)")
        
        # Potenciação
        potencia = numero1 ** numero2
        print(f"{numero1} ^ {numero2} = {potencia}")
        
        # Módulo (resto da divisão) se ambos forem inteiros
        if numero1.is_integer() and numero2.is_integer() and numero2 != 0:
            modulo = int(numero1) % int(numero2)
            print(f"{int(numero1)} % {int(numero2)} = {modulo}")
            
    except ValueError:
        print("Erro: Por favor, digite números válidos.")

if __name__ == "__main__":
    operacoes_matematicas()