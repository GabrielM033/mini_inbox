# Mini inbox

Sistema responsável por gerenciar e controlar tickets abertos, além de acompanhar métricas referentes aos e-commerces no período de 2023 a 2025. Possui integração com o n8n, permitindo que, ao atualizar o status de um ticket para closed via API, o n8n seja notificado por meio de um webhook.

## Tecnologia e bibliotecas

- [Python 3.11](https://www.python.org/downloads/release/python-3110/)
- Pandas
- Flask
- Requests
- SQLite

## Instalações
Para instalar as bibliotecas e frameworks necessários, execute o comando abaixo:

```bash
pip install -r requirements.txt
```

## Docker
Para executar o projeto utilizando o Docker, basta usar o comando abaixo:

```bash
./run.sh
```

## Observações

Durante a execução do sistema via Docker, serão disponibilizados dois hosts: um para o MiniInbox e outro para o n8n.

MiniInbox: http://localhost:5000
end-points: 
- /tickets (GET - Retorna todos os tickets criados na base do sistema)
- /tickets/id (PATCH - Atualiza o status do ticket para closed e faz um POST no webhook do n8n notificando)
- /metrics (GET - Retorna as metricas do e-commerce, onde possuí as métricas de: "amount_day", "top_ten_categories", "fifteen_customer_frequent", "region_more_sales_2025, 2024 e 2023")

n8n: http://localhost:5678

- Basta informar o end-point desejado dentro do n8n, no node "GET Tickets" e aguardar o processo do Workflow.
- Fluxo: Webhook recebe um POST da API -> Faz uma validação no Httpbin -> Requisição no Mini Inbox que está em execução no Docker.