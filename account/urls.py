from django.urls import path
from account.views import RegisterView, CustomLoginView, CustomLogoutView


urlpatterns = [
    # path('', HomeView.as_view(), name='home'),
    # path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('register/', RegisterView.as_view(), name='register'),

    # Django built-in authentication views
    # path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),

]