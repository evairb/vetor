from django.test import TestCase

from .models import User
from .serializers import RegisterSerializer, UserSerializer

class UserManagerTests(TestCase):

    def test_create_user(self):
        """Deve criar um usuário com e-mail e senha criptografada."""

        user = User.objects.create_user(
            email="analista@example.com",
            password="SenhaSegura123",
        )

        self.assertEqual(user.email, "analista@example.com")
        self.assertTrue(user.check_password("SenhaSegura123"))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_user_without_email(self):
        """Não deve permitir criar usuário sem e-mail."""

        with self.assertRaises(ValueError):
            User.objects.create_user(
                email="",
                password="SenhaSegura123",
            )

    def test_create_user_without_password(self):
        """Usuário sem senha deve receber uma senha inutilizável."""

        user = User.objects.create_user(
            email="usuario@example.com",
        )

        self.assertFalse(user.has_usable_password())

    def test_create_superuser(self):
        """Deve criar um superusuário com permissões administrativas."""

        user = User.objects.create_superuser(
            email="admin@example.com",
            password="SenhaSegura123",
        )

        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_active)

    def test_superuser_requires_is_staff(self):
        """Não deve permitir superusuário sem is_staff."""

        with self.assertRaises(ValueError):
            User.objects.create_superuser(
                email="admin@example.com",
                password="SenhaSegura123",
                is_staff=False,
            )

    def test_superuser_requires_is_superuser(self):
        """Não deve permitir superusuário sem is_superuser."""

        with self.assertRaises(ValueError):
            User.objects.create_superuser(
                email="admin@example.com",
                password="SenhaSegura123",
                is_superuser=False,
            )


class RegisterSerializerTests(TestCase):

    def test_register_user(self):
        """Deve cadastrar usuário com dados válidos."""

        serializer = RegisterSerializer(
            data={
                "email": "novo@example.com",
                "first_name": "Novo",
                "last_name": "Usuario",
                "password": "SenhaSegura123",
            }
        )

        self.assertTrue(serializer.is_valid(), serializer.errors)

        user = serializer.save()

        self.assertEqual(user.email, "novo@example.com")
        self.assertEqual(user.first_name, "Novo")
        self.assertTrue(user.check_password("SenhaSegura123"))

    def test_register_duplicate_email(self):
        """Não deve permitir e-mail já cadastrado."""

        User.objects.create_user(
            email="existente@example.com",
            password="SenhaSegura123",
        )

        serializer = RegisterSerializer(
            data={
                "email": "EXISTENTE@example.com",
                "password": "OutraSenha123",
            }
        )

        self.assertFalse(serializer.is_valid())
        self.assertIn("email", serializer.errors)

    def test_register_short_password(self):
        """Não deve aceitar senha menor que o mínimo definido."""

        serializer = RegisterSerializer(
            data={
                "email": "novo@example.com",
                "password": "123",
            }
        )

        self.assertFalse(serializer.is_valid())
        self.assertIn("password", serializer.errors)

    def test_register_invalid_email(self):
        """Não deve aceitar e-mail inválido."""

        serializer = RegisterSerializer(
            data={
                "email": "email-invalido",
                "password": "SenhaSegura123",
            }
        )

        self.assertFalse(serializer.is_valid())
        self.assertIn("email", serializer.errors)


class UserSerializerTests(TestCase):

    def test_user_data(self):
        """Deve retornar somente os dados públicos do usuário."""

        user = User.objects.create_user(
            email="pessoa@example.com",
            password="SenhaSegura123",
            first_name="Pessoa",
            last_name="Teste",
        )

        data = UserSerializer(user).data

        self.assertEqual(data["email"], "pessoa@example.com")
        self.assertEqual(data["first_name"], "Pessoa")

        self.assertNotIn("password", data)
        self.assertNotIn("is_superuser", data)

    def test_user_fields_are_read_only(self):
        """Os campos do serializer devem ser somente leitura."""

        serializer = UserSerializer()

        self.assertTrue(
            all(
                field.read_only
                for field in serializer.fields.values()
            )
        )
