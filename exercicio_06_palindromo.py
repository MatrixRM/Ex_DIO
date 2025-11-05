# Exercício 6 - Verificando Palíndromos 🔄
# Descrição: Verificar se uma palavra é um palíndromo

def verificar_palindromo():
    """
    Função que verifica se uma palavra é um palíndromo
    """
    print("=== VERIFICANDO PALÍNDROMOS ===")
    print("Este programa irá verificar se uma palavra é um palíndromo.")
    print("(Palíndromo: palavra que se lê igual de frente para trás)\n")
    
    # Solicitando a palavra do usuário
    palavra_original = input("Digite uma palavra: ")
    
    # Removendo espaços e convertendo para minúsculas para comparação mais precisa
    palavra_limpa = palavra_original.replace(" ", "").lower()
    
    # Invertendo a palavra
    palavra_invertida = palavra_limpa[::-1]
    
    # Verificando se é palíndromo
    eh_palindromo = palavra_limpa == palavra_invertida
    
    # Exibindo os resultados
    print(f"\n=== ANÁLISE ===")
    print(f"Palavra original: '{palavra_original}'")
    print(f"Palavra processada: '{palavra_limpa}'")
    print(f"Palavra invertida: '{palavra_invertida}'")
    
    if eh_palindromo:
        print(f"\n✅ '{palavra_original}' É um palíndromo!")
    else:
        print(f"\n❌ '{palavra_original}' NÃO é um palíndromo.")
    
    # Mostrando o processo de inversão caractere por caractere
    print(f"\n=== PROCESSO DE INVERSÃO ===")
    print("Posição original → Posição invertida")
    for i, char in enumerate(palavra_limpa):
        pos_invertida = len(palavra_limpa) - 1 - i
        print(f"'{char}' (pos {i}) → pos {pos_invertida}")

def verificar_palindromo_avancado():
    """
    Função avançada que remove acentos, pontuação e espaços
    """
    import re
    
    print("\n=== VERIFICAÇÃO AVANÇADA ===")
    texto = input("Digite uma frase ou palavra (pode ter acentos, espaços, pontuação): ")
    
    # Removendo acentos, pontuação e espaços, convertendo para minúsculas
    texto_limpo = re.sub(r'[^a-zA-Z0-9]', '', texto.lower())
    
    # Mapeamento básico de acentos (versão simplificada)
    acentos = {
        'á': 'a', 'à': 'a', 'ã': 'a', 'â': 'a',
        'é': 'e', 'ê': 'e',
        'í': 'i',
        'ó': 'o', 'ô': 'o', 'õ': 'o',
        'ú': 'u', 'ü': 'u',
        'ç': 'c'
    }
    
    for acento, sem_acento in acentos.items():
        texto_limpo = texto_limpo.replace(acento, sem_acento)
    
    texto_invertido = texto_limpo[::-1]
    eh_palindromo = texto_limpo == texto_invertido
    
    print(f"Texto original: '{texto}'")
    print(f"Texto limpo: '{texto_limpo}'")
    print(f"Texto invertido: '{texto_invertido}'")
    
    if eh_palindromo:
        print(f"\n✅ É um palíndromo!")
    else:
        print(f"\n❌ NÃO é um palíndromo.")

def exemplos_palindromos():
    """
    Função que mostra exemplos de palíndromos
    """
    print("\n=== EXEMPLOS DE PALÍNDROMOS ===")
    exemplos = [
        "ovo", "arara", "osso", "asa", "radar", 
        "reviver", "socos", "aibofobia", "ana", "bob"
    ]
    
    print("Palavras que são palíndromos:")
    for palavra in exemplos:
        print(f"• {palavra}")
    
    print("\nFrases palíndromas famosas:")
    frases = [
        "A cara rajada da jararaca",
        "Socorram me subi no onibus em marrocos",
        "A grama e amarga"
    ]
    
    for frase in frases:
        print(f"• {frase}")

if __name__ == "__main__":
    verificar_palindromo()
    
    # Pergunta se quer ver exemplos
    ver_exemplos = input("\nDeseja ver exemplos de palíndromos? (s/n): ").lower()
    if ver_exemplos == 's':
        exemplos_palindromos()
    
    # Pergunta se quer usar verificação avançada
    avancado = input("\nDeseja usar a verificação avançada (ignora acentos e pontuação)? (s/n): ").lower()
    if avancado == 's':
        verificar_palindromo_avancado()