from django.views.generic.edit import CreateView
from django.views.generic.base import TemplateView
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.core.mail import send_mail
from django.conf import settings

from .models import User
from .forms import RegisterForm


# ✅ Register View
class UserRegisterView(CreateView):
    model = User
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')


# ✅ Dummy View
class DummyView(TemplateView):
    template_name = 'accounts/dummy.html'


# ✅ Login View
class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = False

    def form_valid(self, form):
        user = form.get_user()
        selected_type = self.request.POST.get('login_type')

        if selected_type == "Admin" and not user.is_staff:
            form.add_error(None, "You are not an admin user.")
            return self.form_invalid(form)

        if selected_type == "User" and user.is_staff:
            form.add_error(None, "You are an admin. Please login as admin.")
            return self.form_invalid(form)

        login(self.request, user)

        if user.email:
            send_mail(
                subject="Login Alert - Car Rental App",
                message=f"""
Hi {user.first_name},

You have successfully logged into your Car Rental account.

If this wasn't you, please reset your password immediately.

Thank you,
Car Rental Team
                """,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=False,
            )

        return super().form_valid(form)

    def get_success_url(self):
        if self.request.user.is_staff:
            return reverse_lazy('myadmin:list-cars')   # ✅ custom admin
        return reverse_lazy('car-list')               # normal user



