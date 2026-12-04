import sqlite3
from datetime import datetime
from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Bazanın ehtiyat nüsxəsini backups/ qovluğuna yazır (son 30 nüsxə saxlanılır)'

    def handle(self, *args, **opts):
        src = settings.DATABASES['default']['NAME']
        out = settings.BASE_DIR / 'backups'
        out.mkdir(exist_ok=True)
        dst = out / f"db-{datetime.now():%Y%m%d-%H%M}.sqlite3"
        a, b = sqlite3.connect(src), sqlite3.connect(dst)
        with b:
            a.backup(b)
        a.close(); b.close()
        for old in sorted(out.glob('db-*.sqlite3'))[:-30]:
            old.unlink()
        self.stdout.write(f'Ehtiyat nusxe hazirdir: {dst}')
