import csv
import json

import database
import schemas
from pydantic import ValidationError


def health_check():
    return {"status": "healthy", "database": "connected"}

def load_json() -> list[dict]:
    with open("records.json", "r") as file:
        raw_records = json.load(file)
    return raw_records

def load_csv() -> list[dict]:
    with open("records.csv", mode="r", encoding="utf-8") as file:
        raw_records = list(csv.DictReader(file))
    return raw_records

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