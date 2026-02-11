class VendingMachine:
    def __init__(self, name, description, inventory):
        self.name = name
        self.description = description
        self.inventory = inventory
        
    def identify(self):
        print(f"I am a Vending Machine, named: {self.name}")
        
    def describe(self):
        print(f"Here is the description provided by my owner:\n\n{self.description}")
        
    def checkInventory(self):        
        print(f"My current inventory is: ")
        self.listContents()
        
    def listContents(self):
        total = 0
        for i in range(len(self.inventory)):
            print(f"Item #{i} - {self.inventory[i]["name"]}:\t\tPrice ${self.inventory[i]["price"]},\t\tAvailable Quantity: {self.inventory[i]["quantity"]}")
            total = total + self.inventory[i]["quantity"]
        print(f"\nTotal items: {total}")
        
    def loadInventory(self, *, fullInventory = [], newItems = []):
        if len(fullInventory) > 0:
            self.inventory = fullInventory
        elif len(newItems) > 0:
            for item in newItems:
                self.inventory.append(item)
        else:
            moreItems = True
            while moreItems:
                newItemName = input("What is the name of the item? \n(Enter Name): ")
                newItemPrice = input("What is the new item price? \n(Price): $")
                newItemQuantity = input("What is the new item quantity?\n(Qty): ")
                newItem = {"name": newItemName, "price": newItemPrice, "quantity": newItemQuantity}
                self.inventory.append(newItem)
                response = input("\nWould you like to add more items?\n(y/n): ")
                moreItems = response.lower() in ['y', 'yes', 'sure', 'yeah', 'ok']
    
    def buyItem(self):
        while True:
            self.listContents()
            choice = input("Which item would you like to buy? (Item Number): #")
            try:
                choice = int(choice)
                if choice > len(self.inventory) - 1 or choice < 0:
                    raise IndexError
            except ValueError:
                input("That is not a valid number, try again!\n(Enter to Continue)")
                continue
            except IndexError:
                input("That option is not available, please try again!\n(Enter to Continue)")
                continue
            selectedItem = self.inventory[choice]
            if selectedItem["quantity"] > 0:
                print(f"Good choice, you're buying a {selectedItem["name"]}. \nThat will cost ${selectedItem["price"]}")
                input("(Press Enter to Insert Money)")
                selectedItem["quantity"] = selectedItem["quantity"] - 1
                print(f"Here is your {selectedItem["name"]}:\n\n\n")
                print(f"=================\n    ~~{selectedItem["name"]}~~\n=================")
                break
            else:
                print(f"The item \"{selectedItem["name"]}\" is currently out of stock. Please select another item.")
                continue

