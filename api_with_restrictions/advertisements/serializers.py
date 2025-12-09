from django.contrib.auth.models import User
from rest_framework import serializers

from advertisements.models import Advertisement, AdvertisementStatusChoices


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name',
                  'last_name',)


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator',
                  'status', 'created_at', )

    def create(self, validated_data):
        """Метод для создания"""

        # Простановка значения поля создатель по-умолчанию.
        # Текущий пользователь является создателем объявления
        # изменить или переопределить его через API нельзя.
        # обратите внимание на `context` – он выставляется автоматически
        # через методы ViewSet.
        # само поле при этом объявляется как `read_only=True`
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Метод для валидации. Вызывается при создании и обновлении."""

        # Проверяем, что у пользователя не больше 10 открытых объявлений
        # Проверка только если создается новое объявление или меняется статус на OPEN
        status = data.get('status', AdvertisementStatusChoices.OPEN)
        user = self.context["request"].user
        
        # Если это создание или изменение статуса на OPEN
        if status == AdvertisementStatusChoices.OPEN:
            # Получаем текущие открытые объявления пользователя
            open_ads_count = Advertisement.objects.filter(
                creator=user,
                status=AdvertisementStatusChoices.OPEN
            ).count()
            
            # Если это обновление существующего объявления
            if self.instance:
                # Если меняем статус с другого на OPEN, проверяем лимит
                if self.instance.status != AdvertisementStatusChoices.OPEN:
                    if open_ads_count >= 10:
                        raise serializers.ValidationError(
                            'Превышен лимит открытых объявлений (максимум 10)'
                        )
            else:
                # Это создание нового объявления
                if open_ads_count >= 10:
                    raise serializers.ValidationError(
                        'Превышен лимит открытых объявлений (максимум 10)'
                    )

        return data
