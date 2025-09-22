from decimal import Decimal
from enums.operation_enum import OperationEnum

class Operation():
    def __init__(self, operation: OperationEnum, unit_cost: Decimal, quantity: int):
        self._operation = operation
        self._unit_cost = unit_cost
        self._quantity = quantity

    @property
    def operation(self):
        return self._operation
    
    @property
    def unit_cost(self):
        return self._unit_cost
    
    @property
    def quantity(self):
        return self._quantity
    
    @quantity.setter
    def quantity(self, quantity: int):
        self._quantity = quantity
    
    def __repr__(self):
        return f"Operation({self.operation.value}, {self.unit_cost}, {self.quantity})"