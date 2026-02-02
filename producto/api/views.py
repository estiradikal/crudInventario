from producto.api.serializers import ProductoSerializer
from producto.models import producto
from rest_framework import viewsets


class productoViewSet(viewsets.ModelViewSet):
    queryset=producto.objects.all()
    serializer_class=ProductoSerializer