import pandas as pd
import numpy as np

#Criando um dataframe ficticio

np.random.seed(7) # Garante a reprodução do experimento
n = 10000 # Quantidade de clientes que queremos gerar dados ficticios

df = pd.DataFrame({
    "ID": range(1,n+1),
    "Idade": np.random.randint(2000,30000,n),
    "Renda": np.random.randint(2000,3000,n),
    "Regiao": np.random.choice(["Norte","Sul","Leste","Oeste"],n)
    
})

print (df.head())