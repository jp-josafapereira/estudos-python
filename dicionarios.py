produto = {"nome": "arroz", "preco": 22, "quantidade": 5}

print(produto["nome"])
print(produto["preco"])
print(produto["quantidade"])

produtos = [
    {"nome": "arroz", "preco": 22},
    {"nome": "feijão", "preco": 8},
    {"nome": "cafe", "preco": 18}
]

for produto in produtos:
    print(produto["nome"], produto["preco"])
    
