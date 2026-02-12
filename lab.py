class Item:
    def __init__(self):
        self.name = input("Enter item name: ")
        self.quantity = int(input("Enter quantity: "))
        self.price = float(input("Enter price: "))

    def update_quantity(self):
        new_qty = int(input("Enter new quantity: "))
        self.quantity = new_qty
        print("Quantity updated successfully.")
  ##def disp(self):
        #total_price = self.quantity 
        #print(f"""
    def display(self):
        print(f"""
                --- Item dtails ---
                Name: {self.name}
                Quantity: {self.quantity}
                Price: {self.price}
                """)
    def calculate_total_inventory(self):
            #total_price = self.quantity * self.price
            pass
    
    def dis(self):
        print("""
            1 Update Quantity   
            2 Display Item
            3 Exit
            """)

        choice = input("Enter choice: ")

        match choice:
            case "1":
                self.update_quantity()
                self.dis()
            case "2":
                self.display()
                self.dis()
            case "3":
                print("Thank you.")
            case _:
                print("Invalid choice.")
                self.dis()

item = Item()
item.dis()
