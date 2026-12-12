class DeliveryPartner:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def assign_order(self):
        print("Order assigned to", self.name)

class SeniorPartner(DeliveryPartner):
    def __init__(self, name, phone, score):
        super().__init__(name, phone)
        self.score = score

    def assign_order(self):
        print("Order assigned to", self.name)

        f= open("score.txt", "a") 
        f.write(str(self.score) + "\n")
        f.close()

        print("Score saved in file")


p1 = DeliveryPartner("Rahul", "9876543210")
p2 = SeniorPartner("Amit", "9876501234", 95)

p1.assign_order()
p2.assign_order()