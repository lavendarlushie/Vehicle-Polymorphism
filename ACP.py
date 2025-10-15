class BMW:
    def brand(self):
        print("Brand : BMW ")

    def max_speed(self):
        print("Max Speed : 250km/h ")
    def country(self):
        print("Origin Country : Germany ")
    def fuel(self):
        print("Fuel : Hybrid \n\n") 

class Ferrari:
    def brand(self):
        print("Brand : Ferrari ")

    def max_speed(self):
        print("Max Speed : 340km/h ")
    def country(self):
        print("Origin Country : Italy ")
    def fuel(self):
        print("Fuel : Petrol \n\n")    

car1=BMW()
car2=Ferrari()

for car in (car1,car2):
    car.brand()
    car.max_speed()
    car.country()
    car.fuel()
