#Pedro Teixeira:
import csv

# nome do dataset e nome do arquivo
nome_dataset = "EAFC26-Men - Jogadores Masculinos"
arquivo_csv = "EAFC26-Men.csv"


# função para carregar o csv
def carregar_csv(nome_arquivo):
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            dados = []

            for linha in leitor:
                dados.append(linha)

            return dados

    except FileNotFoundError:
        print("Erro: arquivo não encontrado.")
        return []


# função para converter valores em número
def converter_numero(valor):
    try:
        valor = str(valor).replace("€", "").replace(",", "").strip()

        if valor == "":
            return None

        return float(valor)
    except:
        return None


# função para encontrar uma coluna
def encontrar_coluna(colunas, nomes_possiveis):
    for nome in nomes_possiveis:
        for coluna in colunas:
            if nome.lower() == coluna.lower() or nome.lower() in coluna.lower():
                return coluna
    return None


# mostrar informações iniciais
def mostrar_dados(dados):
    print("=" * 60)
    print("NOME DO DATASET:", nome_dataset)
    print("QUANTIDADE DE REGISTROS:", len(dados))

    if len(dados) > 0:
        colunas = list(dados[0].keys())

        print("\nCOLUNAS:")
        for coluna in colunas:
            print("-", coluna)

        print("\n5 PRIMEIROS REGISTROS:")
        for i in range(5):
            if i < len(dados):
                print(f"\nRegistro {i+1}:")
                print(dados[i])

    print("=" * 60)


# calcular estatísticas
def calcular_estatisticas(dados, coluna):
    valores = []

    for linha in dados:
        numero = converter_numero(linha.get(coluna, ""))

        if numero is not None:
            valores.append(numero)

    if len(valores) == 0:
        return None

    minimo = min(valores)
    maximo = max(valores)
    media = sum(valores) / len(valores)

    return minimo, maximo, media, len(valores)


# mostrar estatísticas
def mostrar_estatisticas(dados, colunas_numericas):
    print("\n" + "=" * 60)
    print("ESTATÍSTICAS")
    print("=" * 60)

    resultados = {}

    for coluna in colunas_numericas:
        stats = calcular_estatisticas(dados, coluna)
        resultados[coluna] = stats

        print(f"\nColuna: {coluna}")

        if stats is not None:
            print("Valor mínimo:", stats[0])
            print("Valor máximo:", stats[1])
            print("Média:", round(stats[2], 2))
            print("Valores válidos:", stats[3])
        else:
            print("Não foi possível calcular.")

    return resultados


# mostrar filtros
def mostrar_filtro(nome_filtro, lista):
    print("\n" + "=" * 60)
    print("FILTRO:", nome_filtro)
    print("QUANTIDADE ENCONTRADA:", len(lista))
    print("=" * 60)

    for i in range(10):
        if i < len(lista):
            print(f"\nResultado {i+1}:")
            print(lista[i])


# filtro interativo
def filtro_interativo(dados, coluna_overall):
    print("\n" + "=" * 60)
    print("FILTRO INTERATIVO")
    print("=" * 60)

    try:
        nota = float(input("Digite o Overall mínimo: "))
        encontrados = []

        for jogador in dados:
            overall = converter_numero(jogador.get(coluna_overall, ""))

            if overall is not None and overall >= nota:
                encontrados.append(jogador)

        print(f"\nJogadores encontrados: {len(encontrados)}")

        for i in range(10):
            if i < len(encontrados):
                print(f"\nJogador {i+1}:")
                print(encontrados[i])

        return encontrados

    except:
        print("Valor inválido.")
        return []

#João Miguel:

# gerar relatório txt
def gerar_relatorio(dados, colunas, estatisticas, filtros):
    with open("relatorio_eafc26.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("RELATÓRIO DO PROJETO\n")
        arquivo.write("=" * 60 + "\n\n")

        arquivo.write(f"Nome do dataset: {nome_dataset}\n")
        arquivo.write("Tema: jogadores masculinos do EAFC26\n\n")
        arquivo.write(f"Quantidade de registros: {len(dados)}\n")
        arquivo.write(f"Quantidade de colunas: {len(colunas)}\n\n")

        arquivo.write("Colunas:\n")
        for coluna in colunas:
            arquivo.write(f"- {coluna}\n")

        arquivo.write("\nESTATÍSTICAS:\n")
        for coluna, stats in estatisticas.items():
            arquivo.write(f"\nColuna: {coluna}\n")

            if stats is not None:
                arquivo.write(f"Mínimo: {stats[0]}\n")
                arquivo.write(f"Máximo: {stats[1]}\n")
                arquivo.write(f"Média: {round(stats[2], 2)}\n")
                arquivo.write(f"Valores válidos: {stats[3]}\n")
            else:
                arquivo.write("Não foi possível calcular.\n")

        arquivo.write("\nFILTROS:\n")
        for nome_filtro, lista in filtros.items():
            arquivo.write(f"\n{nome_filtro}\n")
            arquivo.write(f"Quantidade encontrada: {len(lista)}\n")

            for item in lista[:10]:
                arquivo.write(str(item) + "\n")

        arquivo.write("\nCONCLUSÃO:\n")
        arquivo.write("O programa conseguiu carregar e analisar os dados do arquivo CSV.\n")
        arquivo.write("Foi possível observar informações importantes sobre os jogadores.\n")
        arquivo.write("Também foi possível aplicar filtros e gerar estatísticas simples.\n")

    print("\nRelatório gerado com sucesso.")


# programa principal
def main():
    dados = carregar_csv(arquivo_csv)

    if len(dados) == 0:
        print("Nenhum dado foi carregado.")
        return

    mostrar_dados(dados)

    colunas = list(dados[0].keys())

    coluna_overall = encontrar_coluna(colunas, ["Overall", "OVA", "Rating"])
    coluna_idade = encontrar_coluna(colunas, ["Age", "Idade"])
    coluna_valor = encontrar_coluna(colunas, ["Value", "Market Value", "Price", "Value(€)"])

    print("\n" + "=" * 60)
    print("COLUNAS USADAS")
    print("=" * 60)
    print("Overall:", coluna_overall)
    print("Idade:", coluna_idade)
    print("Valor:", coluna_valor)

    colunas_numericas = []

    if coluna_overall is not None:
        colunas_numericas.append(coluna_overall)

    if coluna_idade is not None:
        colunas_numericas.append(coluna_idade)

    estatisticas = mostrar_estatisticas(dados, colunas_numericas)

    filtros = {}

    # filtro 1
    if coluna_overall is not None:
        lista1 = []

        for jogador in dados:
            overall = converter_numero(jogador.get(coluna_overall, ""))

            if overall is not None and overall > 85:
                lista1.append(jogador)

        filtros["Jogadores com Overall acima de 85"] = lista1
        mostrar_filtro("Jogadores com Overall acima de 85", lista1)

    # filtro 2
    if coluna_overall is not None and coluna_idade is not None:
        lista2 = []

        for jogador in dados:
            overall = converter_numero(jogador.get(coluna_overall, ""))
            idade = converter_numero(jogador.get(coluna_idade, ""))

            if overall is not None and idade is not None:
                if overall > 80 and idade < 23:
                    lista2.append(jogador)

        filtros["Jogadores jovens promissores"] = lista2
        mostrar_filtro("Jogadores jovens promissores", lista2)

    # filtro 3
    if coluna_valor is not None:
        lista3 = []

        for jogador in dados:
            valor = converter_numero(jogador.get(coluna_valor, ""))

            if valor is not None and valor > 50000000:
                lista3.append(jogador)

        filtros["Jogadores com valor acima de 50 milhões"] = lista3
        mostrar_filtro("Jogadores com valor acima de 50 milhões", lista3)

    # bônus
    if coluna_overall is not None:
        filtro_interativo(dados, coluna_overall)

    gerar_relatorio(dados, colunas, estatisticas, filtros)


if __name__ == "__main__":
    main()