from rest_framework import serializers
from .models import (UserProfile, Category, SubCategory, Product, ImageProduct,
                     Review, ReviewImage, Cart, CartItem, Favorite)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserSerializer.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name','category_image']

class SubCategorySerializers(serializers.ModelSerializer):
    category = CategorySerializers()

    class Meta:
        model = SubCategory
        fields = ['id', 'category', 'sub_category']

class ImageProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageProduct
        fields = ['id','image']


class ProductListSerializers(serializers.ModelSerializer):
    sub_category = SubCategorySerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id','product_name','sub_category','product_image',
                  'price','images_product','get_avg_rating','get_count_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_avg_rating()

class ProductDetailSerializers(serializers.ModelSerializer):
    sub_category = SubCategorySerializers()
    images_product = ImageProductSerializers(many=True, read_only=True)
    owner = UserProfileSerializers()

    class Meta:
        model = Product
        fields = ['id','product_name','sub_category','product_image','product_video',
                  'price','description','owner','images_product']

class ReviewImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewImage
        fields = ['id','image',]

class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    review_images = ReviewImageSerializers(read_only=True, many=True)

    class Meta:
        model = Review
        fields = ['id','user','product','comment','rating','review_images']

class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['product','quantity']

class CartItemSimpleSerializers(serializers.ModelSerializer):
    product = ProductDetailSerializers()
    sum_product = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['product','quantity','get_sum_product']

    def get_sum_product(self,obj):
        return obj.get_sum_product()

class CartSerializers(serializers.ModelSerializer):
    items = CartItemSimpleSerializers(read_only=True, many=True)
    user = UserProfileSerializers()
    get_all_sum = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items','get_all_sum']

    def get_all_sum(self,obj):
        return obj.get_all_sum()



class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'