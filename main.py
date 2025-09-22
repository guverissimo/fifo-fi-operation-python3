from service.queue import Queue

op = [
    {"operation": "buy", "unitCost": 10, "quantity": 100},
    {"operation": "buy", "unitCost": 15, "quantity": 50},
    {"operation": "sell", "unitCost": 20, "quantity": 120}
]

fila = Queue(op)

print(fila)