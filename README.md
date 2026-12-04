# Automação de notas

Script em Python que lê várias notas em XML e junta tudo em uma planilha que abre no Excel. Evita copiar os dados nota por nota.

Os dados são fictícios e o formato do XML é simplificado (não é o padrão oficial da NFS-e).

## Como rodar

Precisa do Python 3. Não precisa instalar bibliotecas.

```bash
python automacao.py
```

Saída com as notas de exemplo:

```
4 notas lidas
Total: R$ 1340,50
Planilha criada: planilha.csv
```

## Como usar com outras notas

Coloque os arquivos `.xml` na pasta `notas`, no mesmo formato dos exemplos, e rode de novo.
