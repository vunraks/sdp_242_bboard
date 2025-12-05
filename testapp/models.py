from django.db import models


class Parent(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Child(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    # → Связь многие к одному: много детей — один родитель
    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name='children'
    )

    def __str__(self):
        return f"{self.name} (ребёнок)"


class IceCreamKiosk(models.Model):
    location = models.CharField(max_length=200)
    open_time = models.TimeField()
    close_time = models.TimeField()

    def __str__(self):
        return f"Киоск: {self.location}"


class IceCream(models.Model):
    name = models.CharField(max_length=100)
    taste = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)

    # → Связь многие к одному: много мороженых — один киоск
    kiosk = models.ForeignKey(
        IceCreamKiosk,
        on_delete=models.CASCADE,
        related_name='ice_creams'
    )

    def __str__(self):
        return f"{self.name} — {self.taste}"
