class Customer:
    def __init__(self, ID, name, age, operators, bill, limitingAmount, current_operator_index=0):
        self.ID = ID
        self.name = name
        self.age = age
        self.operators = operators  
        self.bill = bill 
        self.limitingAmount = limitingAmount
        self.current_operator_index = current_operator_index

    def get_current_operator(self):
        return self.operators[self.current_operator_index]
    

    def switch_operator(self, operator_index):
        if 0 <= operator_index < len(self.operators):
            old_operator = self.get_current_operator()
            self.current_operator_index = operator_index
            new_operator = self.get_current_operator()
            print(f"{self.name} switch from {old_operator.name} to {new_operator.name}")
        else: 
            print(f"Wrong operator's index. Available indexes: 0-{len(self.operators)-1}")

    
    def show_available_operators(self):
        print(f"\nAvailable operators for {self.name}:")
        for i, operator in enumerate(self.operators):
            current_mark = " ← Current" if i == self.current_operator_index else ""
            print(f"{i}. {operator.name} {current_mark}")

    def talk(self, minute, other, operator_index=None):
        operator = self._get_operator_for_use(operator_index)
        cost = operator.calculate_talking_cost(minute, self)  
        self.bill.add_charge(cost)  
        print(f"{self.name} talks with {other.name} {minute} min. through {operator.name}. Cost: {cost:.2f} hrn")

    def message(self, quantity, other, operator_index=None):
        operator = self._get_operator_for_use(operator_index)
        cost = operator.calculate_message_cost(quantity, self, other) 
        self.bill.add_charge(cost) 
        print(f"{self.name} send {quantity} messages to {other.name} through {operator.name}. Cost: {cost:.2f} hrn")

    def connection(self, amount, operator_index=None):
        operator = self._get_operator_for_use(operator_index)
        cost = operator.calculate_network_cost(amount, self) 
        self.bill.add_charge(cost) 
        print(f"{self.name} uses {amount} MB of internet through {operator.name}. Cost: {cost:.2f} hrn")

    def _get_operator_for_use(self, operator_index):
        if operator_index is None:
            return self.get_current_operator()
        elif 0 <= operator_index < len(self.operators):
            return self.operators[operator_index]
        else:
            print(f"Wrong operator's index. Using current: {self.get_current_operator().name}")
            return self.get_current_operator()

    def get_age(self):
        return self.age
    
    def set_age(self, age):
        self.age = age

    def get_operators(self):
        return self.operators
    
    def set_operators(self, operators):
        self.operators = operators

    def get_bill(self):
        return self.bill
    
    def set_bill(self, bill):
        self.bill = bill