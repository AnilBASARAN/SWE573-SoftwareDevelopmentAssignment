import os
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.files import File
from django.core.management.base import BaseCommand

from crafts.models import Category, Craft, CraftPart, Tag

# Photos are from Wikimedia Commons; authors and licences are listed in crafts/seed_images/ATTRIBUTION.md.
IMAGE_DIR = Path(__file__).resolve().parents[2] / 'seed_images'

CATEGORIES = ['Ceramics', 'Textiles', 'Woodwork', 'Metalwork', 'Glass', 'Stonework', 'Paper Arts']

# Locations point to the town or district where the craft is traditionally made (not a private address).
CRAFTS = [
    dict(name='Avanos Red Clay Pottery', category='Ceramics', location='Avanos, Nevşehir, Turkey',
         materials='Red clay from the Kızılırmak river',
         description='Earthenware jugs, bowls and wine pitchers made in Avanos, Cappadocia, where pottery has been '
                     'produced from the river clay since the Hittite period.',
         production_process='The clay is cleaned and kneaded, thrown on a foot-powered kick wheel, '
                            'dried in the shade and fired in a kiln at about 900 °C.',
         weight=1200, volume='1.500', latitude=38.72, longitude=34.85,
         tags=['pottery', 'cappadocia', 'kick wheel'], image='avanos-pottery.jpg',
         parts=[('Body', 'Red Kızılırmak clay'), ('Decoration', 'Slip and mineral glaze')]),
    dict(name='Kütahya Hand-Painted Tile', category='Ceramics', location='Kütahya, Turkey',
         materials='Kaolin, quartz, glaze, metal-oxide pigments',
         description='Decorative tiles and plates with floral motifs, outlined in black and painted '
                     'in cobalt blue, turquoise and red; Kütahya has been a tile centre since the 14th century.',
         production_process='The body is shaped and bisque-fired, the pattern is pounced onto the surface, '
                            'outlined and coloured by hand under the glaze, then fired again.',
         weight=600, latitude=39.42, longitude=29.98,
         tags=['tile', 'hand-painted', 'çini'], image='kutahya-tile.jpg'),
    dict(name='İznik Tile Panel', category='Ceramics', location='İznik, Bursa, Turkey',
         materials='Quartz-based fritware, mineral pigments',
         description='Fritware tiles in the Ottoman İznik style with tulips, carnations and saz leaves, '
                     'known for the raised coral-red colour.',
         production_process='Quartz paste is moulded, coated with white slip, painted by hand '
                            'and fired under a transparent glaze.',
         weight=900, latitude=40.43, longitude=29.72,
         tags=['tile', 'ottoman', 'hand-painted'], image='iznik-tile.jpg'),
    dict(name='Hereke Silk Carpet', category='Textiles', location='Hereke, Kocaeli, Turkey',
         materials='Silk warp, weft and pile',
         description='Very finely knotted silk carpets first woven in the imperial workshop founded in Hereke '
                     'in 1843 to furnish Ottoman palaces.',
         production_process='Knotted by hand on a vertical loom with the symmetrical Turkish (Gördes) knot; '
                            'a small carpet can take a weaver many months.',
         weight=3000, latitude=40.79, longitude=29.62,
         tags=['carpet', 'silk', 'hand-knotted'], image='hereke-carpet.jpg',
         parts=[('Pile', 'Silk'), ('Warp and weft', 'Silk'), ('Fringe', 'Silk warp ends')]),
    dict(name='Anatolian Flatweave Kilim', category='Textiles', location='Eastern Anatolia, Turkey',
         materials='Sheep wool, natural plant dyes',
         description='Reversible flat-woven prayer rug with geometric motifs that carry regional meanings, '
                     'such as fertility and protection.',
         production_process='Wool is spun and dyed with plants such as madder and indigo, then woven '
                            'in slit-tapestry technique on a vertical loom.',
         weight=2500, latitude=39.90, longitude=41.27,
         tags=['kilim', 'wool', 'natural dye'], image='kilim.jpg',
         parts=[('Warp', 'Undyed sheep wool'), ('Weft', 'Wool dyed with madder, indigo and weld')]),
    dict(name='Bursa Silk Scarf', category='Textiles', location='Koza Han, Bursa, Turkey',
         materials='Silk from local cocoons',
         description='Light silk scarves from Bursa, a silk-trade centre on the Silk Road; '
                     'cocoons are still traded in the historic Koza Han.',
         production_process='Cocoons are boiled, the filament is reeled into thread, dyed and woven on a loom.',
         weight=60, latitude=40.18, longitude=29.06,
         tags=['silk', 'scarf', 'silk road'], image='bursa-silk.jpg'),
    dict(name='Oltu Stone Prayer Beads', category='Stonework', location='Oltu, Erzurum, Turkey',
         materials='Oltu stone (a black fossilised wood similar to jet), silver',
         description='Prayer beads (tespih) and jewellery carved from Oltu stone, which is mined only around Oltu.',
         production_process='The soft stone is cut, turned on a lathe, drilled and polished; '
                            'it hardens and darkens after it is exposed to air.',
         weight=45, latitude=40.55, longitude=41.99,
         tags=['tespih', 'oltu stone', 'jewellery'], image='oltu-stone.jpg',
         parts=[('Beads', 'Oltu stone'), ('Spacers and tassel cap', 'Silver'), ('Tassel', 'Silk thread')]),
    dict(name='Gaziantep Engraved Copper Tray', category='Metalwork', location='Bakırcılar Çarşısı, Gaziantep, Turkey',
         materials='Copper',
         description='Trays and coffee sets with dense hand-engraved floral and geometric patterns.',
         production_process='The pattern is drawn on the copper and engraved with chisels and a small hammer, '
                            'then the background is darkened to make the design stand out.',
         weight=1100, latitude=37.06, longitude=37.38,
         tags=['copper', 'engraving', 'tray'], image='gaziantep-copper.jpg'),
    dict(name='Ebru Paper Marbling', category='Paper Arts', location='Istanbul, Turkey',
         materials='Paper, natural earth pigments, ox gall, gum tragacanth',
         description='Marbled paper in which colours float on thickened water to form patterns such as tulips; '
                     'listed by UNESCO as Intangible Cultural Heritage.',
         production_process='Pigments mixed with ox gall are sprinkled onto a size of water and gum tragacanth, '
                            'shaped with combs and awls, and transferred onto paper laid on the surface.',
         weight=20, latitude=41.01, longitude=28.97,
         tags=['ebru', 'marbling', 'unesco'], image='ebru.jpg'),
    dict(name='Nazar Glass Bead', category='Glass', location='Görece, Menderes, İzmir, Turkey',
         materials='Recycled glass, cobalt and iron colourants',
         description='Blue "evil eye" beads made in the villages near İzmir; the bead is believed to protect against envy.',
         production_process='Molten glass is wound around an iron rod in a wood-fired furnace and the eye '
                            'is formed with dots of white, yellow and black glass.',
         weight=15, latitude=38.29, longitude=27.17,
         tags=['nazar', 'glass', 'amulet'], image='nazar.jpg'),
    dict(name='Mother-of-Pearl Inlaid Box', category='Woodwork', location='Istanbul, Turkey',
         materials='Walnut wood, mother-of-pearl, tortoiseshell substitute',
         description='Boxes and furniture decorated with sedef kakma, an Ottoman inlay technique using pieces of shell.',
         production_process='Mother-of-pearl is cut into small pieces, fitted into carved channels in walnut, '
                            'glued, levelled and polished.',
         weight=700, latitude=41.01, longitude=28.95,
         tags=['inlay', 'sedef', 'ottoman'], image='mother-of-pearl.jpg',
         parts=[('Body and lid', 'Walnut wood'), ('Inlay', 'Mother-of-pearl, tortoiseshell substitute'), ('Hinges', 'Brass')]),
    dict(name='Murano Blown Glass Pitcher', category='Glass', location='Murano, Venice, Italy',
         materials='Soda-lime glass, metal oxides',
         description='Mouth-blown glass pitcher decorated with coloured glass drops, from the island of Murano, where glassmakers were moved in 1291.',
         production_process='Glass is gathered from the furnace, blown and shaped with hand tools '
                            'while it is reheated many times.',
         weight=1200, volume='1.500', latitude=45.46, longitude=12.35,
         tags=['glass', 'blown', 'venice'], image='murano-glass.jpg',
         parts=[('Body and handle', 'Blue soda-lime glass'), ('Decoration', 'Drops of coloured glass')]),
]

OBSOLETE_DEMO_CRAFTS = ['Handmade Cowboy Hat', 'Iznik Tile Panel', 'Murano Glass Vase']


class Command(BaseCommand):
    help = 'Create approved categories, demo users and realistic sample crafts with photos (idempotent).'

    def handle(self, *args, **options):
        User = get_user_model()
        for name in CATEGORIES:
            Category.objects.update_or_create(name=name, defaults={'approved': True})

        user = self._user(os.environ.get('DEMO_USERNAME', 'demo'), os.environ.get('DEMO_PASSWORD', 'CraftDemo2026!'))
        self._user(os.environ.get('DEMO2_USERNAME', 'traveler'), os.environ.get('DEMO2_PASSWORD', 'CraftDemo2026!'))
        admin_password = os.environ.get('ADMIN_PASSWORD')
        if admin_password:
            admin = self._user(os.environ.get('ADMIN_USERNAME', 'admin'), admin_password)
            if not admin.is_staff:
                admin.is_staff = admin.is_superuser = True
                admin.save()

        Craft.objects.filter(owner=user, name__in=OBSOLETE_DEMO_CRAFTS).delete()
        for data in CRAFTS:
            data = dict(data)
            tags, image, parts = data.pop('tags'), data.pop('image'), data.pop('parts', [])
            category = Category.objects.get(name=data.pop('category'))
            craft, _ = Craft.objects.update_or_create(
                name=data['name'], owner=user, defaults={**data, 'category': category})
            craft.tags.set([Tag.objects.get_or_create(name=t)[0] for t in tags])
            craft.parts.all().delete()
            CraftPart.objects.bulk_create(
                CraftPart(craft=craft, name=n, materials=m, position=i) for i, (n, m) in enumerate(parts))
            # Re-attach the photo when it is missing, e.g. after a redeploy wiped the container's disk.
            path = IMAGE_DIR / image
            if path.exists() and not (craft.image and craft.image.storage.exists(craft.image.name)):
                with path.open('rb') as f:
                    craft.image.save(image, File(f), save=True)
        self.stdout.write(self.style.SUCCESS(f'Seeded {len(CRAFTS)} crafts and demo users.'))

    @staticmethod
    def _user(username, password):
        user, created = get_user_model().objects.get_or_create(username=username)
        if created:
            user.set_password(password)
            user.save()
        return user
