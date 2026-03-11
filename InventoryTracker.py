class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item_name, quantity):
        self.inventory[item_name] = quantity

    def view_inventory(self):
        return self.inventory


tracker = InventoryTracker()
tracker.add_item("Apples", 10)
print(tracker.view_inventory())