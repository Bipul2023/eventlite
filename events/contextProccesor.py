from .models import Bookmark

def bookmarkCount(request):
    if request.user.is_authenticated:
        count = Bookmark.objects.filter(user=request.user).count()
    else:
        count = 0
    return {'bookmarkCount': count}