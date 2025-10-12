from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# ✅ Simple homepage view
def home(request):
    return JsonResponse({
        "message": "Welcome to the Notes API 🚀",
        "available_endpoints": {
            "register_user": "/api/register/",
            "login_user": "/api/token/",
            "notes_list": "/api/notes/",
            "create_note": "/api/notes/",
            "get_update_delete_note": "/api/notes/<id>/"
        }
    })

urlpatterns = [
    path('', home),  # 👈 this line handles the empty URL
    path('admin/', admin.site.urls),
    path('api/', include('users.urls')),
    path('api/', include('notes.urls')),
]
