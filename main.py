class ClassAttribute:
    class_attribute = "Bu klass atributi"

    def __init__(self):
        self.instance_attribute = "Bu instanca atributi"

    @classmethod
    def klass_atributni_cheklaydi(cls):
        return cls.class_attribute

    @staticmethod
    def statik_metod():
        return "Bu statik metod"

    def instanca_metod(self):
        return self.instance_attribute

# Klass atributi
print(ClassAttribute.class_attribute)

# Klass metodlari
print(ClassAttribute.klass_atributni_cheklaydi())
print(ClassAttribute.statik_metod())

# Instanca metodlari
obj = ClassAttribute()
print(obj.instanca_metod())
```

Kodda klass atributi `class_attribute` klassning ichida yozilgan bo'lib, klassning har bir instansiya uchun bir xil qiymatga ega. Klass metodlari `@classmethod` bilan belgilangan bo'lib, klassning ichida yozilgan va klassning har bir instansiya uchun ishlaydi. Statik metodlar `@staticmethod` bilan belgilangan bo'lib, klassning ichida yozilgan va klassning har bir instansiya uchun ishlaydi. Instanca metodlari `__init__` metodida yozilgan bo'lib, klassning har bir instansiya uchun ishlaydi.
