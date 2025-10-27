class Animal:
    zoo_name = "باغ وحش مرکزی"
    
    
    
    def __init__(self, name, species, age, sound):
        self.name = name 
        self.species = species
        self.age = age
        self.sound = sound
        
        
    def make_sound(self):
        return f"{self.name}({self.species}) میگوید: {self.sound} "
    
    
    def info(self):
        print(f"--- اطلاعات حیوان ---")
        print(f"باغ‌وحش: {Animal.zoo_name}")
        print(f"نام: {self.name}")
        print(f"گونه: {self.species}")
        print(f"سن: {self.age}")
        print(f"صدا: {self.sound}")
        
        
        def __str__(self):
            return f"{self.name} — گونه: {self.species}, سن: {self.age}, باغ‌وحش: {Animal.zoo_name}"

class Bird(Animal):
    def __init__(self, name, species, age, sound, wing_span):
        super().__init__(name, species, age, sound)
        self.wing_span = wing_span
        
        
        def make_sound(self):
            return f"{self.name} ({self.species}) با بال‌های {self.wing_span}cm می‌گوید: {self.sound}"

        def info(self):
            super().info()
            print(f"اندازه بال: {self.wing_span} سانتی‌متر")



# مثال‌ها
lion = Animal("سالار", "شیر", 5, "غُرّ")
parrot = Bird("طوطی‌جان", "طوطی", 2, "چِرچِر", 25)

            
            
print("\nمرحله ۵ — __str__ و بازگشت مقدار از make_sound:")
print(lion)          
print(parrot)        
print(lion.make_sound())   
print(parrot.make_sound())
print("\nمشخصات کامل:")
lion.info()
print()
parrot.info()