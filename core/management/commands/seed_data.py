from django.core.management.base import BaseCommand
from core.models import Plot, InteriorDesign

PLOTS = [
    ("Whitefield", "2,400 sq.ft", 8500000),
    ("Sarjapur Road", "1,800 sq.ft", 6200000),
    ("Yelahanka", "3,000 sq.ft", 11000000),
    ("Electronic City", "2,000 sq.ft", 5800000),
]

DESIGNS = [
    ("Coastal Retreat", "Coastal", 4500, "#3E7CB1"),
    ("Scandinavian Oasis", "Scandinavian", 3200, "#8C8577"),
    ("Farmhouse Getaway", "Farmhouse", 3900, "#7A5C3E"),
    ("Midcentury Gem", "Midcentury Modern", 4100, "#B85C38"),
]


class Command(BaseCommand):
    help = "Seed the database with sample plots and interior designs."

    def handle(self, *args, **options):
        for location, size, price in PLOTS:
            Plot.objects.get_or_create(location=location, size_sqft=size, price=price)
        for name, style, price, hue in DESIGNS:
            InteriorDesign.objects.get_or_create(name=name, style=style, price=price, swatch_hex=hue)
        self.stdout.write(self.style.SUCCESS("Seeded plots and interior designs."))
