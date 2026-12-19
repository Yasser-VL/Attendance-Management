from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from rest_framework import generics, permissions

from . import serializers
from .forms import LoginForm, SignUpForm
from .models import User

# Role flag on the user model -> URL name of that role's landing page.
ROLE_PAGES = (
    ('is_headdep', 'headdep'),
    ('is_teacher', 'teacher'),
    ('is_student', 'student'),
)


def role_page_for(user):
    """Return the URL name of the landing page for the user's role, or None if no role is assigned."""
    for flag, url_name in ROLE_PAGES:
        if getattr(user, flag):
            return url_name
    return None


def login_view(request):
    form = LoginForm(request.POST or None)
    msg = None
    if request.method == 'POST' and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        if user is None:
            msg = 'Invalid credentials.'
        else:
            target = role_page_for(user)
            if target is None:
                msg = 'Your account has no role yet. Ask an administrator to assign one.'
            else:
                login(request, user)
                return redirect(target)
    return render(request, 'login.html', {'form': form, 'msg': msg})


def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created. An administrator will assign your role before you can sign in.')
            return redirect('login_view')
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})


def _dashboard(request, flag, title):
    if not getattr(request.user, flag):
        return redirect('login_view')
    return render(request, 'dashboard.html', {'title': title})


@login_required(login_url='login_view')
def student(request):
    return _dashboard(request, 'is_student', 'Student space')


@login_required(login_url='login_view')
def teacher(request):
    return _dashboard(request, 'is_teacher', 'Teacher space')


@login_required(login_url='login_view')
def headdep(request):
    return _dashboard(request, 'is_headdep', 'Head of department space')


class IsAdminOrSelf(permissions.BasePermission):
    """Allow staff to read any user and everyone else only their own record."""

    def has_object_permission(self, request, view, obj):
        return bool(request.user and (request.user.is_staff or obj.pk == request.user.pk))


class UserAPIView(generics.ListAPIView):
    """List users (administrators only)."""
    serializer_class = serializers.UserSerializer
    queryset = User.objects.all().order_by('id')
    permission_classes = [permissions.IsAdminUser]


class UserRetrieveAPIView(generics.RetrieveAPIView):
    """Retrieve one user: administrators can read anyone, other users only themselves."""
    serializer_class = serializers.UserSerializer
    queryset = User.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsAdminOrSelf]
