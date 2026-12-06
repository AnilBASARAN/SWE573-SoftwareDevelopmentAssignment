from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase


class CraftAPITests(APITestCase):
    def setUp(self):
        self.payload = {
            'name': 'Test craft', 'description': 'Handmade',
            'category': 'Textiles', 'location': 'Test region',
            'materials': 'Wool', 'latitude': 40, 'longitude': 29,
        }

    def test_public_listing(self):
        self.assertEqual(self.client.get('/api/crafts/').status_code, 200)

    def test_anonymous_creation_denied(self):
        self.assertEqual(self.client.post('/api/crafts/', self.payload).status_code, 401)

    def test_authenticated_creation(self):
        user = get_user_model().objects.create_user(username='tester', password='test-password-123')
        self.client.force_authenticate(user=user)
        response = self.client.post('/api/crafts/', self.payload, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['name'], 'Test craft')
        # The owner is set by the server from the logged-in user and shown on the detail page.
        self.assertEqual(response.data['owner'], 'tester')
        response = self.client.post('/api/crafts/', {**self.payload, 'owner': 'someone-else'}, format='json')
        self.assertEqual(response.data['owner'], 'tester')

    def test_invalid_coordinates(self):
        user = get_user_model().objects.create_user(username='tester')
        self.client.force_authenticate(user=user)
        self.assertEqual(self.client.post('/api/crafts/', {**self.payload, 'latitude': 99}, format='json').status_code, 400)

    def test_coordinates_are_rounded_for_privacy(self):
        user = get_user_model().objects.create_user(username='precise')
        self.client.force_authenticate(user=user)
        response = self.client.post('/api/crafts/', {**self.payload, 'latitude': 41.012345, 'longitude': 28.978358}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual((response.data['latitude'], response.data['longitude']), (41.01, 28.98))
        response = self.client.patch(f"/api/crafts/{response.data['id']}/", {'latitude': 40.187654}, format='json')
        self.assertEqual(response.data['latitude'], 40.19)

    def test_registration_and_login(self):
        credentials = {'username': 'newcontributor', 'password': 'Strong-test-password-483!'}
        response = self.client.post('/api/auth/register/', credentials, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertIn('token', response.data)
        self.assertEqual(self.client.post('/api/auth/login/', credentials, format='json').status_code, 200)

    def test_owner_permissions(self):
        User = get_user_model()
        owner = User.objects.create_user(username='owner')
        other = User.objects.create_user(username='other')
        self.client.force_authenticate(user=owner)
        created = self.client.post('/api/crafts/', self.payload, format='json')
        self.assertEqual(created.status_code, 201)
        self.assertTrue(created.data['can_edit'])
        url = f"/api/crafts/{created.data['id']}/"
        self.client.force_authenticate(user=other)
        self.assertFalse(self.client.get(url).data['can_edit'])
        self.assertEqual(self.client.patch(url, {'name': 'Unauthorized'}, format='json').status_code, 403)
        self.assertEqual(self.client.delete(url).status_code, 403)
        self.client.force_authenticate(user=owner)
        self.assertEqual(self.client.patch(url, {'name': 'Updated'}, format='json').status_code, 200)
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_legacy_craft_cannot_be_claimed(self):
        from .models import Craft
        craft = Craft.objects.create(**{**self.payload, 'category': __import__('crafts.models', fromlist=['Category']).Category.objects.get(name=self.payload['category'])})
        user = get_user_model().objects.create_user(username='contributor')
        self.client.force_authenticate(user=user)
        url = f'/api/crafts/{craft.pk}/'
        self.assertEqual(self.client.patch(url, {'owner': user.pk}, format='json').status_code, 403)

    def test_logout_revokes_token(self):
        from rest_framework.authtoken.models import Token
        user = get_user_model().objects.create_user(username='logoutuser')
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        self.assertEqual(self.client.post('/api/auth/logout/').status_code, 204)
        self.assertFalse(Token.objects.filter(user=user).exists())
        self.assertEqual(self.client.post('/api/crafts/', self.payload).status_code, 401)

    def test_reusable_tags(self):
        from .models import Tag
        user = get_user_model().objects.create_user(username='tagger')
        self.client.force_authenticate(user=user)
        for name in ['First craft', 'Second craft']:
            response = self.client.post('/api/crafts/', {
                **self.payload, 'name': name, 'tag_names': 'Handmade, wool, handmade',
            }, format='json')
            self.assertEqual(response.status_code, 201)
            self.assertEqual(set(response.data['tags']), {'handmade', 'wool'})
        self.assertEqual(Tag.objects.count(), 2)
        url = f"/api/crafts/{response.data['id']}/"
        updated = self.client.patch(url, {'tag_names': ''}, format='json')
        self.assertEqual(updated.status_code, 200)
        self.assertEqual(updated.data['tags'], [])

    def test_production_and_volume(self):
        user = get_user_model().objects.create_user(username='maker')
        self.client.force_authenticate(user=user)
        response = self.client.post('/api/crafts/', {
            **self.payload, 'production_process': 'Hand shaped', 'volume': '1.250',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['volume'], '1.250')
        self.assertEqual(response.data['production_process'], 'Hand shaped')
        self.assertEqual(self.client.post('/api/crafts/', {
            **self.payload, 'volume': '-1',
        }, format='json').status_code, 400)

    def test_category_suggestion_requires_approval(self):
        from .models import Category
        user = get_user_model().objects.create_user(username='suggestor')
        self.client.force_authenticate(user=user)
        response = self.client.post('/api/crafts/categories/suggest/', {'name': 'Metalwork'}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertNotIn('Metalwork', self.client.get('/api/crafts/categories/').data)
        payload = {**self.payload, 'category': 'Metalwork'}
        self.assertEqual(self.client.post('/api/crafts/', payload, format='json').status_code, 400)
        Category.objects.filter(name='Metalwork').update(approved=True)
        self.assertEqual(self.client.post('/api/crafts/', payload, format='json').status_code, 201)

    def test_craft_parts(self):
        import json
        owner = get_user_model().objects.create_user(username='maker', password='test-password-123')
        self.client.force_authenticate(user=owner)
        parts = [{'name': 'Body', 'materials': 'Walnut'}, {'name': 'Inlay', 'materials': 'Mother-of-pearl'},
                 {'name': '', 'materials': ''}]
        response = self.client.post('/api/crafts/', {**self.payload, 'parts_json': json.dumps(parts)}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual([(p['name'], p['materials']) for p in response.data['parts']],
                         [('Body', 'Walnut'), ('Inlay', 'Mother-of-pearl')])
        url = f"/api/crafts/{response.data['id']}/"
        # Updating replaces the parts; leaving the field out keeps them.
        response = self.client.patch(url, {'parts_json': json.dumps([{'name': 'Lid', 'materials': 'Walnut'}])}, format='json')
        self.assertEqual([(p['name'], p['materials']) for p in response.data['parts']], [('Lid', 'Walnut')])
        response = self.client.patch(url, {'name': 'Inlaid box'}, format='json')
        self.assertEqual(len(response.data['parts']), 1)
        # A part needs a name, and invalid JSON is rejected.
        for bad in (json.dumps([{'name': '', 'materials': 'Silver'}]), 'not json', json.dumps({'name': 'x'})):
            response = self.client.patch(url, {'parts_json': bad}, format='json')
            self.assertEqual(response.status_code, 400)


    def test_part_weight_and_volume_are_optional(self):
        import json
        owner = get_user_model().objects.create_user(username='maker2', password='test-password-123')
        self.client.force_authenticate(user=owner)
        parts = [{'name': 'Body', 'materials': 'Walnut', 'weight': 520, 'volume': '0.750'},
                 {'name': 'Inlay', 'materials': 'Mother-of-pearl', 'weight': '', 'volume': None},
                 {'name': 'Hinges', 'materials': 'Brass', 'weight': '35'}]
        response = self.client.post('/api/crafts/', {**self.payload, 'parts_json': json.dumps(parts)}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual([(p['name'], p['weight'], p['volume']) for p in response.data['parts']],
                         [('Body', 520, '0.750'), ('Inlay', None, None), ('Hinges', 35, None)])
        url = f"/api/crafts/{response.data['id']}/"
        # Negative, fractional grams, more than 3 decimals of litres and text are rejected.
        for bad in ({'weight': -1}, {'weight': 1.5}, {'volume': '-0.1'}, {'volume': '0.1234'}, {'weight': 'heavy'}):
            response = self.client.patch(url, {'parts_json': json.dumps([{'name': 'Body', **bad}])}, format='json')
            self.assertEqual(response.status_code, 400, bad)
