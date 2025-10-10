
from rest_framework import viewsets

# Photo model and serializer are defined in the config app in this project
from config.models import Photo
from config.serializers import PhotoSerializer


class PhotoViewSet(viewsets.ModelViewSet):
    queryset = Photo.objects.all()
    serializer_class = PhotoSerializer

