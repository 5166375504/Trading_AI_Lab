class OrderManager:

    def __init__(self):
        self.order_id = 1

    def create_order(self):
        print(f"Creando orden #{self.order_id}")

    def send_order(self):
        print("Orden enviada al broker.")


if __name__ == "__main__":
    order = OrderManager()
    order.create_order()
    order.send_order()