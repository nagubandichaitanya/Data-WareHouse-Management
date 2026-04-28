import random
from decimal import Decimal

from django.core.management.base import BaseCommand

from warehouse.models import Category, Product


class Command(BaseCommand):
    help = "Seed the database with sample categories and products."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=300,
            help="Number of products to seed (default: 300).",
        )

    def handle(self, *args, **options):
        count = max(1, options["count"])

        category_names = [
            "Electronics",
            "Furniture",
            "Apparel",
            "Food",
            "Books",
            "Automotive",
            "Healthcare",
            "Tools",
            "Office Supplies",
            "Home Appliances",
        ]
        categories = []
        for name in category_names:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": f"{name} items"},
            )
            categories.append(category)

        adjective_pool = [
            "Premium",
            "Compact",
            "Smart",
            "Eco",
            "Heavy Duty",
            "Portable",
            "Advanced",
            "Classic",
            "Durable",
            "Ultra",
        ]
        noun_pool = [
            "Monitor",
            "Chair",
            "Jacket",
            "Pasta",
            "Notebook",
            "Battery",
            "Thermometer",
            "Drill",
            "Marker",
            "Blender",
        ]

        created = 0
        updated = 0

        for i in range(1, count + 1):
            category = random.choice(categories)
            sku = f"SKU-{i:04d}"
            product_name = f"{random.choice(adjective_pool)} {random.choice(noun_pool)} {i}"

            quantity = random.randint(0, 500)
            reorder_level = random.randint(10, 80)
            unit_price = Decimal(str(round(random.uniform(5.0, 2500.0), 2)))
            location = f"A{random.randint(1, 15)}-R{random.randint(1, 20)}-B{random.randint(1, 10)}"

            product, was_created = Product.objects.update_or_create(
                sku=sku,
                defaults={
                    "name": product_name,
                    "category": category,
                    "quantity": quantity,
                    "reorder_level": reorder_level,
                    "unit_price": unit_price,
                    "warehouse_location": location,
                },
            )

            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeding complete. Created: {created}, Updated: {updated}, Total requested: {count}"
            )
        )
