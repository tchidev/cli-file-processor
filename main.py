
#     1. Ler arquivos `.csv` e `.json` de entrada.
#     2. Validar cada registro usando schemas Pydantic v2 (descartando ou logando linhas inválidas).
#     3. Persistir o resumo consolidado em um banco SQLite local.
#   * **Aprendizado:** I/O de arquivos, tratamento de exceções, validação rígida e manipulação de SQLite.


import csv
import json

import database
import schemas
from pydantic import ValidationError

# PASSOS    
# 1 health check() - checa a saúde da aplicação
# 2 devo usar o with open para abrir o arquivo e garantir que ele seja fechado corretamente após a leitura.


def health_check():
    return {"status": "healthy", "database": "connected"}

# Read json
# list[dict] é a forma de anotar uma lista de dicionários em Python 3.9+.
def load_json() -> list[dict]:
    with open("records.json", "r") as file:
        raw_records = json.load(file)
    return raw_records


# Read csv files
# list[dict] é a forma de anotar uma lista de dicionários em Python 3.9+.
def load_csv() -> list[dict]:
    with open("records.csv", mode="r", encoding="utf-8") as file:
        raw_records = list(csv.DictReader(file))
    return raw_records

# Loop validations
# Valida cada registro da lista de registros brutos.
# List[dict] e tuple[list[schemas.Order], int] são anotações de tipo que indicam que a função recebe uma lista de dicionários e retorna uma tupla contendo uma lista de objetos Order validados e um inteiro representando a contagem de registros inválidos.
def validation(raw_records: list[dict]) -> tuple[list[schemas.Order], int]:
    valid_records = []
    invalid_count = 0

    for record in raw_records:
        try:
            item = schemas.Order.model_validate(record)
            valid_records.append(item)

        except ValidationError as e:
            print(f"Erro de validação no registro {record.get('order_id')}: {e}")
            invalid_count += 1

    return valid_records, invalid_count

        
if __name__ == "__main__":
    json_raw = load_json()
    csv_raw = load_csv()
    database.init_db()  # Inicializa o banco de dados (cria tabelas se necessário)
    all_raw_orders = json_raw + csv_raw

    valid_orders, total_invalid = validation(all_raw_orders)

    print(f"Total processed: {len(all_raw_orders)}")
    print(f"Valid orders:   {len(valid_orders)}")
    print(f"Invalid orders: {total_invalid}")
    database.save_record(len(all_raw_orders), len(valid_orders), total_invalid)