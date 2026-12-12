class MaxOrdersExceeded(Exception):
    pass

class DeliveryAgent:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.orders = []

    def assign_order(self, order_id):
        if len(self.orders) >= 5:
            raise MaxOrdersExceeded("Maximum 5 orders allowed")

        self.orders.append(order_id)

        print("Order Assigned:", order_id)

        f = None

        try:
            f = open("agents_log.txt", "a")
            f.write(self.name + " - " + order_id + " Assigned\n")

        except OSError:
            print("File Error")

        finally:
            if f is not None:
                f.close()

class SeniorAgent(DeliveryAgent):
    def __init__(self, name, phone, score):
        super().__init__(name, phone)
        self.performance_score = float(score)

    def assign_order(self, order_id):
        print("Performance Score:", self.performance_score)
        super().assign_order(order_id)

a = DeliveryAgent("Rahul", "9876543210")
b = SeniorAgent("Amit", "9876543211", 9.5)

while True:
    print("\n1. Normal Agent")
    print("2. Senior Agent")
    print("3. Exit")

    ch = input("Enter choice: ")

    if ch == "3":
        break

    if ch == "1":
        agent = a

    elif ch == "2":
        agent = b

    else:
        print("Invalid Choice")
        continue

    order_id = input("Enter Order ID: ")

    try:
        agent.assign_order(order_id)

    except MaxOrdersExceeded as e:

        print("Error:", e)

        f = None

        try:
            f = open("agents_log.txt", "a")
            f.write("Error: " + str(e) + "\n")

        except OSError:
            print("File Error")

        finally:
            if f is not None:
                f.close()


print("Program Completed")
