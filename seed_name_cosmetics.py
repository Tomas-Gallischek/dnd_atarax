#!/usr/bin/env python
"""
Samostatný skript pro nahrání 10 efektů/fontů jména a 10 barev písma jména
do databáze Dungeon Shopu (Esence_Items_Shop) včetně vygenerování SVG ikonek.

Spuštění na serveru:
    python seed_name_cosmetics.py
nebo přes Django management command:
    python manage.py seed_name_cosmetics
"""
import os
import sys
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dnd_atarax.settings")
django.setup()

from django.core.management import call_command


if __name__ == "__main__":
    call_command("seed_name_cosmetics", *sys.argv[1:])

