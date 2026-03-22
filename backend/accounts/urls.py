from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import LoginView, LogoutView, RequestPasswordReset, ConfirmPasswordReset



urlpatterns = [
        path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
        path('api/logout/', LogoutView.as_view(),),
        path('api/login/', LoginView.as_view(),),
        path('api/password-reset/', RequestPasswordReset.as_view(),),
        path('api/password-reset-confirm/<int:uid>/<str:token>/', ConfirmPasswordReset.as_view(),)
    
]

