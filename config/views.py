from django.http import JsonResponse

"""
The backend only serves the API. This home view stops http://127.0.0.1:8000/
showing a "Page not found" error, and lists what the API offers instead.
"""

def home(request):
    return JsonResponse({
        "message": "The backend is running. Open the app at http://localhost:3000",
        "endpoints": [
            "/api/purchase-table/",
            "/api/running-table/",
            "/api/sorn-table/",
            ],
        })
