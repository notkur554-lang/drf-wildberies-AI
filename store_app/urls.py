from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryViewSet, SubCategoryViewSet, ProductListViewSet,
                    ProductDetailViewSet,ImageProductViewSet, ReviewViewSet, ReviewImageViewSet, CartViewSet,
                    CartItemViewSet, FavoriteViewSet,CustomLoginView,RegisterView,LogoutView)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



router = routers.DefaultRouter()
router.register(r'user-profile', UserProfileViewSet, basename='user-profile')
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'sub_category', SubCategoryViewSet, basename='sub_category')
router.register(r'image_product', ImageProductViewSet, basename='image_product')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'review_image', ReviewImageViewSet, basename='review_image')
router.register(r'favorite', FavoriteViewSet, basename='favorite')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('product/', ProductListViewSet.as_view(),name='product-list'),
    path('product/<int:pk>/', ProductDetailViewSet.as_view(),name='product-detail'),

    path('cart/', CartViewSet.as_view({'get': 'retrieve'}), name='cart_detail'),

    path('items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_item_list'),
    path('items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),
]


