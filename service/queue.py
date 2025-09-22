from collections import deque
from models.operation import Operation
from decimal import Decimal
from enums.operation_enum import OperationEnum

class Queue():
    def __init__(self, operations: list[None] = None):
        self.operations = deque()

        if operations == None:
            return None
        
        for op in operations:
            operation = Operation(operation=OperationEnum(op['operation']),
                                  unit_cost=op['unitCost'],
                                  quantity=op['quantity'])
            self.enqueue(operation)

    def enqueue(self, operation: Operation):
        "Adicionar a operação na Fila"
        if operation.operation == OperationEnum.BUY:
            self.operations.append(operation)
        else:
            lucro = self.process_sell(operation.unit_cost, operation.quantity)
            print(f"Lucro da venda: R$ {lucro:.2f}")
    
    def process_sell(self, sell_price: Decimal, sell_quantity: int):
        "Calcular o lucro da venda consumindo as ordens de compra"
        total_profit = Decimal('0')
        remain = sell_quantity

        while remain > 0:
            if self.is_empty():
                return "No asset to sell"
    
            order = self.operations[0]

            if remain >= order.quantity:
                profit = (sell_price - order.unit_cost) * order.quantity
                total_profit += profit
                remain -= order.quantity
                self.operations.popleft()
            else:
                profit = (sell_price - order.unit_cost) * remain
                total_profit += profit
                self.operations[0].quantity -= remain
                remain = 0

        return total_profit
    
    def dequeue(self) -> Operation:
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.operations.popleft()

    def peek(self) -> Operation:
        return self.operations[0] if not self.is_empty() else None
    
    def is_empty(self) -> bool:
        return len(self.operations) == 0
    
    def size(self) -> int:
        return len(self.operations)

    def __repr__(self):
        return f"Queue({list(self.operations)})"