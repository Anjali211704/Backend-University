
from django.http import JsonResponse
from django.core.cache import cache
from django.utils import timezone


def home(request):
    return JsonResponse({
        "message": "Django Caching and Testing API"
    })


def students(request):

    data = cache.get("student_records")

    if data is not None:
        return JsonResponse({
            "source": "Cache Hit",
            "data": data
        })

    data = {
        "students": [
            {"id": 1, "name": "Anjali", "course": "CSE"},
            {"id": 2, "name": "Riya", "course": "IT"},
            {"id": 3, "name": "Rahul", "course": "CSE"}
        ],
        "generated_at": timezone.now().isoformat()
    }

    cache.set("student_records", data, timeout=300)

    return JsonResponse({
        "source": "Cache Miss",
        "data": data
    })
