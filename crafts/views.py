from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from rest_framework import serializers, status
from rest_framework.authtoken.models import Token
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, BasePermission, SAFE_METHODS, IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view, inline_serializer
from .models import Craft, Category
from .serializers import CraftSerializer


CRAFT_CREATE_EXAMPLE = OpenApiExample(
    'Create a craft with tags and parts',
    request_only=True,
    value={
        'name': 'Karagöz Shadow Puppet', 'description': 'Translucent leather figures used in shadow theatre.',
        'category': 'Woodwork', 'location': 'Bursa, Turkey', 'materials': 'Camel leather, natural dyes',
        'production_process': 'The leather is scraped thin, cut, dyed and joined with string.',
        'weight': 45, 'latitude': 40.18, 'longitude': 29.06, 'tag_names': 'shadow theatre, unesco',
        'parts_json': '[{"name": "Head and body", "materials": "Camel leather", "weight": 40, "volume": "0.020"},'
                      ' {"name": "Joints", "materials": "Cotton string"}]',
    },
)
CRAFT_RESPONSE_EXAMPLE = OpenApiExample(
    'Created craft',
    response_only=True,
    status_codes=['201'],
    value={
        'id': 21, 'name': 'Karagöz Shadow Puppet', 'description': 'Translucent leather figures used in shadow theatre.',
        'category': 'Woodwork', 'location': 'Bursa, Turkey', 'materials': 'Camel leather, natural dyes', 'weight': 45,
        'volume': None, 'production_process': 'The leather is scraped thin, cut, dyed and joined with string.',
        'image': None, 'latitude': 40.18, 'longitude': 29.06, 'can_edit': True, 'owner': 'demo',
        'tags': ['shadow theatre', 'unesco'],
        'parts': [{'name': 'Head and body', 'materials': 'Camel leather', 'weight': 40, 'volume': '0.020'},
                  {'name': 'Joints', 'materials': 'Cotton string', 'weight': None, 'volume': None}],
    },
)


@extend_schema_view(
    get=extend_schema(summary='List all crafts (public)'),
    post=extend_schema(summary='Create a craft (logged in)', examples=[CRAFT_CREATE_EXAMPLE, CRAFT_RESPONSE_EXAMPLE],
                       description='Send multipart/form-data to include a photo (field "image", max 5 MB). '
                                   'Coordinates are rounded to 2 decimals. Unapproved categories return 400.'),
)
class CraftListView(ListCreateAPIView):
    queryset = Craft.objects.select_related('category', 'owner').prefetch_related('tags', 'parts')
    serializer_class = CraftSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.method in SAFE_METHODS or (
            request.user.is_authenticated and obj.owner_id == request.user.pk
        )


@extend_schema_view(
    get=extend_schema(summary='Get one craft (public)'),
    put=extend_schema(summary='Replace a craft (owner only, otherwise 403)'),
    patch=extend_schema(summary='Update a craft (owner only, otherwise 403)'),
    delete=extend_schema(summary='Delete a craft (owner only, otherwise 403)'),
)
class CraftDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Craft.objects.select_related('category', 'owner').prefetch_related('tags', 'parts')
    serializer_class = CraftSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


class RegisterView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary='Create an account and get a token',
        request=inline_serializer('RegisterRequest', {'username': serializers.CharField(), 'password': serializers.CharField()}),
        responses={201: inline_serializer('TokenResponse', {'token': serializers.CharField()}),
                   400: OpenApiResponse(description='Username taken or password too weak')},
        examples=[OpenApiExample('Register', request_only=True, value={'username': 'elif_traveler', 'password': 'Kapadokya-Bursa-2026'}),
                  OpenApiExample('Token', response_only=True, status_codes=['201'], value={'token': '9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b'})],
    )
    def post(self, request):
        User = get_user_model()
        username = serializers.CharField(max_length=150)
        password = serializers.CharField(trim_whitespace=False, write_only=True)
        try:
            name = username.run_validation(request.data.get('username'))
            secret = password.run_validation(request.data.get('password'))
            user = User(username=name)
            user.full_clean(exclude=['password'])
            validate_password(secret, user)
            with transaction.atomic():
                user.set_password(secret)
                user.save()
                token = Token.objects.create(user=user)
        except ValidationError as exc:
            return Response({'detail': exc.messages}, status=400)
        except IntegrityError:
            return Response({'detail': 'Username already exists.'}, status=400)
        return Response({'token': token.key}, status=status.HTTP_201_CREATED)


class LogoutView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    @extend_schema(summary='Log out: delete the token on the server', request=None,
                   responses={204: OpenApiResponse(description='Token deleted'), 401: OpenApiResponse(description='Not logged in')})
    def post(self, request):
        request.auth.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class CategoryListView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(summary='List approved categories', responses={200: serializers.ListSerializer(child=serializers.CharField())},
                   examples=[OpenApiExample('Categories', response_only=True, value=['Ceramics', 'Glass', 'Textiles', 'Woodwork'])])
    def get(self, request):
        return Response(list(Category.objects.filter(approved=True).order_by('name').values_list('name', flat=True)))


class CategorySuggestionView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary='Suggest a new category (needs moderator approval)',
        request=inline_serializer('CategorySuggestionRequest', {'name': serializers.CharField(max_length=100)}),
        responses={201: inline_serializer('CategorySuggestionResponse', {'name': serializers.CharField(), 'approved': serializers.BooleanField()}),
                   200: OpenApiResponse(description='The category already exists (case-insensitive); it is returned')},
        examples=[OpenApiExample('Suggest', request_only=True, value={'name': 'Puppetry'}),
                  OpenApiExample('Suggested', response_only=True, status_codes=['201'], value={'name': 'Puppetry', 'approved': False})],
    )
    def post(self, request):
        name = serializers.CharField(max_length=100).run_validation(request.data.get('name'))
        existing = Category.objects.filter(name__iexact=name).first()
        if existing:
            return Response({'name': existing.name, 'approved': existing.approved})
        category, created = Category.objects.get_or_create(name=name)
        return Response({'name': category.name, 'approved': category.approved}, status=201 if created else 200)


def stored_file(request, path):
    """Serve an uploaded photo from the database (see crafts/storage.py)."""
    import mimetypes
    from django.http import Http404, HttpResponse
    from .models import StoredFile
    stored = StoredFile.objects.filter(name=path).first()
    if stored is None:
        raise Http404('File not found')
    response = HttpResponse(bytes(stored.content), content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
    response['Cache-Control'] = 'public, max-age=86400'
    return response
