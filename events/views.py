
# from django.views.generic import ListView
from django.views import View
from django.views.generic import DetailView, UpdateView, DeleteView, ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Prefetch
from django.urls import reverse_lazy, reverse
from .models import Event, Session, Bookmark, Comment
from accounts.mixins import UserOrganizerRequiredMixin, UserAttendeeRequiredMixin
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

class EventListView(LoginRequiredMixin, ListView):
    model = Event
    template_name = 'events.html'
    context_object_name = 'events'
    login_url = reverse_lazy('login')
    paginate_by = 3  
    def get_queryset(self):
        return Event.objects.select_related('organizer').all().order_by('-created_at')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['bookmarkedByUser'] = list(Bookmark.objects.filter(user=self.request.user).values_list('event', flat=True))
        return context

class EventDetailView(LoginRequiredMixin, DetailView):
    template_name = 'eventDetails.html'
    model = Event
    context_object_name = 'event'
    login_url = reverse_lazy('login')

    def get_queryset(self):
        return (
            Event.objects
            .select_related('organizer')
            .prefetch_related(Prefetch('sessions', queryset=Session.objects.all().order_by('starts_at')))
            .prefetch_related(
                Prefetch('comments', queryset=Comment.objects.select_related('author').order_by('-created_at'))
            )
            .order_by('-created_at')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sessions'] = self.object.sessions.all()
        context['comments'] = self.object.comments.all()
        return context

class SearchEventsView(LoginRequiredMixin, ListView):
    template_name = 'searchedEvents.html'
    model = Event
    context_object_name = 'events'
    login_url = reverse_lazy('login')
    paginate_by = 3  
    def get_queryset(self):
        return Event.objects.select_related('organizer').filter(title__icontains=self.request.GET.get('search')).order_by('-created_at')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['bookmarkedByUser'] = list(Bookmark.objects.filter(user=self.request.user).values_list('event', flat=True))
        context['searchText'] = self.request.GET.get('search')
        return context

class UserEventListView(LoginRequiredMixin,UserOrganizerRequiredMixin, ListView):
    template_name = 'user_event_list.html'
    model = Event
    context_object_name = 'events'
    login_url = reverse_lazy('login')
    def get_queryset(self):
        return Event.objects.filter(organizer=self.request.user).order_by('-created_at')

class UserEventCreateView(LoginRequiredMixin, UserOrganizerRequiredMixin, CreateView):
    model = Event
    template_name = 'user_event_list.html'
    fields = ['title', 'description', 'starts_at']
    login_url = reverse_lazy('login')
    success_url = reverse_lazy('user_events')

    def form_valid(self, form):

        title = form.cleaned_data.get('title')
        description = form.cleaned_data.get('description')
        starts_at = form.cleaned_data.get('starts_at')

        
        if not all([title, description, starts_at]):
            messages.error(self.request, "All fields are required.")
            return self.form_invalid(form)  
        
        form.instance.organizer = self.request.user
        messages.success(self.request, "Event created successfully!")
        return super().form_valid(form)

class UserEventUpdateView(LoginRequiredMixin,UserOrganizerRequiredMixin, UpdateView):
    model = Event
    template_name = 'user_event_list.html'
    fields = ['title', 'description', 'starts_at']
    login_url = reverse_lazy('login')
    success_url = reverse_lazy('user_events')

    def form_valid(self, form):
        messages.success(self.request, "Event updated successfully!")
        return super().form_valid(form)

class UserEventDeleteView(LoginRequiredMixin,UserOrganizerRequiredMixin, DeleteView):
    model = Event 
    template_name = 'user_event_list.html'
    success_url = reverse_lazy('user_events')
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Event deleted successfully!")
        return super().form_valid(form)

class EventDetailWithSessionsView(LoginRequiredMixin,UserOrganizerRequiredMixin, DetailView):
    template_name = 'sessions.html'
    model = Event
    context_object_name = 'event'
    login_url = reverse_lazy('login')

    def get_queryset(self):
        return (
            Event.objects
            .select_related('organizer')
            .prefetch_related(Prefetch('sessions', queryset=Session.objects.all().order_by('starts_at')))
            .prefetch_related(
                Prefetch('comments', queryset=Comment.objects.select_related('author').order_by('-created_at'))
            )
            .order_by('-created_at')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sessions'] = self.object.sessions.all()
        context['comments'] = self.object.comments.all()
        return context

class SessionCreateView(LoginRequiredMixin,UserOrganizerRequiredMixin, CreateView):
    model = Session
    template_name = 'sessions.html'
    fields = ['title', 'starts_at', 'ends_at']
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        event = get_object_or_404(Event, pk=self.kwargs['event_id'])
        form.instance.event = event
        messages.success(self.request, "Session created successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('user_event_detail', kwargs={'pk': self.kwargs['event_id']})

class SessionUpdateView(LoginRequiredMixin,UserOrganizerRequiredMixin, UpdateView):
    model = Session
    template_name = 'sessions.html'
    fields = ['title', 'starts_at', 'ends_at']
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Session updated successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('user_event_detail', kwargs={'pk': self.kwargs['event_id']})

class SessionDeleteView(LoginRequiredMixin,UserOrganizerRequiredMixin, DeleteView):
    model = Session
    template_name = 'sessions.html'
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Session deleted successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('user_event_detail', kwargs={'pk': self.kwargs['event_id']})


@method_decorator(csrf_exempt, name='dispatch')
class BookmarkToggleView(LoginRequiredMixin, UserAttendeeRequiredMixin, View):
    login_url = '/login/'  

    def post(self, request, *args, **kwargs):
        event_id = request.POST.get('event_id')

        if not event_id:
            return JsonResponse({'error': 'Event ID is required'}, status=400)
        try :
            event = get_object_or_404(Event, pk=event_id)
            
            bookmark, created = Bookmark.objects.get_or_create(user=request.user, event=event)

            if not created:
                bookmark.delete()
                return JsonResponse({
                    'message': 'Bookmark removed',
                    'bookmarked': False
                }, status=200)
            else:
                return JsonResponse({
                    'message': 'Event bookmarked successfully',
                    'bookmarked': True
                }, status=200)
        except Event.DoesNotExist:
            return JsonResponse({'error': 'Event not found'}, status=404)
            
@method_decorator(csrf_exempt, name='dispatch') 
class CommentView(LoginRequiredMixin, UserAttendeeRequiredMixin, View):
    login_url = '/login/' 

     
    def post(self, request, event_id):
        body = request.POST.get('body', '').strip()
        event = get_object_or_404(Event, id=event_id)
        print(body)
        if not body:
            return JsonResponse({"error": "Comment body cannot be empty."}, status=400)

        comment = Comment.objects.create(
            event=event,
            author=request.user,
            body=body
        )

        return JsonResponse({
            "message": "Comment added successfully.",
            "comment": {
                "id": comment.id,
                "author": comment.author.first_name + " " + comment.author.last_name,
                "body": comment.body,
                "created_at": comment.created_at.strftime("%b %d, %Y %H:%M"),
            }
        }, status=201)