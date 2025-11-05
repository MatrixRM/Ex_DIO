# Exercício 5 - Calculando Média de Notas 📚
# Descrição: Calcular a média de três notas fornecidas pelo usuário

def calcular_media_notas():
    """
    Função que calcula a média de três notas e fornece feedback sobre o desempenho
    """
    print("=== CALCULANDO MÉDIA DE NOTAS ===")
    print("Este programa irá calcular a média de três notas.\n")
    
    try:
        # Solicitando as três notas do usuário
        print("Digite as três notas (valores entre 0 e 10):")
        nota1 = float(input("Primeira nota: "))
        nota2 = float(input("Segunda nota: "))
        nota3 = float(input("Terceira nota: "))
        
        # Validando se as notas estão no intervalo correto
        notas = [nota1, nota2, nota3]
        for i, nota in enumerate(notas, 1):
            if not (0 <= nota <= 10):
                print(f"Aviso: A {i}ª nota ({nota}) está fora do intervalo 0-10")
        
        # Calculando a média
        media = (nota1 + nota2 + nota3) / 3
        
        # Exibindo os resultados
        print(f"\n=== RESULTADOS ===")
        print(f"Nota 1: {nota1}")
        print(f"Nota 2: {nota2}")
        print(f"Nota 3: {nota3}")
        print(f"Média: {media:.2f}")
        
        # Feedback sobre o desempenho
        print(f"\n=== AVALIAÇÃO ===")
        if media >= 9.0:
            print("Excelente! 🌟")
        elif media >= 7.0:
            print("Bom desempenho! 👍")
        elif media >= 6.0:
            print("Aprovado! ✅")
        elif media >= 4.0:
            print("Recuperação necessária. 📚")
        else:
            print("Reprovado. Precisa estudar mais! 📖")
        
        # Informações adicionais
        nota_maxima = max(notas)
        nota_minima = min(notas)
        print(f"\nMaior nota: {nota_maxima}")
        print(f"Menor nota: {nota_minima}")
        print(f"Diferença entre maior e menor: {nota_maxima - nota_minima:.2f}")
        
        # Quanto precisa para atingir a próxima faixa
        if media < 6.0:
            pontos_necessarios = (6.0 * 3) - (nota1 + nota2 + nota3)
            print(f"Pontos necessários para aprovação: {pontos_necessarios:.2f}")
        elif media < 7.0:
            pontos_necessarios = (7.0 * 3) - (nota1 + nota2 + nota3)
            print(f"Pontos necessários para 'Bom': {pontos_necessarios:.2f}")
            
    except ValueError:
        print("Erro: Por favor, digite valores numéricos válidos para as notas.")

def calcular_media_personalizada():
    """
    Função adicional para calcular média de quantidade variável de notas
    """
    print("\n=== MÉDIA PERSONALIZADA ===")
    try:
        quantidade = int(input("Quantas notas deseja calcular a média? "))
        if quantidade <= 0:
            print("Quantidade deve ser maior que zero.")
            return
            
        notas = []
        soma = 0
        
        for i in range(quantidade):
            nota = float(input(f"Digite a {i+1}ª nota: "))
            notas.append(nota)
            soma += nota
        
        media = soma / quantidade
        print(f"\nMédia de {quantidade} notas: {media:.2f}")
        
    except ValueError:
        print("Erro: Digite valores válidos.")

if __name__ == "__main__":
    calcular_media_notas()
    
    # Pergunta se quer calcular média personalizada
    continuar = input("\nDeseja calcular média com quantidade personalizada de notas? (s/n): ").lower()
    if continuar == 's':
        calcular_media_personalizada()