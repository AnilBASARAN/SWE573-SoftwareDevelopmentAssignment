import io

from django.contrib.auth import get_user_model
from PIL import Image
from rest_framework.test import APITestCase

from crafts.models import Category, StoredFile


class PhotoStorageTests(APITestCase):
    def test_uploaded_photo_is_stored_in_database_and_served(self):
        Category.objects.get_or_create(name='Textiles', defaults={'approved': True})
        user = get_user_model().objects.create_user(username='maker', password='test-password-123')
        self.client.force_authenticate(user=user)
        buffer = io.BytesIO()
        Image.new('RGB', (4, 4), 'red').save(buffer, format='PNG')
        buffer.name = 'bow.png'
        buffer.seek(0)
        response = self.client.post('/api/crafts/', {
            'name': 'Bow', 'description': 'Handmade', 'category': 'Textiles', 'location': 'Region',
            'materials': 'Wood', 'latitude': 40, 'longitude': 29, 'image': buffer,
        }, format='multipart')
        self.assertEqual(response.status_code, 201)
        stored = StoredFile.objects.get()
        self.assertTrue(response.data['image'].endswith('/media/' + stored.name))

        photo = self.client.get('/media/' + stored.name)
        self.assertEqual(photo.status_code, 200)
        self.assertEqual(photo['Content-Type'], 'image/png')
        self.assertEqual(photo.content, bytes(stored.content))
        self.assertEqual(self.client.get('/media/crafts/missing.png').status_code, 404)
