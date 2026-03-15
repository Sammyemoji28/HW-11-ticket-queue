
class Queue():
    def __init__(self):
        self.ticketList = ["Alice","Bob","Charlie"]
        self.size = 4
        self.availible = self.size
    def enqueue(self, value):
        if self.availible == 0:
            print("People can't join the line, it is full")
        else:
            self.ticketList.append(value)
            self.availible -= 1
    def sellingT(self):
        while self.ticketList:
            print(f"{self.ticketList[0]} is buying a ticket...")
            self.ticketList.pop(0)

tickets = Queue()
tickets.enqueue("David")
tickets.sellingT()