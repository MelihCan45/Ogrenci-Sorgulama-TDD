
from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    student_no = request.GET.get("student_no", "")
    student = find_student(STUDENTS, student_no)

    if not student_no:
        message = "Öğrenci numarası giriniz."
    elif student:
        message = "Öğrenci bulundu."
    else:
        message = "Öğrenci bulunamadı."

    return render(
        request,
        "students/search.html",
        {"student": student, "message": message},
    )
