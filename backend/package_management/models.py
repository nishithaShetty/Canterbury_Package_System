from django.db import models

class Building(models.Model):
    name =models.CharField(mex_lenght=100)
    building_number = models.IntegerField()

    def __str__(self):
        return self.name

class Apartment(models.Model):
    building = models.ForeignKey(
        Building,
        on_delete= models.CASCADE
    )

    unit_number = models.CharField(max_length=100)
    floor = models.IntegerField()

    def __str__(self):
        return self.unit_number

class Resident(models.Model):
    apartment = models.ForeignKey(
        Apartment,
        on_delete=models.CASCADE)

    first_name = models.CharField(max_length=100)
    last_Name = models.CharField(max_length=100)


    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_Name}"