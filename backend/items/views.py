from datetime import datetime
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from drf_spectacular.utils import extend_schema, OpenApiParameter
from .models import Record
from .serializers import RecordSerializer


class RecordListView(generics.ListAPIView):
    serializer_class = RecordSerializer

    ALLOWED_FILTER_COLUMNS = {'date', 'name', 'quantity', 'distance'}
    ALLOWED_CONDITIONS = {'equals', 'contains', 'gt', 'lt'}
    ALLOWED_SORT_FIELDS = {'name', 'quantity', 'distance'}

    def get_queryset(self):
        queryset = Record.objects.all()

        column = self.request.query_params.get('column')
        condition = self.request.query_params.get('condition')
        value = self.request.query_params.get('value')

        if column and condition and value is not None and value != '':
            if column not in self.ALLOWED_FILTER_COLUMNS:
                raise ValidationError({'column': 'Недопустимая колонка для фильтрации.'})
            if condition not in self.ALLOWED_CONDITIONS:
                raise ValidationError({'condition': 'Недопустимое условие фильтрации.'})

            typed_value = self._validate_and_cast(column, value)

            if condition == 'equals':
                queryset = queryset.filter(**{f"{column}": typed_value})
            elif condition == 'contains':
                if column != 'name':
                    raise ValidationError({'condition': 'Условие "содержит" применимо только к текстовому полю.'})
                queryset = queryset.filter(**{f"{column}__icontains": typed_value})
            elif condition == 'gt':
                if column == 'name':
                    raise ValidationError({'condition': 'Условие "больше" неприменимо к тексту.'})
                queryset = queryset.filter(**{f"{column}__gt": typed_value})
            elif condition == 'lt':
                if column == 'name':
                    raise ValidationError({'condition': 'Условие "меньше" неприменимо к тексту.'})
                queryset = queryset.filter(**{f"{column}__lt": typed_value})

        sort_by = self.request.query_params.get('sort_by')
        order = self.request.query_params.get('order', 'asc')

        if sort_by:
            if sort_by not in self.ALLOWED_SORT_FIELDS:
                raise ValidationError({'sort_by': 'Сортировка по данному полю запрещена.'})
            prefix = '-' if order == 'desc' else ''
            queryset = queryset.order_by(f"{prefix}{sort_by}")

        return queryset

    def _validate_and_cast(self, column, value):
        try:
            if column == 'quantity':
                return int(value)
            if column == 'distance':
                return float(value)
            if column == 'date':
                return datetime.strptime(value, '%Y-%m-%d').date()
            return str(value)
        except ValueError:
            raise ValidationError({'value': f'Некорректный формат значения для колонки {column}.'})

    @extend_schema(
        parameters=[
            OpenApiParameter(
                name='column', description='Колонка (date, name, quantity, distance)', required=False, type=str
            ),
            OpenApiParameter(
                name='condition', description='Условие (equals, contains, gt, lt)', required=False, type=str
            ),
            OpenApiParameter(name='value', description='Значение фильтра', required=False, type=str),
            OpenApiParameter(
                name='sort_by', description='Поле сортировки (name, quantity, distance)', required=False, type=str
            ),
            OpenApiParameter(name='order', description='Направление (asc, desc)', required=False, type=str),
        ]
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)
