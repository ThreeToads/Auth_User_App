from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import RegisterView, LoginView, ProfileView, LogoutView, RoleViewSet, PermissionViewSet, UserRoleViewSet
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r"roles", RoleViewSet)
router.register(r"permissions", PermissionViewSet)
router.register(r"user-roles", UserRoleViewSet)

urlpatterns = [
                  path("register/", RegisterView.as_view(), name="register"),
                  path("login/", LoginView.as_view(), name="login"),
                  path("logout/", LogoutView.as_view(), name="logout"),
                  path("profile/", ProfileView.as_view(), name="profile"),
              ] + router.urls
