class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item_name, quantity):
        self.inventory[item_name] = quantity

    def view_inventory(self):
        return self.inventory

    def checkStockLevel(self, item_name):
        return self.inventory.get(item_name, 0)

    def alertLowStock(self, item_name):
        stock = self.inventory.get(item_name, 0)
        if stock < 5:
            return f"Alert: {item_name} is low on stock!"
        return f"{item_name} stock level is sufficient."


tracker = InventoryTracker()
tracker.add_item("Apples", 3)
print(tracker.view_inventory())
print("Stock level for Apples:", tracker.checkStockLevel("Apples"))
print(tracker.alertLowStock("Apples"))