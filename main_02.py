arquivo = open("produtos_raw.csv", "r", encoding="utf-8")
normalizados = open("produtos_normalized.csv", "w", encoding="utf-8")
arquivo.readline() # pula a primeira linha

ancoragem = []
eletronicos = []
propulsao = []
total_lidas = 0
normalizados.write("name,price,code,actual_category\n")
for linha in arquivo.readlines():
    total_lidas += 1
    linha_atual = linha.lower().strip().split(",")

    preco_float = linha_atual[1].replace("r$", "")

    produto = {}

    produto["nome"] = linha_atual[0]
    produto["preco"] = float(preco_float)
    produto["codigo"] = int(linha_atual[2])

    if produto["codigo"] <= 50:
        nomes = [p["nome"] for p in eletronicos]
        if produto["nome"] not in nomes:
            produto["categoria"] = "eletrônicos"
            eletronicos.append(produto)
            normalizados.write(f"{produto['nome']},{produto['preco']},{produto['codigo']},{produto['categoria']}\n")

    elif produto["codigo"] > 50 and produto["codigo"] <= 100:
        nomes = [p["nome"] for p in propulsao]
        if produto["nome"] not in nomes:
            produto["categoria"] = "propulsão"
            propulsao.append(produto)
            normalizados.write(f"{produto['nome']},{produto['preco']},{produto['codigo']},{produto['categoria']}\n")

    elif produto["codigo"] > 100:
        nomes = [p["nome"] for p in ancoragem]
        if produto["nome"] not in nomes:
            produto["categoria"] = "ancoragem"
            ancoragem.append(produto)
            normalizados.write(f"{produto['nome']},{produto['preco']},{produto['codigo']},{produto['categoria']}\n")

    linha_atual.pop(0)

arquivo.close()
normalizados.close()

print(f"Linhas lidas: {total_lidas}\nEletronicos: {len(eletronicos)}\nPropulsaos: {len(propulsao)}"
      f"\nAncoragem: {len(ancoragem)}")
print(f"Duplicadas: {total_lidas-len(eletronicos)-len(propulsao)-len(ancoragem)}")




