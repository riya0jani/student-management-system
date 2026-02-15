from django.core.management.base import BaseCommand
import runpy
from pathlib import Path

class Command(BaseCommand):
    help = "Run the DBT MongoDB menu-driven program (CLI)."

    def handle(self, *args, **options):
        script = Path(__file__).resolve().parents[2] / "menu_programs" / "menu_mongo.py"
        if not script.exists():
            self.stderr.write("menu_mongo.py not found in dbt_bridge/menu_programs/")
            return
        runpy.run_path(str(script), run_name="__main__")
