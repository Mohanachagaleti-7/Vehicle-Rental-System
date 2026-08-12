class Vehicle:
    def __init__(self,vechno,brand,rent):
        self.vechno=vechno
        self.brand=brand
        self.rent=rent
    def display(self):
        print("vechical number:",self.vechno)
        print('brand:',self.brand)
        print('rental price:',self.rent)
    
class Car(Vehicle):
    def __init__(self,vechno,brand,rent,seats):
        super().__init__(vechno,brand,rent)
        self.seats=seats
    def display(self):
        super().display()
        print('seats:',self.seats)
    def calculate_rent(self,days):
        return self.rent*days
class Bike(Vehicle):
    def __init__(self,vechno,brand,rent,engine):
        super().__init__(vechno,brand,rent)
        self.engine=engine
    def display(self):
        super().display()
        print('engine capacity:',self.engine)
    def calculate_rent(self,days):
        return self.rent*days
c1=Car('AP01A1234','Kia',1000,7)
c2=Car('KA02B4321','Thar',2000,5)
b1=Bike('TG03c2512','Yamaha',500,'150cc')
b2=Bike('AP0c44567','HERO Honda',400,'100cc')

print('-----Car1 Details----')
c1.display()
print('Rental Amount:',c1.calculate_rent(int(input('enter how many days'))))
print()
print('-----Car2 Details----')
c2.display()
print('Rental Amount:',c2.calculate_rent(int(input('enter how many days'))))
print()
print('-----Bike1 Details------')
b1.display()
print('RentalAmount:',b1.calculate_rent(int(input('enter the how many days'))))
print()
print('-----Bike2 Details------')
b2.display()
print('RentalAmount:',b2.calculate_rent(int(input('enter the how many days'))))
