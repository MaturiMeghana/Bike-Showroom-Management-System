from abc import ABC,abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self,money):
        pass

class cash(payment):
    def pay(self,money):
        print(f"Cash payment ₹{money} is done ✅")
class EMI(payment):
    def pay(self,money):
        print("\n EMI Calculation")
        rate = float(input("Enter annual interest rate (%): "))
        time = int(input("Enter duration (months): "))
        if time <= 0:
                print("❌ Duration must be greater than 0")
                return
        r=rate/(12*100)   
        n=time
        if r==0:
            emi=money/n
        else:
            emi=(money*r*(1+r)**n)/((1 + r)**n-1)

        total_payment=emi*n
        interest=total_payment-money

        print(f"\nLoan Amount: ₹{money}")
        print(f"Monthly EMI: ₹{round(emi, 2)} ✅")
        print(f"Total Payment: ₹{round(total_payment, 2)}")
        print(f"Total Interest: ₹{round(interest, 2)}")
class creditcard(payment):
    def pay(self,money):
        print(f"₹{money} paid using Credit Card ✅")
class debit(payment):
    def pay(self,money):
        print(f"₹{money} paid using Debit Card ✅")

class Customer:
    def __init__(self,name,age,phonenumber,location):
        self.name=name
        try:
            self.age=int(age)
        except ValueError:
            raise ValueError("❌ Age must be a number")

        if self.age < 18:
            raise ValueError("❌ You must be at least 18 years old to purchase a vehicle.")

        
        self.phonenumber=phonenumber
        self.location=location
class Showroom:
    def __init__(self,showroom_name,menu):
        self.showroom=showroom_name
        self.menu=menu
    def show_items(self):
        for  model,details in self.menu.items():
            print(f"{model} --> {details}")
class Order:
    def __init__(self,customer_name,model):
        self.name=customer_name
        self.model_name=model
        self.bike=[]
    def add_item(self,add_cart):
        self.bike.append(add_cart)
        print(f"{add_cart} added cart succesfully")
    def calculation(self):
        return sum(val["price"] for each in self.bike for val in each.values())
    def summary(self):
        print("\n🛒 Order Summary:")
        for item in self.bike:
            for bike, details in item.items():
                print(f"{bike} → ₹{details['price']} ({details['mileage']})")
        print(f"\nTotal Amount: ₹{self.calculation()}")

def main():
    print("welcome to sir/madam")
    name=input("enter the name:")
    age=input("enter the age:")
    phonenumber=input("enter the phone number:")
    location=input("enter the location:")
    try:
        customer=Customer(name,age,phonenumber,location)
    except ValueError as e:
        print(e)
        return
    print("choose the show room:")
    print("1. Velocity Riders Hub  2. DailyRide Motors 3. E-Bike Hub 4. Royal Ride Motors 5. Rough Road Motors 6. CityScoot ")
    option=input("choose option:")
    match option:
        case "1":
            model=Showroom("Velocity Riders Hub",{"1. Yamaha R15 V4":{"price":210000, "mileage":"45 km/l"},
                                                  "2. TVS Apache RR 310":{"price":300000,"mileage":"30 km/l"},
                                                  "3. KTM Duke 200":{"price":210000,"mileage":"35 km/l"},
                                                  "4. Yamaha MT-15":{"price":195000,"mileage": "45–50 km/l"} , 
                                                  "5. Bajaj Pulsar RS200": {"price": 185000, "mileage": "35 km/l"} })
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite (one or more or done):")
                
                if choice=="done":
                    break 

                match choice:
                    case "1":
                        order.add_item({"Yamaha R15 V4":{"price":210000, "mileage":"45 km/l"}})
                    case "2":
                        order.add_item({"TVS Apache RR 310":{"price":300000,"mileage":"30 km/l"}})
                    case "3":
                        order.add_item({"KTM Duke 200":{"price":210000,"mileage":"35 km/l"}})
                    case "4":
                        order.add_item({"Yamaha MT-15":{"price":195000,"mileage": "45–50 km/l"}})
                    case "5":
                        order.add_item({"Bajaj Pulsar RS200": {"price": 185000, "mileage": "35 km/l"} })
                    case _:
                        print("choose the correct bike from  list")

            order.summary()
            amount=order.calculation()
            payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
            match payment_option:
                case "1":
                    payment=cash()
                    payment.pay(amount)
                case "2":
                    payment=EMI()
                    payment.pay(amount)
                case "3":
                    payment=creditcard()
                    payment.pay(amount)
                case "4":
                    payment=debit()
                    payment.pay(amount)
        case "2":
            model=Showroom("DailyRide Motors",{"1. Hero Splendor Plus": {"price": 85000, "mileage": "65 km/l"},
                                               "2. Honda Shine 125": {"price": 95000, "mileage": "60 km/l"},
                                               "3. Bajaj Platina 110": {"price": 80000, "mileage": "70 km/l"},
                                               "4. TVS Raider 125": {"price": 100000, "mileage": "55 km/l"},
                                               "5. Honda SP 125": {"price": 105000, "mileage": "60 km/l"}})
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite one (or done):")
                
                if choice=="done":
                    break 
                
                match choice:
                    case "1":
                        order.add_item({"Hero Splendor Plus": {"price": 85000, "mileage": "65 km/l"}})
                    case "2":
                        order.add_item({"Honda Shine 125": {"price": 95000, "mileage": "60 km/l"}})
                    case "3":
                        order.add_item({"Bajaj Platina 110": {"price": 80000, "mileage": "70 km/l"}})
                    case "4":
                        order.add_item({"TVS Raider 125": {"price": 100000, "mileage": "55 km/l"}})
                    case "5":
                        order.add_item({"Honda SP 125": {"price": 105000, "mileage": "60 km/l"}})
                    case _:
                        print("choose the correct bike from  list")
            order.summary()
            amount=order.calculation()
            payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
            match payment_option:
                case "1":
                    payment=cash()
                    payment.pay(amount)
                case "2":
                    payment=EMI()
                    payment.pay(amount)
                case "3":
                    payment=creditcard()
                    payment.pay(amount)
                case "4":
                    payment=debit()
                    payment.pay(amount)
        case "3":
            model=Showroom("E-Bike Hub", {"Ola S1 Pro": {"price": 140000, "mileage": "180 km/charge"},
                                        "Ather 450X": {"price": 150000, "mileage": "150 km/charge"},
                                        "TVS iQube": {"price": 130000, "mileage": "140 km/charge"},
                                        "Bajaj Chetak Electric": {"price": 135000, "mileage": "120 km/charge"},
                                        "Hero Vida V1": {"price": 145000, "mileage": "165 km/charge"}})
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite one (or done):")
                
                if choice=="done":
                    break 
                match choice:
                    case "1":
                        order.add_item({"Ola S1 Pro": {"price": 140000, "mileage": "180 km/charge"}})
                    case "2":
                        order.add_item({"Ather 450X": {"price": 150000, "mileage": "150 km/charge"}})
                    case "3":
                        order.add_item({"TVS iQube": {"price": 130000, "mileage": "140 km/charge"}})
                    case "4":
                        order.add_item({"Bajaj Chetak Electric": {"price": 135000, "mileage": "120 km/charge"}})
                    case "5":
                        order.add_item({"Hero Vida V1": {"price": 145000, "mileage": "165 km/charge"}})
                    case _:
                        print("choose the correct bike from  list")
                order.summary()
                amount=order.calculation()
                payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
                match payment_option:
                    case "1":
                        payment=cash()
                        payment.pay(amount)
                    case "2":
                        payment=EMI()
                        payment.pay(amount)
                    case "3":
                        payment=creditcard()
                        payment.pay(amount)
                    case "4":
                        payment=debit()
                        payment.pay(amount)
        case "4":
            model=Showroom("Royal Ride Motors", {"Royal Enfield Classic 350": {"price": 220000, "mileage": "35 km/l"},
                                                "Royal Enfield Bullet 350": {"price": 210000, "mileage": "37 km/l"},
                                                "Royal Enfield Meteor 350": {"price": 230000, "mileage": "35 km/l"},
                                                "Honda Hness CB350": {"price": 225000, "mileage": "40 km/l"},
                                                "Jawa 42": {"price": 215000, "mileage": "33 km/l"}})
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite one (or done):")
                
                if choice=="done":
                    break 
                match choice:
                    case "1":
                        order.add_item({"Royal Enfield Classic 350": {"price": 220000, "mileage": "35 km/l"}})
                    case "2":
                        order.add_item({"Royal Enfield Bullet 350": {"price": 210000, "mileage": "37 km/l"}})
                    case "3":
                        order.add_item({"Royal Enfield Meteor 350": {"price": 230000, "mileage": "35 km/l"}})
                    case "4":
                        order.add_item({"Honda Hness CB350": {"price": 225000, "mileage": "40 km/l"}})
                    case "5":
                        order.add_item({"Jawa 42": {"price": 215000, "mileage": "33 km/l"}})
                    case _:
                        print("choose the correct bike from  list")
            order.summary()
            amount=order.calculation()
            payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
            match payment_option:
                case "1":
                    payment=cash()
                    payment.pay(amount)
                case "2":
                    payment=EMI()
                    payment.pay(amount)
                case "3":
                    payment=creditcard()
                    payment.pay(amount)
                case "4":
                    payment=debit()
                    payment.pay(amount)
        case "5":
            model=Showroom("Rough Road Motors",{"Royal Enfield Himalayan": {"price": 230000, "mileage": "30–35 km/l"},
                                                "KTM Adventure 390": {"price": 380000, "mileage": "30 km/l"},
                                                "BMW G 310 GS": {"price": 360000, "mileage": "30 km/l"},
                                                "Yezdi Adventure": {"price": 250000, "mileage": "32 km/l"},
                                                "Hero Xpulse 200 4V": {"price": 180000, "mileage": "40 km/l"}})
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite one (or done):")

                if choice=="done":
                    break
                match choice:
                    case "1":
                        order.add_item({"Royal Enfield Himalayan": {"price": 230000, "mileage": "30–35 km/l"}})
                    case "2":
                        order.add_item({"KTM Adventure 390": {"price": 380000, "mileage": "30 km/l"}})
                    case "3":
                        order.add_item({"BMW G 310 GS": {"price": 360000, "mileage": "30 km/l"}})
                    case "4":
                        order.add_item({"Yezdi Adventure": {"price": 250000, "mileage": "32 km/l"}})
                    case "5":
                        order.add_item({"Hero Xpulse 200 4V": {"price": 180000, "mileage": "40 km/l"}})
                    case _:
                        print("choose the correct bike from  list")
            order.summary()
            amount=order.calculation()
            payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
            match payment_option:
                case "1":
                    payment=cash()
                    payment.pay(amount)
                case "2":
                    payment=EMI()
                    payment.pay(amount)
                case "3":
                    payment=creditcard()
                    payment.pay(amount)
                case "4":
                    payment=debit()
                    payment.pay(amount)
        case "6":
            model=Showroom("CityScoot", {"Honda Activa 6G": {"price": 90000, "mileage": "50 km/l"},
                                        "TVS Jupiter": {"price": 85000, "mileage": "50 km/l"},
                                        "Suzuki Access 125": {"price": 95000, "mileage": "52 km/l"},
                                        "Hero Pleasure Plus": {"price": 80000, "mileage": "50 km/l"},
                                        "Yamaha Fascino 125": {"price": 92000, "mileage": "55 km/l"}})
            model.show_items()
            order=Order(customer.name,model)
            while True:
                choice=input("choose your favourite one (or done):")
                if choice=="done":
                    break
                match choice:
                    case "1":
                        order.add_item({"Honda Activa 6G": {"price": 90000, "mileage": "50 km/l"}})
                    case "2":
                        order.add_item({"TVS Jupiter": {"price": 85000, "mileage": "50 km/l"}})
                    case "3":
                        order.add_item({"Suzuki Access 125": {"price": 95000, "mileage": "52 km/l"}})
                    case "4":
                        order.add_item({"Hero Pleasure Plus": {"price": 80000, "mileage": "50 km/l"}})
                    case "5":
                        order.add_item({"Yamaha Fascino 125": {"price": 92000, "mileage": "55 km/l"}})
                    case _:
                        print("choose the correct bike from  list")
            order.summary()
            amount=order.calculation()
            payment_option = input("Choose payment method:\n1. Cash\n2. EMI\n3. Credit Card\n4. Debit Card\n")
            match payment_option:
                case "1":
                    payment=cash()
                    payment.pay(amount)
                case "2":
                    payment=EMI()
                    payment.pay(amount)
                case "3":
                    payment=creditcard()
                    payment.pay(amount)
                case "4":
                    payment=debit()
                    payment.pay(amount)
        case _:
            print("choose the correct showroom from the list")

if __name__=="__main__":
    main()

