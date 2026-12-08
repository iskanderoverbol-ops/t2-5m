from datetime import date

from rest_framework import serializers

from .models import Author, Book


class AuthorSerializer(serializers.ModelSerializer):
    books_count = serializers.IntegerField(source="books.count", read_only=True)

    class Meta:
        model = Author
        fields = ["id", "name", "country", "birth_year", "books_count"]

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Имя должно содержать минимум 2 символа.")
        return value

    def validate_birth_year(self, value):
        if value is not None and not (1 <= value <= date.today().year):
            raise serializers.ValidationError("Укажите корректный год рождения.")
        return value


class BookSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.name", read_only=True)

    class Meta:
        model = Book
        fields = [
            "id", "title", "author", "author_name",
            "isbn", "published_year", "pages", "created_at",
        ]
        read_only_fields = ["created_at"]

    def validate_title(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Название не может быть пустым.")
        return value

    def validate_isbn(self, value):
        if not value.isdigit() or len(value) not in (10, 13):
            raise serializers.ValidationError("ISBN должен состоять из 10 или 13 цифр.")
        return value

    def validate_published_year(self, value):
        if not (1450 <= value <= date.today().year):
            raise serializers.ValidationError(
                f"Год издания должен быть от 1450 до {date.today().year}."
            )
        return value

    def validate_pages(self, value):
        if value < 1:
            raise serializers.ValidationError("Количество страниц должно быть больше 0.")
        return value