from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView
from .views import CustomLoginView

urlpatterns = [
    path('registerform/', views.UserRegisterView.as_view(), name='register'),
    path('dummyform/', views.DummyView.as_view(), name='dummy'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]
