# %%
"""2.1 Limpe o e-mail " Fulano@Email.COM " 
deixando sem espaços e em minúsculas."""

email = " Fulano@Email.COM "
email_limpo = email.strip().lower()

print(email_limpo)

# %%
"""2.2 Do CPF "123.456.789-09", tire pontos e traço
 e confira se sobrou só número com isdigit()."""
cpf = "123.456.789-09"
cpf_limpo = cpf.replace(".", "").replace("-", "")
print(cpf_limpo)
print(cpf_limpo.isdigit())

# %%
"""2.3 Da linha "joao;SP;1500" separe nome, estado e salário.
 Imprima "Joao (SP) ganha R$ 1500.00"."""

registro = "joao;SP;1500"
nome, uf, salario = registro.split(";")
salario = float(salario)
print(f"{nome.title()} ({uf}) ganha R$ {salario:.2f}")

# %%
