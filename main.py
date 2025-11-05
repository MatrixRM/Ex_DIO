# Menu Principal dos Exercícios DIO 🚀
# Arquivo principal para executar todos os exercícios

import os
import sys

def exibir_menu():
    """
    Exibe o menu principal com todos os exercícios disponíveis
    """
    print("="*60)
    print("🚀 EXERCÍCIOS DIO - PYTHON BÁSICO 🚀")
    print("="*60)
    print("1. 🐾 Concatenando Dados")
    print("2. ✏️  Repetindo Textos")
    print("3. 📐 Operações Matemáticas Simples")
    print("4. 🧮 Verificando Números Pares e Ímpares")
    print("5. 📚 Calculando Média de Notas")
    print("6. 🔄 Verificando Palíndromos")
    print("0. ❌ Sair")
    print("="*60)

def executar_exercicio(opcao):
    """
    Executa o exercício selecionado
    """
    exercicios = {
        1: "exercicio_01_concatenacao.py",
        2: "exercicio_02_repeticao.py", 
        3: "exercicio_03_operacoes.py",
        4: "exercicio_04_par_impar.py",
        5: "exercicio_05_media.py",
        6: "exercicio_06_palindromo.py"
    }
    
    if opcao in exercicios:
        arquivo = exercicios[opcao]
        if os.path.exists(arquivo):
            print(f"\n{'='*40}")
            print(f"🎯 EXECUTANDO EXERCÍCIO {opcao}")
            print(f"{'='*40}")
            
            # Importa e executa o exercício
            try:
                if opcao == 1:
                    from exercicio_01_concatenacao import concatenar_dados
                    concatenar_dados()
                elif opcao == 2:
                    from exercicio_02_repeticao import repetir_texto
                    repetir_texto()
                elif opcao == 3:
                    from exercicio_03_operacoes import operacoes_matematicas
                    operacoes_matematicas()
                elif opcao == 4:
                    from exercicio_04_par_impar import verificar_par_impar
                    verificar_par_impar()
                elif opcao == 5:
                    from exercicio_05_media import calcular_media_notas
                    calcular_media_notas()
                elif opcao == 6:
                    from exercicio_06_palindromo import verificar_palindromo
                    verificar_palindromo()
                    
            except ImportError as e:
                print(f"Erro ao importar o exercício: {e}")
                print(f"Tentando executar diretamente...")
                os.system(f"python {arquivo}")
                
        else:
            print(f"❌ Arquivo {arquivo} não encontrado!")
    else:
        print("❌ Opção inválida!")

def main():
    """
    Função principal que controla o menu
    """
    while True:
        try:
            exibir_menu()
            opcao = int(input("\n👉 Escolha um exercício (0-6): "))
            
            if opcao == 0:
                print("\n👋 Obrigado por usar os exercícios DIO!")
                print("Continue praticando e evoluindo! 🚀")
                break
            elif 1 <= opcao <= 6:
                executar_exercicio(opcao)
                input("\n⏸️  Pressione ENTER para voltar ao menu...")
                print("\n" + "="*60)
            else:
                print("❌ Por favor, escolha uma opção entre 0 e 6.")
                
        except ValueError:
            print("❌ Por favor, digite um número válido.")
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")

if __name__ == "__main__":
    main()