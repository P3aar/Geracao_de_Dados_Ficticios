from time import strftime

import pandas as pd
import random
from faker import Faker

Faker = Faker('pt_BR')

dados_pessoas = []

for _ in range(10):
    nome = Faker.name()
    cpf = Faker.cpf()
    idade = random.randint(18, 60)
    data = Faker.date_of_birth(minimum_age=idade, maximum_age=idade),strftime("%d%m%y")
    endereco = Faker.address()
    estado = Faker.state()
    pais = 'Brasil'

    pessoa = {
        'nome': nome,
        'cpf': cpf,
        'idade': idade,
        'data': data,
        'endereco': endereco,
        'estado': estado,
        'pais': pais
    }

    dados_pessoas.append(pessoa)

df_pessoas = pd.DataFrame(dados_pessoas)
print(df_pessoas)

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)

print(df_pessoas.to_string())

df_pessoas.to_csv('clientes.csv')