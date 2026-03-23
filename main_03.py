import json
total = 0
csv_arquivo = open("custos_importacao.csv", "w", encoding="utf-8")
# tranforma num dicionário ou lista
with open('custos_importacao.json', 'r', encoding='utf-8') as json_file:
    dados = json.load(json_file)

    csv_arquivo.write("product_id,product_name,category,start_date,usd_price\n")

    for item in dados:
        for historico in item["historic_data"]:
            linha = f"{item["product_id"]}, {item["product_name"]}, {item["category"]}, {historico["start_date"]}, {historico["usd_price"]}"
            csv_arquivo.write(f"{linha}\n")
        total += 1

csv_arquivo.close()
print(total)