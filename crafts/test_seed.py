import shutil
import tempfile

from django.core.management import call_command
from django.test import TestCase, override_settings

from crafts.models import Craft


class SeedDemoTests(TestCase):
    def setUp(self):
        self.media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.media, ignore_errors=True)

    def test_seed_is_idempotent_and_attaches_photos(self):
        with override_settings(MEDIA_ROOT=self.media):
            call_command('seed_demo', stdout=open('/dev/null', 'w'))
            call_command('seed_demo', stdout=open('/dev/null', 'w'))
            crafts = Craft.objects.filter(owner__username='demo')
            self.assertEqual(crafts.count(), 12)
            self.assertFalse(crafts.filter(image='').exists())
            self.assertTrue(all(c.image.storage.exists(c.image.name) for c in crafts))
            box = crafts.get(name='Mother-of-Pearl Inlaid Box')
            self.assertEqual([p.name for p in box.parts.all()], ['Body and lid', 'Inlay', 'Hinges'])
