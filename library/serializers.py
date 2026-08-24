from rest_framework import serializers
from .models import Book, Author,Category





class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'
        author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author', 
        write_only=True)
       

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True
    )
    category = CategorySerializer(read_only=True)
    class Meta:
        model = Book
        fields = '__all__'

        