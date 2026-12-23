from turtle import pd
import pandas 
from pathlib import Path


arquivo = Path(__file__).resolve().parent / 'Online Retail.xlsx'
df = pandas.read_excel(arquivo)
#selecionando apenas as colunas que serão utilizadas
colunas = ['CustomerID', 'InvoiceDate', 'InvoiceNo', 'Quantity', 'UnitPrice']
df_limpo = df[colunas].copy()

#removendo linhas com valores nulos
df_limpo = df_limpo.dropna(subset=['CustomerID'])
df_limpo = df_limpo[df_limpo['Quantity'] > 0]
df_limpo = df_limpo[df_limpo['UnitPrice'] > 0]

#calcula o total de cada item
df_limpo['Total'] = df_limpo['Quantity'] * df_limpo['UnitPrice']


# Garante que InvoiceDate está no formato de data (datetime)
df_limpo['InvoiceDate'] = pandas.to_datetime(df_limpo['InvoiceDate'])

# Define a data_referência como o dia seguinte à maior data do dataset
data_referencia = df_limpo['InvoiceDate'].max() + pandas.Timedelta(days=1)

# Agrupar por CustomerID e calcular Recência, Frequência e Valor
rfm = df_limpo.groupby('CustomerID').agg(
    Recencia=('InvoiceDate', lambda x: (data_referencia - x.max()).days),
    Frequencia=('InvoiceNo', 'nunique'),
    Valor=('Total', 'sum')
).reset_index()



# Dividir em 3 faixas (tercis): 1 = pior, 3 = melhor

rfm['R_score'] = pandas.qcut(rfm['Recencia'].rank(method='first'), q=3, labels=[3, 2, 1]).astype(int)
rfm['F_score'] = pandas.qcut(rfm['Frequencia'].rank(method='first'), q=3, labels=[1, 2, 3]).astype(int)
rfm['V_score'] = pandas.qcut(rfm['Valor'].rank(method='first'), q=3, labels=[1, 2, 3]).astype(int)

def classificar_cliente(row):
    r, f, v = row['R_score'], row['F_score'], row['V_score']
    
    # Campeão: topo em Frequência e Valor, e boa Recência
    if f == 3 and v == 3 and r >= 2:
        return 'Campeão'
    
    # Hibernando: há muito tempo sem comprar (R=1) e gasto/frequência fracos
    elif r == 1 and f <= 2 and v <= 2:
        return 'Hibernando'
    
    # Promissor: comprou recentemente (R=3) ou já tem boa frequência/valor 
    elif r == 3 or (f >= 2 and v >= 2):
        return 'Promissor'
    
    # Regular: o restante (meio-termo)
    else:
        return 'Regular'
rfm['segmento'] = rfm.apply(classificar_cliente, axis=1)

pasta_dados = Path(__file__).resolve().parent / 'dados'
pasta_dados.mkdir(exist_ok=True)

rfm.to_excel(pasta_dados / 'rfm_segmentado.xlsx', index=False)
print(rfm['Valor'].sum())
print("segmentação concluída e salva em 'dados/rfm_segmentado.xlsx'")