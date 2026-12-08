from django.urls import path
from rest_framework.routers import DefaultRouter
from . views import ProductViewSetView

router = DefaultRouter()
router.register('products' ,ProductViewSetView,basename='product')


urlpatterns = router.urls
   