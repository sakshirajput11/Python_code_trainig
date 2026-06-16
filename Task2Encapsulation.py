class MobilePhone:
    def __init__(self):
        self.__battery = 100

    def charge(self):
        self.__battery += 10
        print("Phone Charged")

    def use_phone(self):
        self.__battery -= 10
        print("Phone Used")

    def check_battery(self):
        print("Battery:", self.__battery)


phone = MobilePhone()

phone.check_battery()
phone.use_phone()
phone.check_battery()
phone.charge()
phone.check_battery()
