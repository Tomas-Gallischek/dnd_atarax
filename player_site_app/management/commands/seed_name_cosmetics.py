from django.core.management.base import BaseCommand
from player_site_app.name_cosmetics_data import (
    NAME_COLORS_CATALOG,
    NAME_EFFECTS_CATALOG,
    seed_name_cosmetics_to_db,
)


class Command(BaseCommand):
    help = "Nahraje do databáze (Esence_Items_Shop) 10 efektů/fontů jména a 10 barev písma jména včetně jejich SVG náhledů."

    def handle(self, *args, **options):
        stats = seed_name_cosmetics_to_db()
        self.stdout.write(
            self.style.SUCCESS(
                f"Hotovo! Efekty jména: {stats['created_effects']} vytvořeno, {stats['updated_effects']} aktualizováno "
                f"(celkem {stats['total_effects']}). "
                f"Barvy jména: {stats['created_colors']} vytvořeno, {stats['updated_colors']} aktualizováno "
                f"(celkem {stats['total_colors']})."
            )
        )
        self.stdout.write("\nPřehled nahraných efektů jména:")
        for fx in NAME_EFFECTS_CATALOG:
            self.stdout.write(f"  - [{fx['rarity'].upper()}] {fx['name']} ({fx['css_class']}) - {fx['cost']} TE")

        self.stdout.write("\nPřehled nahraných barev jména:")
        for col in NAME_COLORS_CATALOG:
            self.stdout.write(f"  - [{col['rarity'].upper()}] {col['name']} ({col['css_class']}) - {col['cost']} TE")

