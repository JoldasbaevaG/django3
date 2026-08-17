from django.urls import path
from .views import d,j,a,n,g

urlpatterns = [
    path('D', d),
    path('J', j),
    path('A', a),
    path('N', n),
    path('G', g),
]
