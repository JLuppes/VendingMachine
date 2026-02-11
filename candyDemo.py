import Machines

candyMachine = Machines.VendingMachine(
    "Candy Machine", 
    "This machine sells candy and candy-like substances.", 
    [
        {"name": "Snickers", "price": 1.25, "quantity": 4}, 
        {"name":"Skor", "price":1.50, "quantity":2}, 
        {"name":"Rolo", "price":.75, "quantity":3}
    ])

candyMachine.identify()
candyMachine.describe()
candyMachine.checkInventory()

candyMachine.loadInventory(newItems=[{"name":"Laffy Taffy", "price":.50, "quantity":10}])
candyMachine.checkInventory()

candyMachine.buyItem()