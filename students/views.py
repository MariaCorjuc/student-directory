from django.http import JsonResponse
from django.views.decorators.http import require_GET

STUDENTS = [
    {"id": 1, "name": "Ana Popescu", "year": 3},
    {"id": 2, "name": "Radu Ionescu", "year": 3},
]


# TODO 1 (E2.c): importați și aplicați decoratorul require_GET pentru student_list.
@require_GET
def student_list(request):
    return JsonResponse({"items": STUDENTS})

@require_GET
def student_detail(request, student_id):
    # TODO 2 (E2.a): căutați student_id în STUDENTS; returnați JSON (200)
    # sau generați un răspuns 404 dacă studentul nu există.
    for student in STUDENTS:
            if student["id"] == student_id:
                return JsonResponse(student)
    return JsonResponse(
            {"detail": "Student not found"},
            status=404
        )

@require_GET
def health(request):
    # TODO 3 (E2.b): returnați codul 200 și obiectul JSON cerut în enunț.
    return JsonResponse({"status": "ok"}, status=200)
