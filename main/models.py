from django.db import models
from django.contrib.auth.models import User,AbstractUser
from django.utils import timezone
from django.conf import settings
# halls
class Halls(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True)
    img = models.ImageField(upload_to='halls/')
    name = models.CharField(max_length=256)
    description = models.CharField(max_length=256)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.IntegerField()
    location = models.CharField(max_length=255)  # 👈 تضيف ده

    def __str__(self):
        return self.name
# Dress
class Dress(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True)
    img = models.ImageField(upload_to='dress/')
    name = models.CharField(max_length=256)
    phone_number = models.DecimalField(decimal_places=2,max_digits=11,null=True)

    def __str__(self):
        return self.name


# choices
class MenuChoices(models.TextChoices):
    Setmenu1 = '1', 'setmenu1'
    Setmenu2 = '2', 'setmenu2'
    Setmenu3 = '3', 'setmenu3'
    Setmenu4 = '4', 'setmenu4'

# booking
class Booking(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # <--- بدل User مباشرة
        on_delete=models.CASCADE)
    
    hall = models.ForeignKey(Halls, on_delete=models.CASCADE)
    number = models.IntegerField(default=0)
    phone_number = models.DecimalField(decimal_places=2,max_digits=11)
    date = models.DateField()
    menu = models.CharField(
        max_length=10,
        choices=MenuChoices.choices,
        default=MenuChoices.Setmenu1
    )
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.user.username} - {self.hall.name} - {self.date}"