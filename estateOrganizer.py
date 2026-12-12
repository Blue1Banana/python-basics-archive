#! Python 3
# estateOrganizer.py - Add, update, delete estates


class Data():
    def __init__(self, name):
        self.name = name
        self.property = []
        pass

    def add(self, type, price):
        newEntry = {'source': self.name, 'type': type, 'price': price}
        self.property.append(newEntry)

    def updatePrice(self, type, price):
        if type in self.property:
            updated = {'source': self.name, 'type': type, 'price': price}
        pass
