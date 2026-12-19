from django.test import TestCase
from django.urls import reverse

from .models import User

PASSWORD = 'Str0ng!Passw0rd'


def make_user(username, **flags):
    return User.objects.create_user(
        username=username, password=PASSWORD, first_name='Test', last_name=username,
        phone='0555000000', **flags
    )


class LoginTests(TestCase):
    def test_each_role_is_redirected_to_its_own_page(self):
        for username, flag, target in (
            ('stu', 'is_student', 'student'),
            ('tea', 'is_teacher', 'teacher'),
            ('hod', 'is_headdep', 'headdep'),
        ):
            make_user(username, **{flag: True})
            response = self.client.post(reverse('login_view'), {'username': username, 'password': PASSWORD})
            self.assertRedirects(response, reverse(target), msg_prefix=username)
            self.client.logout()

    def test_wrong_password_is_rejected(self):
        make_user('stu', is_student=True)
        response = self.client.post(reverse('login_view'), {'username': 'stu', 'password': 'nope'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid credentials')

    def test_user_without_role_cannot_sign_in(self):
        make_user('norole')
        response = self.client.post(reverse('login_view'), {'username': 'norole', 'password': PASSWORD})
        self.assertContains(response, 'no role yet')
        self.assertNotIn('_auth_user_id', self.client.session)


class RegistrationTests(TestCase):
    def test_register_creates_account_without_any_role(self):
        response = self.client.post(reverse('register'), {
            'username': 'newbie', 'email': 'n@example.com',
            'password1': PASSWORD, 'password2': PASSWORD,
        })
        self.assertRedirects(response, reverse('login_view'))
        user = User.objects.get(username='newbie')
        self.assertFalse(user.is_student or user.is_teacher or user.is_headdep)

    def test_role_and_staff_flags_cannot_be_self_assigned(self):
        self.client.post(reverse('register'), {
            'username': 'sneaky', 'email': 's@example.com',
            'password1': PASSWORD, 'password2': PASSWORD,
            'is_headdep': 'on', 'is_teacher': 'on', 'is_staff': 'on', 'is_superuser': 'on',
        })
        user = User.objects.get(username='sneaky')
        self.assertFalse(user.is_headdep or user.is_teacher or user.is_staff or user.is_superuser)

    def test_mismatched_passwords_are_rejected(self):
        response = self.client.post(reverse('register'), {
            'username': 'x', 'email': 'x@example.com', 'password1': PASSWORD, 'password2': 'different',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='x').exists())


class RolePageTests(TestCase):
    def test_anonymous_users_are_sent_to_login(self):
        for name in ('student', 'teacher', 'headdep'):
            self.assertEqual(self.client.get(reverse(name)).status_code, 302)

    def test_users_cannot_open_another_roles_page(self):
        make_user('stu', is_student=True)
        self.client.login(username='stu', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('student')).status_code, 200)
        self.assertRedirects(self.client.get(reverse('teacher')), reverse('login_view'))
        self.assertRedirects(self.client.get(reverse('headdep')), reverse('login_view'))


class UserAPITests(TestCase):
    def setUp(self):
        self.admin = make_user('admin', is_staff=True, is_superuser=True)
        self.alice = make_user('alice', is_student=True)
        self.bob = make_user('bob', is_teacher=True)

    def test_list_requires_admin(self):
        self.assertEqual(self.client.get(reverse('users')).status_code, 403)
        self.client.login(username='alice', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('users')).status_code, 403)
        self.client.login(username='admin', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('users')).status_code, 200)

    def test_users_cannot_be_created_through_the_api(self):
        self.client.login(username='admin', password=PASSWORD)
        response = self.client.post(reverse('users'), {'username': 'evil', 'password': 'x'})
        self.assertEqual(response.status_code, 405)
        self.assertFalse(User.objects.filter(username='evil').exists())

    def test_users_can_read_only_themselves(self):
        self.client.login(username='alice', password=PASSWORD)
        self.assertEqual(self.client.get(reverse('user', args=[self.alice.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('user', args=[self.bob.pk])).status_code, 403)

    def test_responses_never_include_credentials_or_permission_flags(self):
        self.client.login(username='admin', password=PASSWORD)
        body = self.client.get(reverse('user', args=[self.alice.pk])).json()
        for forbidden in ('password', 'is_superuser', 'is_staff', 'user_permissions', 'groups'):
            self.assertNotIn(forbidden, body)
