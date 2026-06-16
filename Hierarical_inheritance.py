#One parent
class Father:
    def property(self):
        print("Father owns a house")

    def money(self):
        print("Father has money")

#Child 1
class Son(Father):
    def cricket(self):
        print("Son plays cricket")

#Child 2
class Daughter(Father):
    def dance(self):
        print("Daughter loves dancing")

#Child 3
class YoungSon(Father):
    def gaming(self):
        print("YoungSon plays games")


#Objects
s = Son()
s.property()   #Father se mila
s.cricket()    #Son ka apna

d = Daughter()
d.property()   #Father se mila
d.dance()      #daughter ka apna

y = YoungSon()
y.property()    #father se mila
y.gaming()      #young ka apna