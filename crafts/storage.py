"""Django storage backend that keeps uploaded files in the database.

Render's free web services have no persistent disk: every deploy starts from a
fresh container and files written to MEDIA_ROOT are lost. PostgreSQL is
persistent, so photos are stored there (max 5 MB each, see CraftSerializer).
Trade-off: the database grows with the photos and they are served by Django;
object storage (e.g. S3) would be the next step for a larger system.
"""
from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class DatabaseStorage(Storage):
    def _model(self):
        from .models import StoredFile  # imported lazily: storage is loaded before the app registry
        return StoredFile

    def _open(self, name, mode='rb'):
        stored = self._model().objects.get(name=name)
        return ContentFile(bytes(stored.content), name=name)

    def _save(self, name, content):
        if hasattr(content, 'seek'):
            content.seek(0)
        data = content.read()
        self._model().objects.create(name=name, content=data, size=len(data))
        return name

    def exists(self, name):
        return self._model().objects.filter(name=name).exists()

    def delete(self, name):
        self._model().objects.filter(name=name).delete()

    def size(self, name):
        return self._model().objects.values_list('size', flat=True).get(name=name)

    def url(self, name):
        return settings.MEDIA_URL + name
