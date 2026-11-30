import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from crafts.models import Category, Craft, Tag

CATEGORIES = ['Ceramics', 'Textiles', 'Hats', 'Woodwork', 'Metalwork', 'Glass']

CRAFTS = [
    dict(name='Iznik Tile Panel', category='Ceramics', location='Iznik, Bursa, Turkey',
         materials='Quartz-based clay, mineral pigments',
         description='Hand-painted tile decorated with floral motifs in cobalt blue and coral red.',
         production_process='Shaped, dried, hand-painted with natural pigments and kiln-fired.',
         weight=900, latitude=40.43, longitude=29.72, tags=['ceramic', 'hand-painted']),
    dict(name='Handmade Cowboy Hat', category='Hats', location='Texas, USA',
         materials='Felt, leather band',
         description='Felt hat shaped by hand with a leather band, associated with Western culture.',
         production_process='Felt is steamed and shaped on a wooden block, then the band is stitched.',
         weight=350, latitude=31.0, longitude=-99.0, tags=['cowboy', 'handmade', 'western']),
    dict(name='Murano Glass Vase', category='Glass', location='Murano, Venice, Italy',
         materials='Soda-lime glass, metal oxides',
         description='Mouth-blown decorative vase with colored glass layers.',
         production_process='Glass is gathered from the furnace, blown and shaped with hand tools.',
         weight=1200, volume='1.500', latitude=45.46, longitude=12.35, tags=['glass', 'blown']),
]


class Command(BaseCommand):
    help = 'Create approved categories, a demo user and sample crafts (idempotent).'

    def handle(self, *args, **options):
        for name in CATEGORIES:
            Category.objects.update_or_create(name=name, defaults={'approved': True})
        username = os.environ.get('DEMO_USERNAME', 'demo')
        password = os.environ.get('DEMO_PASSWORD', 'CraftDemo2026!')
        User = get_user_model()
        user, created = User.objects.get_or_create(username=username)
        if created:
            user.set_password(password)
            user.save()
        for data in CRAFTS:
            data = dict(data)
            tags = data.pop('tags')
            category = Category.objects.get(name=data.pop('category'))
            craft, _ = Craft.objects.get_or_create(
                name=data['name'], defaults={**data, 'category': category, 'owner': user})
            craft.tags.set([Tag.objects.get_or_create(name=t)[0] for t in tags])
        self.stdout.write(self.style.SUCCESS(f'Seeded {len(CRAFTS)} crafts and user "{username}".'))
