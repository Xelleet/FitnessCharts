from django.urls import path
from .views import upload_file, analyze

urlpatterns = [
    path('', upload_file, name='upload'),
    path('analyze/', analyze, name='analyze'),
]
