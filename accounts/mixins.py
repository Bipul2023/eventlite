from django.shortcuts import redirect
from django.urls import reverse_lazy

class UserOrganizerRequiredMixin:

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.profile.role != 'Organizer':
            return redirect('events')

        return super().dispatch(request, *args, **kwargs)

class UserAttendeeRequiredMixin:

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.profile.role != 'Attendee':
            return redirect('events')

        return super().dispatch(request, *args, **kwargs)