# %%        
"""1.1 Crie variáveis para nome do produto, preço unitário 
(float) e quantidade (int). 
Imprima "3 x Caderno = R$ 59.70" usando f-string."""

nome_produto = "Caderno"
preco_unit_produto = 19.9
quantidade_produto = 3
total_produto = quantidade_produto * preco_unit_produto

print(f"{quantidade_produto} x {nome_produto} = R$ {total_produto:.2f}")

# %%
"""1.2 Um sistema guardou a nota "8,5" com vírgula.
 Converta para float e some 1 ponto."""

nota_produto = "7,5"
nota_produto = float(nota_produto.replace(",", ".")) + 1
print(nota_produto)

# %%
"""1.3 Dado um total de 135 minutos de vídeo, 
mostre no formato "2h15min" usando // e %."""

minutos = 135
print(f"{minutos // 60}h{minutos % 60}min")
# %%
