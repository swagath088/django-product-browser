from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=255)

    category = models.CharField(
        max_length=100,
        db_index=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        db_index=True
    )

    updated_at = models.DateTimeField()