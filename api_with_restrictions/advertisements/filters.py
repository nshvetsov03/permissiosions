import django_filters
from django_filters import DateFromToRangeFilter
from .models import Advertisement


class AdvertisementFilter(django_filters.FilterSet):
    # Фильтр по диапазону дат (от и до)
    created_at = DateFromToRangeFilter()

    class Meta:
        model = Advertisement
        fields = ['status', 'created_at']