import pandas as pd
import sqlite3
from flask import Flask, jsonify
import requests
import json

PATH_METRICS_JSON = '../data/processed/metrics.json'


def create_metrics():

    dataset_ecommerce = pd.read_csv('../data/raw/Ecommerce_Sales_Data_2024_2025.csv', parse_dates=['Order Date'])

    amount_day = dataset_ecommerce.groupby('Order Date').size().sort_index(ascending=False)
    amount_day.index = amount_day.index.astype(str)

    top_ten_categories = dataset_ecommerce.groupby('Product Name')['Quantity'].sum().sort_values(ascending=False).head(10)

    fifteen_customer_frequent = dataset_ecommerce.value_counts('Customer Name').sort_values(ascending=False).head(15)

    region_more_sales_2025 = dataset_ecommerce[(dataset_ecommerce['Order Date'] >= '2025-01-01') &
                                               (dataset_ecommerce['Order Date'] <= '2025-12-31')].value_counts('Region')

    region_more_sales_2024 = dataset_ecommerce[(dataset_ecommerce['Order Date'] >= '2024-01-01') &
                                               (dataset_ecommerce['Order Date'] <= '2024-12-31')].value_counts('Region')

    region_more_sales_2023 = dataset_ecommerce[(dataset_ecommerce['Order Date'] >= '2023-01-01') &
                                               (dataset_ecommerce['Order Date'] <= '2023-12-31')].value_counts('Region')

    data = {}
    data['amount_day'] = amount_day.to_dict()
    data['top_ten_categories'] = top_ten_categories.to_dict()
    data['fifteen_customer_frequent'] = fifteen_customer_frequent.to_dict()
    data['region_more_sales_2025'] = region_more_sales_2025.to_dict()
    data['region_more_sales_2024'] = region_more_sales_2024.to_dict()
    data['region_more_sales_2023'] = region_more_sales_2023.to_dict()

    with open(PATH_METRICS_JSON, 'w', encoding='utf-8') as metrics_json_save:

        json.dump(data, metrics_json_save, ensure_ascii=False, indent=4)


def connection_db():
    conn = sqlite3.connect('mini_inbox.db')
    conn.row_factory = sqlite3.Row
    return conn


ecommerce = Flask(__name__)


@ecommerce.route('/tickets', methods=['GET'])
def get_tickets():

    conn = connection_db()
    response_db_tickets = conn.execute('SELECT * FROM Tickets').fetchall()
    conn.close()

    response = [dict(response) for response in response_db_tickets]

    return jsonify(response)


@ecommerce.route('/tickets/<int:id>', methods=['PATCH'])
def update_tickets(id):

    N8N_WEBHOOK = 'https://gabrieldesenvolvedor.app.n8n.cloud/webhook-test/b3ffeeca-ee5e-479c-874d-da539ee41e6d'

    conn = connection_db()
    conn.execute('UPDATE Tickets SET status = ? WHERE id = ?', ('closed', id))
    conn.commit()

    response_db = conn.execute(f'SELECT * FROM Tickets WHERE id = {id}')
    response_webhook = [dict(response) for response in response_db]
    conn.close()

    requests.post(N8N_WEBHOOK, json=response_webhook)

    return jsonify({'data': 'Status atualizado para closed, com sucesso!'})


@ecommerce.route('/metrics', methods=['GET'])
def get_metrics():

    with open(PATH_METRICS_JSON, 'r', encoding='utf-8') as return_metrics:

        response_metrics = json.loads(return_metrics.read())

    return jsonify(response_metrics)


if __name__ == '__main__':
    create_metrics()
    ecommerce.run(host='0.0.0.0', port=5000)
