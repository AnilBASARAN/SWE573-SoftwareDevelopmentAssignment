
from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Craft(models.Model):
    tags = models.ManyToManyField(Tag, blank=True, related_name='crafts')
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                              on_delete=models.SET_NULL, related_name='crafts')
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, to_field='name', on_delete=models.PROTECT, related_name='crafts')
    location = models.CharField(max_length=200)
    materials = models.CharField(max_length=200)
    production_process = models.TextField(blank=True, default='')
    volume = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    weight = models.PositiveIntegerField(null=True, blank=True)

    image = models.ImageField(
        upload_to='crafts/',
        null=True,
        blank=True
    )

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.name


class CraftPart(models.Model):
    """A component of a craft made of its own materials, e.g. a walnut body with mother-of-pearl inlay."""
    craft = models.ForeignKey(Craft, on_delete=models.CASCADE, related_name='parts')
    name = models.CharField(max_length=100)
    materials = models.CharField(max_length=200, blank=True, default='')
    # Optional measurements of this part, in the same units as the craft (FR-07): grams and litres.
    weight = models.PositiveIntegerField(null=True, blank=True)
    volume = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    position = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['position', 'id']

    def __str__(self):
        return f'{self.craft.name}: {self.name}'


class StoredFile(models.Model):
    """An uploaded file kept in the database, so photos survive redeploys on hosts without a persistent disk."""
    name = models.CharField(max_length=255, unique=True)
    content = models.BinaryField()
    size = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
