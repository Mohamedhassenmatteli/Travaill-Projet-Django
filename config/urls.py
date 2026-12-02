"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import LoginView, LogoutView
from EntrepriseApp.views import ModifierProfile, SupprimerProfile, register
from ExpidationApp.api_views import ExpidationViewSet
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token 
from OffreApp.api_views import OffreViewSet
from VehiculesApp.api_views import VehiculeViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView 
router = DefaultRouter()
router.register('expeditions',ExpidationViewSet)
router.register('vehicules',VehiculeViewSet)
router.register('offres',OffreViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('expidation/', include('ExpidationApp.urls')),
    path('vehicules/', include('VehiculesApp.urls')),
    path("offre/",include("OffreApp.urls")),
    path('login/',LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',LogoutView.as_view(next_page='login'),name='logout'),
    path('register/',register,name='register'),
    path('profile/', ModifierProfile.as_view(), name='profile'),
    path('profile/delete/', SupprimerProfile.as_view(), name='profile_delete'),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/token/', obtain_auth_token),
    # path('api/auth/jwt/', TokenObtainPairView.as_view()), 
    # path('api/auth/jwt/refresh/', TokenRefreshView.as_view()),
]
