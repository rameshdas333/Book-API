from rest_framework.routers import DefaultRouter, path
from .views import CategoryViewSet, AuthorViewSet, BookViewSet
from django.urls import include, path



router = DefaultRouter()
router.register('category', CategoryViewSet)
router.register('author', AuthorViewSet)
router.register('book', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]