# 1 - Hayvon sinfi
class Hayvon:
    turi = "Sutemizuvchi"
    
    def __init__(self, nomi, yoshi):
        self.nomi = nomi
        self.yoshi = yoshi

hayvon1 = Hayvon("Sher", 5)
hayvon2 = Hayvon("Fil", 10)
print(hayvon1.nomi, hayvon1.yoshi)
print(hayvon2.nomi, hayvon2.yoshi)
hayvon1.turi = "Qush"
print(hayvon1.turi)
print(hayvon2.turi)

# 2 - Noutbuk sinfi
class Noutbuk:
    def __init__(self, brendi, modeli, ram, narxi):
        self.brendi = brendi
        self.modeli = modeli
        self.ram = ram
        self.narxi = narxi
    
    def __str__(self):
        return f"{self.brendi} {self.modeli} - RAM: {self.ram}GB, Narx: ${self.narxi}"

noutbuk1 = Noutbuk("Dell", "XPS", 16, 1200)
noutbuk2 = Noutbuk("Apple", "MacBook", 32, 2500)
print(noutbuk1)
print(noutbuk2)

# 3 - Talaba sinfi
class Talaba:
    maktab = "MARS" 
    
    def __init__(self, ismi, yoshi, kursi):
        self.ismi = ismi
        self.yoshi = yoshi
        self.kursi = kursi
    
    def talaba_malumoti(self):
        return f"{self.ismi}, {self.yoshi}, {self.kursi}, {self.maktab}"

talaba1 = Talaba("Muhammadamin", 15, "Python")
print(talaba1.talaba_malumoti())
talaba1.kursi = "JavaScript"
print(talaba1.talaba_malumoti())

# 4 
class Telefon:
    avlod = 5
    
    def __init__(self, brendi, modeli, rangi):
        self.brendi = brendi
        self.modeli = modeli
        self.rangi = rangi
    
    def telefon_malumoti(self, egasi):
        return f"{egasi}: {self.brendi} {self.modeli} ({self.rangi}), Avlod: {self.avlod}"

telefon1 = Telefon("Samsung", "S21", "Qora")
telefon2 = Telefon("iPhone", "13", "Oq")
print(telefon1.telefon_malumoti("Asadbek"))
print(telefon2.telefon_malumoti("Nodirbek"))

# 5 
class TBC:
    bank_nomi = "TBC Bank"
    
    def __init__(self, egasi, balans=0):
        self.egasi = egasi
        self.balans = balans
    
    def qo_shish(self, miqdor):
        self.balans += miqdor
    
    def yechish(self, miqdor):
        self.balans -= miqdor
    
    def __str__(self):
        return f"{self.egasi}: ${self.balans}, {self.bank_nomi}"

hisob = TBC("Ali", 1000)
hisob.qo_shish(500)
hisob.yechish(200)
print(hisob)
