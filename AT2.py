def calcular_financiamento(preco, entrada, parcelas):
    """
    Calcula o valor da parcela de um financiamento com juros simples.
    """
    taxa = 0.015  # 1,5% ao mês
    valor_financiado = preco - entrada
    valor_total = valor_financiado * (1 + taxa * parcelas)
    parcela = valor_total / parcelas
    return parcela

# Lista de veículos
veiculos = [
    {"marca": "Hyundai", "modelo": "HB20", "preco": 75000, "ano": 2022},
    {"marca": "Nissan", "modelo": "Kicks", "preco": 115000, "ano": 2023},
    {"marca": "Renault", "modelo": "Kwid", "preco": 55000, "ano": 2021},
    {"marca": "Fiat", "modelo": "Argo", "preco": 80000, "ano": 2022},
    {"marca": "Jeep", "modelo": "Compass", "preco": 165000, "ano": 2024}
]

# Exibe os veículos disponíveis
print("Veículos disponíveis:")
for i, veiculo in enumerate(veiculos):
    print(f"{i+1}. {veiculo['marca']} {veiculo['modelo']} ({veiculo['ano']}) - R$ {veiculo['preco']}")

# Solicita que o usuário escolha um veículo
escolha = int(input("Escolha o número do veículo que deseja financiar: "))
if escolha < 1 or escolha > len(veiculos):
    print("Escolha inválida.")
else:
    veiculo_escolhido = veiculos[escolha - 1]
    preco_veiculo = veiculo_escolhido["preco"]

    # Solicita dados do financiamento
    entrada = float(input("Digite o valor da entrada: "))
    parcelas = int(input("Digite o número de parcelas: "))

    # Valida número de parcelas
    if parcelas > 72:
        print("Número máximo de parcelas é 72.")
    else:
        valor_parcela = calcular_financiamento(preco_veiculo, entrada, parcelas)
        print(f"Valor da parcela: R$ {valor_parcela:.2f}")