# Lista de veículos
veiculos = [
    {"marca": "Hyundai", "modelo": "HB20", "preco": 75000, "ano": 2022},
    {"marca": "Nissan", "modelo": "Kicks", "preco": 115000, "ano": 2023},
    {"marca": "Renault", "modelo": "Kwid", "preco": 55000, "ano": 2021},
    {"marca": "Fiat", "modelo": "Argo", "preco": 80000, "ano": 2022},
    {"marca": "Jeep", "modelo": "Compass", "preco": 165000, "ano": 2024}
]

# Exibindo todos os veículos
print("Veículos cadastrados:")
for v in veiculos:
    print(f"{v['marca']} {v['modelo']} - {v['preco']}")

# Calculando preço médio
total_preco = sum(v["preco"] for v in veiculos)
preco_medio = total_preco / len(veiculos)
print(f"\nPreço médio dos veículos: {int(preco_medio)}")

# Veículos acima da média
print("Veículos acima da média:")
for v in veiculos:
    if v["preco"] > preco_medio:
        print(f"{v['marca']} {v['modelo']} - {v['preco']}")