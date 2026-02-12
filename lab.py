class Item(): 
    def __init__(self):
          self.items = []
                           
    def add_item(self):        
            self.item = input("Enter item name:")
            self.quantity = int(input("Enter item name:"))
            self.price = int(input("Emter price: "))
            self.items.append(self.item)
            if self.price > 0:
                   print("Item added successfully")
            else:
                   print("Please input a valid price:")
    def update_quantity(self):
            for item in self.item:
                if self.item.lower() == item.lower():
                 self.items.update_quantity(self.quantity)
                 return
                print("Invalid")
    def display_items(self):
            print(f"Item: {self.item}")
            print(f"Quantity: {self.quantity}")
            print(f"Price: {self.price}")
    def calculate_total_inventory(self):
            pass

    def menu(self):
           print("""\n1Add Item
                    \n2Update Quantity
                    \n3Display Item
                    \n4Calculate total Inventory Value
                    \n5Exit""")
                   
           option = input("Enter choice: ")

           match option:
                case "1":
                  self.add_item()
                  self.menu
                case "2":
                    self.update_quantity()
                    self.menu
                case "3":
                    self.display_items()
                    self.menu
                case "4":
                    self.calculate_total_inventory()
                    self.menu
                case "5":
                    return 
                case "6":
                    print("Invalid input")
                    

inventory = Item
inventory.menu


                  
               

