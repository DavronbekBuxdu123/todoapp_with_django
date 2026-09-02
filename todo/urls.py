from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    ChangePasswordAPIView,
    ProfileAPIView,
    RegisterAPIView,
    TodoDetailAPIView,
    TodoListCreateAPIView,
)
urlpatterns = [
    path('auth/register/', RegisterAPIView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', ProfileAPIView.as_view(), name='profile'),
    path(
        'auth/change-password/',
        ChangePasswordAPIView.as_view(),
        name='change_password',
    ),
    path('todos/', TodoListCreateAPIView.as_view(), name='todo_list_create'),
    path('todos/<int:pk>/', TodoDetailAPIView.as_view(), name='todo_detail'),
]