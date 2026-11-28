import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from items.models import Record


class Command(BaseCommand):
    help = 'Заполняет БД случайными записями, если она пуста'

    def handle(self, *args, **kwargs):
        if Record.objects.exists():
            self.stdout.write('База данных уже содержит данные.')
            return

        cities = ['Москва', 'Санкт-Петербург', 'Казань', 'Новосибирск', 'Екатеринбург', 'Сочи', 'Самара']
        records = []
        base_date = date(2025, 1, 1)

        for i in range(55):
            records.append(Record(
                date=base_date + timedelta(days=random.randint(0, 365)),
                name=f"{random.choice(cities)} — Маршрут #{i + 1}",
                quantity=random.randint(1, 500),
                distance=round(random.uniform(10.5, 2500.0), 2)
            ))

        Record.objects.bulk_create(records)
        self.stdout.write(self.style.SUCCESS('Успешно создано 55 записей.'))
