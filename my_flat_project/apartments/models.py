from django.db import models

class RoomItem(models.Model):
    name = models.CharField("Буюмдун аты", max_length=100)
    image = models.ImageField("Буюмдун сүрөтү", upload_to='items/')
    def __str__(self): return self.name

class Apartment(models.Model):
    title = models.CharField("Аталышы", max_length=200)
    address = models.CharField("Дареги", max_length=255)
    price = models.DecimalField("Баасы", max_digits=10, decimal_places=2)
    main_image = models.ImageField("Квартиранын сүрөтү", upload_to='apartments/')
    items = models.ManyToManyField(RoomItem, blank=True, verbose_name="Ичиндеги буюмдар")
    def __str__(self): return self.title

class Room(models.Model):
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='rooms_list')
    room_type = models.CharField("Бөлмө түрү", max_length=100)
    area = models.FloatField("Аянты")
    def __str__(self): return f"{self.room_type} - {self.apartment.title}"

class Resident(models.Model):
    full_name = models.CharField("ФИО", max_length=200)
    phone = models.CharField("Телефон", max_length=20)
    apartment = models.ForeignKey(Apartment, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self): return self.full_name

class Booking(models.Model):
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE)
    check_in = models.DateField("Кирген күнү")
    status = models.CharField(max_length=50, default='Pending')

class Service(models.Model):
    name = models.CharField("Кызматтын аты", max_length=100)
    cost = models.DecimalField("Баасы", max_digits=10, decimal_places=2)

class Payment(models.Model):
    resident = models.ForeignKey(Resident, on_delete=models.CASCADE)
    amount = models.DecimalField("Суммасы", max_digits=10, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)