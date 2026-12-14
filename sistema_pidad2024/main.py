import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

regioes = {
        5301: "Plano Piloto", 5302: "Gama", 5303: "Taguatinga", 5304: "Brazlândia",
        5305: "Sobradinho", 5306: "Planaltina", 5307: "Paranoá", 5308: "Núcleo Bandeirante",
        5309: "Ceilândia", 5310: "Guará", 5311: "Cruzeiro", 5312: "Samambaia",
        5313: "Santa Maria", 5314: "São Sebastião", 5315: "Recanto das Emas", 5316: "Lago Sul",
        5317: "Riacho Fundo", 5318: "Lago Norte", 5319: "Candangolândia", 5320: "Águas Claras",
        5321: "Riacho Fundo II", 5322: "Sudoeste e Octogonal", 5323: "Varjão", 5324: "Park Way",
        5325: "Cidade Estrutural", 5326: "Sobradinho II", 5327: "Jardim Botânico", 5328: "Itapoã",
        5329: "SIA", 5330: "Vicente Pires", 5331: "Fercal", 5332: "Sol Nascente e Pôr do Sol",
        5333: "Arniqueira", 5334: "Arapoanga", 5335: "Água Quente", 5336: "Área Rural",
    }

temas = [
        ["domicílios com rede de esgoto", "B14", 1],
        ["domicílios com coleta de lixo", "B16", 1],
        ["domicílios alugados", "B03", 3],
        ["domicílios com automóvel", "C01", 1],
        ["domicílios com internet própria", "C05", 1],
        ["domicílios em rua asfaltada", "B17_1", 1],
        ["domicílios com policiamento regular", "B20", 1],
    ]

meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
            "agosto", "setembro", "outubro", "novembro", "dezembro"]


def selecionar_tema():
    for i in range(len(temas)):
        print(i + 1, temas[i][0])

    numero = input("Número do tema: ")

    if numero.isdigit() and 1 <= int(numero) <= len(temas):
        return temas[int(numero) - 1]
    else:
        print("Tema inválido.")
        return None


def selecionar_regioes():
    codigos = list(regioes.keys())

    for i in range(len(codigos)):
        print(i + 1, regioes[codigos[i]])

    entrada = input("Números das regiões separados por vírgula: ")

    escolhidas = []

    for parte in entrada.split(","):
        parte = parte.strip()

        if parte.isdigit() and 1 <= int(parte) <= len(codigos):
            escolhidas.append(codigos[int(parte) - 1])

    if len(escolhidas) < 2:
        print("Escolha pelo menos duas regiões.")
        escolhidas = []

    return escolhidas


def formatar_data():
    agora = datetime.now()

    data = str(agora.day) + " de " + meses[agora.month - 1] + " de " + str(agora.year)

    return data


def formatar_nome_regioes(nomes):
    texto_regioes = ", ".join(nomes[:-1]) + " e " + nomes[-1]

    return texto_regioes


def gerar_relatorio(dados, tema, escolhidas, autor):
    nome_tema = tema[0]
    coluna = tema[1]
    resposta = tema[2]

    nomes = []
    valores = []

    for codigo in escolhidas:
        regiao = dados[dados["localidade"] == codigo]
        validos = regiao[regiao[coluna] < 77777]
        sim = validos[validos[coluna] == resposta]

        nomes.append(regioes[codigo])
        valores.append(len(sim) / len(validos) * 100)

    data = formatar_data()

    texto_regioes = formatar_nome_regioes(nomes)

    plt.figure(figsize=(10, 7))

    barras = plt.bar(nomes, valores)

    plt.bar_label(barras, fmt="%.1f%%")
    plt.ylim(0, 100)
    plt.ylabel("Percentual (%)")
    plt.xlabel("Região administrativa")
    plt.xticks(rotation=20)
    plt.title("Percentual de " + nome_tema + " por região do Distrito Federal")
    plt.suptitle("Sistema Comparativo PIDAD 2024\nAutor: " + autor + "\nData: " + data)

    plt.tight_layout()

    arquivo = "relatório comparativo " + nome_tema + ", " + texto_regioes + ", " + data + ".pdf"

    plt.savefig(arquivo)
    plt.close()

    print("Relatório gerado:", arquivo)


def main():
    dados = pd.read_csv("dados/domicilios.csv", sep=";", decimal=",", encoding="utf-8-sig", low_memory=False)

    tema = None
    escolhidas = []

    autor = input("Nome do autor: ")

    while True:
        print("\nSistema Comparativo PIDAD 2024")
        print("1. Selecionar tema")
        print("2. Selecionar regiões administrativas")
        print("3. Gerar relatório")
        print("0. Sair")

        opcao = input("Opção: ")

        if opcao == "1":
            tema = selecionar_tema()

        elif opcao == "2":
            escolhidas = selecionar_regioes()

        elif opcao == "3":
            if tema is None or len(escolhidas) < 2:
                print("Escolha o tema e as regiões primeiro.")
                continue

            gerar_relatorio(dados, tema, escolhidas, autor)

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()