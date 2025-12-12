class Operator:
    def __init__(self, ID, name, talkingCharge, messageCost, networkCharge, discountRate):
        self.ID = ID
        self.name = name
        self.talkingCharge = talkingCharge 
        self.messageCost = messageCost     
        self.networkCharge = networkCharge 
        self.discountRate = discountRate   

    def calculate_talking_cost(self, minute, customer):
        cost = minute * self.talkingCharge
        cost *= (1 - self.discountRate / 100) 
        return cost
    
    def calculate_message_cost(self, quantity, customer, other):
        cost = quantity * self.messageCost
        cost *= (1 - self.discountRate / 100)  
        return cost
    
    def calculate_network_cost(self, amount, customer):
        cost = amount * self.networkCharge
        cost *= (1 - self.discountRate / 100) 
        return cost
        
    def __str__(self):
        return f"{self.name} (ID:{self.ID})"