from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from Ecomapi.views import (
    TaskViewSet, ProductViewSet, RegisterView, MyTokenObtainPairView
)

router = DefaultRouter()
router.register('tasks', TaskViewSet)
router.register('products', ProductViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include([
        path('', include(router.urls)),

        # ✅ Auth routes
        path('register/', RegisterView.as_view(), name='register'),
        path('token/', MyTokenObtainPairView.as_view(), name='custom_token_obtain_pair'),
    ])),
]
