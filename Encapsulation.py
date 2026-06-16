class Instagram:
    __password = "Akshay12345" #private kyuki __ ye lga h
    __followers = 500

    def change_password(self,old,new):
        if old == self.__password:
            self.__password = new
            print("password changed successfully")
        else:
            print("Wrong password")

    def add_followers(self):
        self.__followers += 1
        print("New Followers ! Total : {self.__followers}")

    def get_followers(self):
        print("Followers : {self.__followers}")

#Object 
acc = Instagram()
acc.change_password("rahul@123", "newpass@456")
acc.add_followers()
acc.get_followers()

