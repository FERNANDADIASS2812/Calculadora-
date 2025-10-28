# calculadora.py

def calculadora():
    print("\n--- 🧮 Calculadora de Expressão Completa ---")
    
    while True:
        try:
            expressao = input("Digite a expressão que deseja calcular: ")
            
            expressao = expressao.replace(' ', '')
            
            if not expressao:
                print("**Erro: Nenhuma expressão digitada.**")
                continue

            resultado = eval(expressao)

            print(f"\nResultado da expressão '{expressao}': **{resultado}**")

        except NameError:
            print("**Erro: A expressão contém caracteres ou nomes inválidos. Use apenas números e operadores (+, -, *, /).**")
        except ZeroDivisionError:
            print("**Erro: Divisão por zero!**")
        except Exception as e:
            print(f"Ocorreu um erro na expressão: {e}")

        continuar = input("\nDeseja fazer outro cálculo? (sim/não): ").lower()
        if continuar != 'sim':
            print("\nFechando a calculadora. Obrigado!")
            break

if __name__ == '__main__':
    calculadora()