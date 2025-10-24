from rest_framework import generics, permissions, status, viewsets
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, extend_schema_view
from .models import User, Role, Permission, RolePermission, UserRole
from .permissions import IsAdminRole
from .serializers import RegisterSerializer, UserSerializer, RoleSerializer, PermissionSerializer, \
    RolePermissionSerializer, UserRoleSerializer, LoginSerializer, ProfileSerializer


@extend_schema(
    summary="Регистрация нового пользователя",
    description="Создаёт нового пользователя с email и паролем.",
    tags=["auth"],
)
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(
    summary="Вход в систему",
    description="Авторизация по email и паролю. Возвращает JWT токены.",
    tags=["auth"],
)
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = LoginSerializer

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"detail": "Укажите email и пароль."}, status=400)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"detail": "Неверные учетные данные."}, status=400)

        if not user.check_password(password):
            return Response({"detail": "Неверные учетные данные."}, status=400)

        if not user.is_active:
            return Response({"detail": "Пользователь удален."}, status=403)

        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })


@extend_schema(
    summary="Выход из системы",
    description="Деактивирует refresh токен (черный список).",
    tags=["auth"],
)
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Вы успешно вышли из системы."}, status=205)
        except Exception:
            return Response({"detail": "Ошибка при выходе."}, status=400)


@extend_schema_view(
    get=extend_schema(summary="Получить профиль текущего пользователя"),
    patch=extend_schema(summary="Обновить профиль пользователя"),
    delete=extend_schema(summary="Деактивировать аккаунт")
)
class ProfileView(RetrieveUpdateDestroyAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def delete(self, request, *args, **kwargs):
        user = self.get_object()
        user.is_active = False
        user.save()

        refresh_token = request.data.get("refresh")
        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except Exception:
                pass

        return Response({"detail": "Аккаунт деактивирован."}, status=status.HTTP_204_NO_CONTENT)


""" Управление ролями и правами (только для администратора)"""


@extend_schema(tags=["admin/roles"])
class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAdminRole]


@extend_schema(tags=["admin/permissions"])
class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAdminRole]


@extend_schema(tags=["admin/user_roles"])
class UserRoleViewSet(viewsets.ModelViewSet):
    queryset = UserRole.objects.select_related("user", "role")
    serializer_class = UserRoleSerializer
    permission_classes = [IsAdminRole]
