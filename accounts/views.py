# accounts/views.py
from .forms import CustomUserCreationForm, CustomUserChangeForm
from django.urls import reverse_lazy, reverse
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import CustomUser


class SignUpView(generic.CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'accounts/signup.html'


class HomeView(LoginRequiredMixin, generic.TemplateView):
    template_name = 'accounts/home.html'


class ProfileView(LoginRequiredMixin, generic.DetailView):
    model = CustomUser
    template_name = 'accounts/profile.html'
    context_object_name = 'user_profile'

    def get_object(self):
        return self.request.user


class ProfileEditView(LoginRequiredMixin, generic.UpdateView):
    model = CustomUser
    form_class = CustomUserChangeForm
    template_name = 'accounts/profile_edit.html'
    context_object_name = 'user_profile'

    def get_object(self):
        return self.request.user

    def get_success_url(self):
        return reverse('profile')