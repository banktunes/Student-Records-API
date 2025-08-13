from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
import json


@csrf_exempt
def students_list(request):
    if request.method == "GET":
        students = list(Student.objects.values())
        return JsonResponse(students, safe=False)

    if request.method == "POST":
        try:
            data = json.loads(request.body.decode("utf-8"))
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        required_fields = ["name", "level", "course"]
        if not all(field in data for field in required_fields):
            return JsonResponse({"error": "Missing fields"}, status=400)

        student = Student.objects.create(
            name=data["name"],
            level=data["level"],
            course=data["course"]
        )
        return JsonResponse({
            "message": "created",
            "student": {
                "id": student.id,
                "name": student.name,
                "level": student.level,
                "course": student.course
            }
        }, status=201)


@csrf_exempt
def student_detail(request, id):
    try:
        student = Student.objects.get(pk=id)
    except Student.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    if request.method == "GET":
        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "level": student.level,
            "course": student.course
        })

    if request.method == "PUT":
        try:
            data = json.loads(request.body.decode("utf-8"))
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        updated = False
        for field in ("name", "level", "course"):
            if field in data:
                setattr(student, field, str(data[field]))
                updated = True

        if updated:
            student.save() 
            return JsonResponse({"message": "updated"})
        else:
            return JsonResponse({"error": "No valid fields to update"}, status=400)

    if request.method == "DELETE":
        student.delete()
        return JsonResponse({"message": "deleted"})
