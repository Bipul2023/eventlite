from django.urls import path
from .views import EventListView, UserEventListView, UserEventUpdateView, UserEventDeleteView, UserEventCreateView, EventDetailWithSessionsView, SessionCreateView, SessionUpdateView, SessionDeleteView, EventDetailView, BookmarkToggleView, CommentView, SearchEventsView
urlpatterns = [
    # For all users
    path('', EventListView.as_view(), name='events'),
    path('event/<int:pk>/', EventDetailView.as_view(), name='event_detail'),
    path('search/', SearchEventsView.as_view(), name='search_events'),

    # User who have role as organizer can perform crud operation on events and session
    path('user_events/', UserEventListView.as_view(), name='user_events'),
    path('user_events/create/', UserEventCreateView.as_view(), name='user_event_create'),
    path('user_events/update/<int:pk>/', UserEventUpdateView.as_view(), name='user_event_update'),
    path('user_events/delete/<int:pk>/', UserEventDeleteView.as_view(), name='user_event_delete'),
    # Session related urls
    path('user_event/<int:pk>/', EventDetailWithSessionsView.as_view(), name='user_event_detail'),
    path('user_event/<int:event_id>/session/create/', SessionCreateView.as_view(), name='session_create'),
    path('user_event/<int:event_id>/session/update/<int:pk>/', SessionUpdateView.as_view(), name='session_update'),
    path('user_event/<int:event_id>/session/delete/<int:pk>/', SessionDeleteView.as_view(), name='session_delete'),

    # User can perform bookmark and comment operation on events
    path('bookmark/', BookmarkToggleView.as_view(), name='bookmark_toggle'),
    path('comment/<int:event_id>/', CommentView.as_view(), name='comment'),
]
