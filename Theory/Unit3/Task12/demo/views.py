from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "message": "Custom Middleware is working"
    })


def about(request):
    return JsonResponse({
        "message": "This is the About page"
    })


def students(request):
    return JsonResponse({
        "students": [
            {"id": 1, "name": "Anjali"},
            {"id": 2, "name": "Riya"},
            {"id": 3, "name": "Rahul"}
        ]
    })