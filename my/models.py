from django.db import models

class Photo(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='photos/')  # stored in media/photos/
    description = models.TextField(blank=True)

    def _str_(self):
        return self.title