from django.db import models

class Photo(models.Model):
    title = models.CharField(max_length=100)
    # store uploaded images under MEDIA_ROOT/pictures/
    image = models.ImageField(upload_to='pictures/')

    def __str__(self):
        return self.title
