# --------Car Showroom Management System------------


class Vehicle:
    def __init__(self , Brand , Model , Color , Price , Year):
        self.Brand=Brand
        self.Model=Model
        self.Color=Color
        self.Price=Price
        self.Year=Year

    def start(self):
        print(f"{self.Brand} {self.Model} is starting...")

    def stop(self):
        print(f"{self.Brand} {self.Model} is stopping...")

    def displayDetails(self):
        print(f"Brand: {self.Brand}")
        print(f"Model: {self.Model}")
        print(f"Color: {self.Color}")
        print(f"Price: {self.Price}")
        print(f"Year: {self.Year}")
        




class Car(Vehicle):
    def __init__(self ,Brand , Model , Color , Price , Year, Fuel_type , Transmission ):
        super().__init__(Brand , Model , Color , Price , Year)
        self.Fuel_type=Fuel_type
        self.Transmission=Transmission
    
    def start(self):
        print(f"{self.Brand} {self.Model} start with push button")



class Bike(Vehicle):
     def __init__(self ,Brand , Model , Color , Price , Year, Engine_cc ,Helmet_required):
         super().__init__(Brand , Model , Color , Price , Year)
         self.Engine_cc=Engine_cc
         self.Helmet_requires=Helmet_required

     def kickstart(self):
         print(f"{self.Brand} {self.Model} start with kick quickly ")

     def start(self):
        print("Bike starts with a self-start or kick.")


class Truck(Vehicle):
    def __init__(self ,Brand , Model , Color , Price , Year,Load_capacity ,Number_of_axles):
        super().__init__(Brand , Model , Color , Price , Year)
        self.Load_capacity=Load_capacity
        self.Number_of_axles=Number_of_axles

    def start(self):
            print("Truck starts when you turn the Key.")


    def loadGood(self):
        print(f"{self.Brand} Load all the Goods")

    def unloadGoods(self):
        print(f"{self.Brand} Unload All the Goods")
              



        

class Person:
    def __init__(self , Name ,Age , Phone_num , Address):
        self.Name = Name
        self.Age=Age
        self.Phone_num=Phone_num
        self.Address=Address

    def displayDetails(self):
        print(f"Name : {self.Name}")
        print(f"Age : {self.Age}")
        print(f"Phone_num : {self.Phone_num}")
        print(f"Address : {self.Address}")

    def updatePhone(self, new_phone):
        self.Phone_num = new_phone
        print("Phone number updated successfully.")




class Customer(Person):
    def __init__(self , Name ,Age , Phone_num , Address, Customer_ID):
         super().__init__(Name, Age, Phone_num , Address)
         self.Customer_ID = Customer_ID

    def viewCars(self):
        print(f"{self.Name} is viewing available cars")

    def buyVehicle(self, showroom, vehicle):
        showroom.removeVehicle(vehicle)
        print(f"{self.Name} bought {vehicle.Brand} {vehicle.Model}")



class Employee(Person):
    def __init__(self , Name ,Age , Phone_num , Address, Salary , Employee_ID):
        super().__init__(Name ,Age , Phone_num , Address)
        self.Salary=Salary
        self.Employee_ID=Employee_ID

    def addCar(self):
        print("Car added to the showroom.")

    def removeCar(self):
        print("Car removed from the showroom.")



class Showroom:
    def __init__(self , Showroom_Name , Location ):
        self.Showroom_Name=Showroom_Name
        self.Location=Location
        self.vehicles=[]

    def addvehicle(self , vehicle):
        self.vehicles.append(vehicle)
        print("Vehicle added Successfully")
        
        
    def showVehicle(self):
        if len(self.vehicles)==0:
            print("No car available")
        else:
            print("\nAvailable Vehicles:")
            for vehicle in self.vehicles:
             vehicle.displayDetails()
             print("------------------")

    def removeVehicle(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)
            print("Vehicle sold successfully.")
        else:
            print("Vehicle not found.")
        

    def totalVehicles(self):
        print("Total Cars:", len(self.vehicles))



class Payment:
    def __init__(self ,amount , payment_method):
        self.amount=amount
        self.payment_method=payment_method
        
    def makePayment(self):
        print(f"Payment of Rs.{self.amount} received through {self.payment_method}.")


car1 = Car("Honda", "Civic","White",5000000,2024,"Petrol", "Automatic")

bike1 = Bike("Honda","125","Black",250000,2023, 125,True)

truck1 = Truck( "Hino", "500", "White", 12000000, 2024, "20 Ton",6)

showroom = Showroom("Royal Motors", "Lahore")
showroom.addvehicle(car1)

showroom.addvehicle(bike1)

showroom.addvehicle(truck1)
showroom.showVehicle()










"""showroom = Showroom("Royal Car Showroom", "Lahore")
car1 = Car("Honda","Civic","White",5000000,2024,"Petrol","Automatic")

car2 = Car("Toyota","Corolla","Black",4500000,2023,"Petrol","Manual")
showroom.addCar(car1)
showroom.addCar(car2)
showroom.showCars()

customer1 = Customer(
    "Ali",22, "03001234567","Lahore",101)

customer1.viewCars()
customer1.buyCar()

employee1 = Employee(
    "Usman",30,"03112223333","Lahore",70000,1
)

employee1.addCar()
payment1 = Payment(5000000, "Cash")

payment1.makePayment()
showroom.removeCars(car1)
showroom.showCars()
showroom.totalCars() """