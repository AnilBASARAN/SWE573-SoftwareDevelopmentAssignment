import json
import math
from decimal import Decimal, InvalidOperation
from rest_framework import serializers
from .models import Craft, CraftPart, Tag, Category
from django.db import transaction


class CraftPartSerializer(serializers.ModelSerializer):
    class Meta:
        model = CraftPart
        fields = ['name', 'materials', 'weight', 'volume']


class CraftSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(slug_field='name', queryset=Category.objects.filter(approved=True))
    volume = serializers.DecimalField(max_digits=10, decimal_places=3, min_value=0, required=False, allow_null=True)
    tags = serializers.SlugRelatedField(slug_field='name', many=True, read_only=True)
    tag_names = serializers.CharField(write_only=True, required=False, allow_blank=True, max_length=510)
    parts = CraftPartSerializer(many=True, read_only=True)
    # Parts are sent as a JSON list in one field, so they also work with multipart forms (photo upload).
    parts_json = serializers.CharField(write_only=True, required=False, allow_blank=True)

    def validate_parts_json(self, value):
        if not value.strip():
            return []
        try:
            items = json.loads(value)
        except json.JSONDecodeError:
            raise serializers.ValidationError('Parts must be a JSON list.')
        if not isinstance(items, list) or len(items) > 20:
            raise serializers.ValidationError('Use a list of at most 20 parts.')
        parts = []
        for item in items:
            if not isinstance(item, dict):
                raise serializers.ValidationError('Each part needs a name.')
            name = str(item.get('name') or '').strip()
            materials = str(item.get('materials') or '').strip()
            weight = self._part_weight(item.get('weight'))
            volume = self._part_volume(item.get('volume'))
            if not name and not materials and weight is None and volume is None:
                continue  # ignore empty rows from the form
            if not name or len(name) > 100 or len(materials) > 200:
                raise serializers.ValidationError('Each part needs a name (max 100 characters); materials max 200.')
            parts.append({'name': name, 'materials': materials, 'weight': weight, 'volume': volume})
        return parts

    @staticmethod
    def _part_weight(value):
        """Optional weight of a part in grams: a whole number of at least 0."""
        if value is None or str(value).strip() == '':
            return None
        try:
            number = Decimal(str(value).strip())
        except InvalidOperation:
            raise serializers.ValidationError('Part weight must be a number of grams.')
        if not number.is_finite() or number < 0 or number != number.to_integral_value() or number > 2147483647:
            raise serializers.ValidationError('Part weight must be a whole number of grams, 0 or more.')
        return int(number)

    @staticmethod
    def _part_volume(value):
        """Optional volume of a part in litres: at least 0, at most 3 decimal places."""
        if value is None or str(value).strip() == '':
            return None
        try:
            number = Decimal(str(value).strip())
        except InvalidOperation:
            raise serializers.ValidationError('Part volume must be a number of litres.')
        if not number.is_finite() or number < 0 or number >= Decimal('10000000') or number.as_tuple().exponent < -3:
            raise serializers.ValidationError('Part volume must be 0 or more litres, with at most 3 decimals.')
        return number

    @staticmethod
    def _set_parts(craft, parts):
        craft.parts.all().delete()
        getattr(craft, '_prefetched_objects_cache', {}).pop('parts', None)
        CraftPart.objects.bulk_create(
            CraftPart(craft=craft, position=i, **part) for i, part in enumerate(parts))

    def validate_tag_names(self, value):
        names = list(dict.fromkeys(name.strip().lower() for name in value.split(',') if name.strip()))
        if len(names) > 10 or any(len(name) > 50 for name in names):
            raise serializers.ValidationError('Use up to 10 tags, each at most 50 characters.')
        return names

    @transaction.atomic
    def create(self, validated_data):
        names = validated_data.pop('tag_names', [])
        parts = validated_data.pop('parts_json', [])
        craft = super().create(validated_data)
        craft.tags.set([Tag.objects.get_or_create(name=name)[0] for name in names])
        self._set_parts(craft, parts)
        return craft

    @transaction.atomic
    def update(self, instance, validated_data):
        names = validated_data.pop('tag_names', None)
        parts = validated_data.pop('parts_json', None)
        craft = super().update(instance, validated_data)
        if names is not None:
            craft.tags.set([Tag.objects.get_or_create(name=name)[0] for name in names])
        if parts is not None:
            self._set_parts(craft, parts)
        return craft

    can_edit = serializers.SerializerMethodField()
    owner = serializers.SlugRelatedField(slug_field='username', read_only=True)

    def get_can_edit(self, obj) -> bool:
        request = self.context.get('request')
        return bool(request and request.user.is_authenticated and obj.owner_id == request.user.pk)

    class Meta:
        model = Craft
        fields = ['id', 'name', 'description', 'category', 'location', 'materials',
                  'weight', 'volume', 'production_process', 'image', 'latitude', 'longitude', 'can_edit', 'owner', 'tags', 'tag_names', 'parts', 'parts_json']

    def validate_image(self, value):
        if value and value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError('Image must be at most 5 MB.')
        return value

    def validate(self, attrs):
        lat = attrs.get('latitude', getattr(self.instance, 'latitude', None))
        lon = attrs.get('longitude', getattr(self.instance, 'longitude', None))
        if (lat is None) != (lon is None):
            raise serializers.ValidationError('Provide both latitude and longitude.')
        if lat is not None and (not math.isfinite(lat) or not -85 <= lat <= 85):
            raise serializers.ValidationError({'latitude': 'Use a latitude between -85 and 85.'})
        if lon is not None and (not math.isfinite(lon) or not -180 <= lon <= 180):
            raise serializers.ValidationError({'longitude': 'Use a longitude between -180 and 180.'})
        # Privacy (NFR-06): store only an approximate location, about 1 km, whatever the client sends.
        for field in ('latitude', 'longitude'):
            if attrs.get(field) is not None:
                attrs[field] = round(attrs[field], 2)
        return attrs
