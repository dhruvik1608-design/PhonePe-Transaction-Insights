import os
import json
import sqlite3
from database import create_connection

def parse_aggregated_transaction(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "aggregated", "transaction", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    for item in data['data']['transactionData']:
                        name = item['name']
                        count = item['paymentInstruments'][0]['count']
                        amount = item['paymentInstruments'][0]['amount']
                        cursor.execute("INSERT INTO aggregated_transaction VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), name, count, amount))
    conn.commit()

def parse_aggregated_user(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "aggregated", "user", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    reg_users = data['data']['aggregated']['registeredUsers']
                    app_opens = data['data']['aggregated']['appOpens']
                    brand_data = data['data']['usersByDevice']
                    if brand_data:
                        for brand in brand_data:
                            cursor.execute("INSERT INTO aggregated_user VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                                           (state, int(year), int(quarter), reg_users, app_opens, brand['brand'], brand['count'], brand['percentage']))
                    else:
                        cursor.execute("INSERT INTO aggregated_user VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), reg_users, app_opens, None, None, None))
    conn.commit()

def parse_aggregated_insurance(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "aggregated", "insurance", "country", "india", "state")
    if not os.path.exists(path): return
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    if 'transactionData' in data['data'] and data['data']['transactionData']:
                        for item in data['data']['transactionData']:
                            name = item['name']
                            count = item['paymentInstruments'][0]['count']
                            amount = item['paymentInstruments'][0]['amount']
                            cursor.execute("INSERT INTO aggregated_insurance VALUES (?, ?, ?, ?, ?, ?)",
                                           (state, int(year), int(quarter), name, count, amount))
    conn.commit()

def parse_map_map(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "map", "transaction", "hover", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    for item in data['data']['hoverDataList']:
                        name = item['name']
                        count = item['metric'][0]['count']
                        amount = item['metric'][0]['amount']
                        cursor.execute("INSERT INTO map_map VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), name, count, amount))
    conn.commit()

def parse_map_user(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "map", "user", "hover", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    for district, metrics in data['data']['hoverData'].items():
                        cursor.execute("INSERT INTO map_user VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), district, metrics['registeredUsers'], metrics['appOpens']))
    conn.commit()

def parse_map_insurance(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "map", "insurance", "hover", "country", "india", "state")
    if not os.path.exists(path): return
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    for item in data['data']['hoverDataList']:
                        name = item['name']
                        count = item['metric'][0]['count']
                        amount = item['metric'][0]['amount']
                        cursor.execute("INSERT INTO map_insurance VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), name, count, amount))
    conn.commit()

def parse_top_map(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "top", "transaction", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    # Districts
                    for item in data['data']['districts']:
                        cursor.execute("INSERT INTO top_map VALUES (?, ?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['entityName'], 'district', item['metric']['count'], item['metric']['amount']))
                    # Pincodes
                    for item in data['data']['pincodes']:
                        cursor.execute("INSERT INTO top_map VALUES (?, ?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['entityName'], 'pincode', item['metric']['count'], item['metric']['amount']))
    conn.commit()

def parse_top_user(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "top", "user", "country", "india", "state")
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    # Districts
                    for item in data['data']['districts']:
                        cursor.execute("INSERT INTO top_user VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['name'], 'district', item['registeredUsers']))
                    # Pincodes
                    for item in data['data']['pincodes']:
                        cursor.execute("INSERT INTO top_user VALUES (?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['name'], 'pincode', item['registeredUsers']))
    conn.commit()

def parse_top_insurance(base_path, conn):
    cursor = conn.cursor()
    path = os.path.join(base_path, "top", "insurance", "country", "india", "state")
    if not os.path.exists(path): return
    for state in os.listdir(path):
        state_path = os.path.join(path, state)
        for year in os.listdir(state_path):
            year_path = os.path.join(state_path, year)
            for file in os.listdir(year_path):
                quarter = file.split(".")[0]
                with open(os.path.join(year_path, file), "r") as f:
                    data = json.load(f)
                    # Districts
                    for item in data['data']['districts']:
                        cursor.execute("INSERT INTO top_insurance VALUES (?, ?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['entityName'], 'district', item['metric']['count'], item['metric']['amount']))
                    # Pincodes
                    for item in data['data']['pincodes']:
                        cursor.execute("INSERT INTO top_insurance VALUES (?, ?, ?, ?, ?, ?, ?)",
                                       (state, int(year), int(quarter), item['entityName'], 'pincode', item['metric']['count'], item['metric']['amount']))
    conn.commit()

def clear_db(conn):
    cursor = conn.cursor()
    tables = [
        "aggregated_transaction", "aggregated_user", "aggregated_insurance",
        "map_map", "map_user", "map_insurance",
        "top_map", "top_user", "top_insurance"
    ]
    for table in tables:
        cursor.execute(f"DELETE FROM {table}")
    conn.commit()

def run_etl():
    base_path = "pulse_data/data"
    conn = create_connection()
    if conn:
        print("Starting ETL...")
        clear_db(conn)
        print("Database cleared.")
        parse_aggregated_transaction(base_path, conn)
        print("Aggregated Transaction done.")
        parse_aggregated_user(base_path, conn)
        print("Aggregated User done.")
        parse_aggregated_insurance(base_path, conn)
        print("Aggregated Insurance done.")
        parse_map_map(base_path, conn)
        print("Map Map done.")
        parse_map_user(base_path, conn)
        print("Map User done.")
        parse_map_insurance(base_path, conn)
        print("Map Insurance done.")
        parse_top_map(base_path, conn)
        print("Top Map done.")
        parse_top_user(base_path, conn)
        print("Top User done.")
        parse_top_insurance(base_path, conn)
        print("Top Insurance done.")
        conn.close()
        print("ETL process completed successfully.")


if __name__ == "__main__":
    run_etl()
