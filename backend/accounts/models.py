from django.db.models import CharField, BooleanField, DateField
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Staff(AbstractUser):
    isManager = BooleanField(default=False)
    phoneNumber = CharField(max_length=15)
    idNumber = CharField(max_length=20)

    


    def __str__(self):
        return f"{self.first_name} {self.last_name}"



    
