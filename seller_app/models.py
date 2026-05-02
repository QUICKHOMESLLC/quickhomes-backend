from django.db import models


class Seller(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Property(models.Model):
    PROPERTY_TYPE = [
        ('sale', 'Sale'),
        ('rent', 'Rent'),
    ]

    seller = models.ForeignKey(
        Seller,
        on_delete=models.CASCADE,
        related_name='properties'
    )
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=255)
    property_type = models.CharField(max_length=10, choices=PROPERTY_TYPE)

    # THIS will upload to Supabase AFTER storage config is done
    image = models.ImageField(upload_to='property_images/')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title