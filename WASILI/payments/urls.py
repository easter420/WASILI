from rest_framework.routers import DefaultRouter
from .views import PaymentViewSet, daraja_callback
from django.urls import path, include

router = DefaultRouter()
router.register(r'', PaymentViewSet, basename='payments')

urlpatterns = [
    path('', include(router.urls)),
    path('daraja/callback/', daraja_callback, name='daraja_callback'),
]