import math
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

historico_json = 'historico_calculadora.json'

def carregar_historico():
    if os.path.exists(historico_json):
        with open(historico_json, "r", encoding="utf-8") as f:
            conteudo = f.read()
            return json.loads(conteudo)
    return {"historico": [], "numeros": []}

def salvar_historico(historico, numeros):

    numeros_para_salvar = [str(n) if isinstance(n, complex) else n for n in numeros]

    with open(historico_json, "w", encoding="utf-8") as f:
        texto_json = json.dumps({"historico": historico, "numeros": numeros_para_salvar}, ensure_ascii=False, indent=4)
        f.write(texto_json)

dados_salvos = carregar_historico()
historico = dados_salvos["historico"]
numeros = dados_salvos["numeros"]

def mostrar_historico(historico):
    if not historico:
        print("Histórico inexistente (AINDA :D)")
    else:
        print("\n".join(historico))

def mostrar_relatorio(numeros):
    if not numeros:
        print("Nenhum cálculo foi feito ainda! :O")
        return

    numeros_reais = [num for num in numeros if isinstance(num, (int, float))]

    if not numeros_reais:
        print("Foram feitos cálculos, mas todos resultaram em números imaginários! Sem relatório de grandezas. <3")
        return

    maior: float = max(numeros_reais)
    menor: float = min(numeros_reais)
    media: float = sum(numeros_reais) / len(numeros_reais)
    quantidade = len(numeros)

    print(f"O quantidade de resultados foi: {quantidade}")
    print(f"O maior número foi {maior}")
    print(f"O menor número foi {menor}")
    print(f"A média foi {media}")

def obter_num(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Por favorzinho, gatinho, digite apenas números! :O")

num1 = None
num2 = None

operacoes = {
    "1": ("adição ^^", lambda a, b: a + b, True, "+"),
    "2": ("subtração :(", lambda a, b: a - b, True, "-"),
    "3": ("multiplicação :D", lambda a, b: a * b, True, "*"),
    "4": ("divisão :O", lambda a, b: a / b if b != 0 else "erro1", True, "/"),
    "5": ("raiz quadrada :P", lambda a, _: math.sqrt(a) if a > 0 else "erro2", False, "√"),
    "6": ("potência o/", lambda a, b: a ** b, True, "^"),
}

print("Oieeee, seja bem-vinde a nossa calculadorazinha :D")

while True:
    try:
        if num1 is None:
            num1 = obter_num("Digite o primeiro número, minha flor: ")

        print("\nAs operações, divo, que podem ser utilizadas são:")
        for k, v in operacoes.items(): print(f"{k}: {v[0]}")
        # k = key, que nesse caso são os números
        # v = valor
        # v vai ter todo o valor (tudo que está entre parêntese)
        # mas como v[0] está na posição 0, vai pegar apenas o nome

        operacao = input("escolha a sua operação agora, meu anjo:")

        if operacao in operacoes:
            nome, func, precisa_segundo, simbolo = operacoes[operacao]
            resultado = None
            registro = None
            # Aqui, cada parte da operação recebe um nome específico para ser acessado depois
            # Assim, não é necessário usar v[0], v[1], etc
            # Quando eu quiser chamar a função, uso apenas "func" ao invés de v[1]

            if precisa_segundo:

                while True:

                    num2 = obter_num("Agora, digite o segundo número: ")
                    break

            resultado = func(num1, num2)

            if resultado == "erro1":
                print("Divo, o número não pode ser zero na divisão! :((")
                continue

            if resultado == "erro2":
                print("O número que você tentou fazer é pura imaginação <3")
                continue

            if precisa_segundo:
                registro = f"{num1} {simbolo} {num2} = {resultado}"
            else:
                registro = f"{simbolo}{num1} = {resultado}"

            print(f"Meu lindo, seu resultado é: {resultado}")

            historico.append(registro)
            numeros.append(resultado)
            salvar_historico(historico, numeros)

            continuar = input("Continuar com o resultado anterior? (s/n): ").lower().strip()
            if input("Ver histórico? (s/n): ").lower().strip() == "s":
                mostrar_historico(historico)

            num1 = resultado if continuar == 's' else None

            if continuar != 's' and input("Sair do programa? (s/n): ").lower() == 's':
                mostrar_relatorio(numeros)
                break
        else:
            print("Errinho bobo! Escolha uma opção da lista. <3")
    except Exception as e:
        print(f"\nEita, divo! Aconteceu um erro inesperado: {e}")