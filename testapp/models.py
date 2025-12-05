from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Child(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    school = models.CharField(max_length=100, blank=True)
    favorite_ice_cream = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Ребёнок: {self.person.name}"


class IceCream(models.Model):
    name = models.CharField(max_length=100)
    taste = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.taste})"


class IceCreamKiosk(models.Model):
    location = models.CharField(max_length=200)
    open_time = models.TimeField()
    close_time = models.TimeField()
    ice_creams = models.ManyToManyField(IceCream, related_name="kiosks")

    def __str__(self):
        return f"Киоск: {self.location}"
