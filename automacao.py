# Lê as notas em XML da pasta "notas" e junta tudo em uma planilha CSV.

import csv
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation
from pathlib import Path

PASTA_DO_PROJETO = Path(__file__).parent
PASTA_NOTAS = PASTA_DO_PROJETO / "notas"
PLANILHA = PASTA_DO_PROJETO / "planilha.csv"


def ler_nota(arquivo):
    nota = ET.parse(arquivo).getroot()
    return {
        "numero": nota.findtext("numero", "").strip(),
        "data": nota.findtext("data", "").strip(),
        "cliente": nota.findtext("cliente", "").strip(),
        "servico": nota.findtext("servico", "").strip(),
        "valor": Decimal(nota.findtext("valor", "").strip()),
    }


def formatar_valor(valor):
    # 1500.5 vira 1500,50 (o Excel em português usa vírgula)
    return f"{valor:.2f}".replace(".", ",")


def salvar_planilha(notas, destino):
    colunas = ["numero", "data", "cliente", "servico", "valor"]
    with open(destino, "w", newline="", encoding="utf-8-sig") as arquivo:
        planilha = csv.DictWriter(arquivo, fieldnames=colunas, delimiter=";")
        planilha.writeheader()
        for nota in notas:
            planilha.writerow({**nota, "valor": formatar_valor(nota["valor"])})


def main():
    notas = []
    total = Decimal("0")

    for arquivo in sorted(PASTA_NOTAS.glob("*.xml")):
        try:
            nota = ler_nota(arquivo)
        except (ET.ParseError, InvalidOperation):
            print(f"Não consegui ler: {arquivo.name}")
            continue
        notas.append(nota)
        total += nota["valor"]

    if not notas:
        print("Nenhuma nota encontrada na pasta 'notas'.")
        return

    salvar_planilha(notas, PLANILHA)
    print(f"{len(notas)} notas lidas")
    print(f"Total: R$ {formatar_valor(total)}")
    print(f"Planilha criada: {PLANILHA.name}")


if __name__ == "__main__":
    main()
