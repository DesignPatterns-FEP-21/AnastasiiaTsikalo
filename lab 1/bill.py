class Bill:
    def __init__(self, customer):
        self.customer = customer
        self.totalAmount = 0.0
    
    def add_charge(self, amount):
        self.totalAmount += amount

    def get_total(self):
        return self.totalAmount