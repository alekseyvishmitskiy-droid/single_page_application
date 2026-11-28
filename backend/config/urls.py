from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from items.views import RecordListView

urlpatterns = [
    path('api/records/', RecordListView.as_view(), name='record-list'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
