from django.core.management.base import BaseCommand
from product.models import Product
from django.utils import timezone
from decimal import Decimal
import random

class Command(BaseCommand):
    help = "Generate 200,000 products"

    def handle(self, *args, **kwargs):
        categories = [
            "Electronics",
            "Books",
            "Clothing",
            "Sports",
            "Furniture",
            "Beauty",
            "Toys"
        ]

        batch_size = 5000
        total_products = 200000

        products = []

        for i in range(total_products):
            products.append(
                Product(
                    name=f"Product {i}",
                    category=random.choice(categories),
                    price=Decimal(random.randint(100, 100000)),
                    created_at=timezone.now(),
                    updated_at=timezone.now(),
                )
            )

            if len(products) == batch_size:
                Product.objects.bulk_create(products)
                products = []
                print(f"Inserted {i + 1} products")

        if products:
            Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS("Successfully created 200,000 products")
        )