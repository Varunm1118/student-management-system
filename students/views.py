from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer

# Create your views here.
def index(request):
    return render(request, 'index.html')

#Get all Students
@api_view(['GET'])
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)

    return Response(serializer.data)

#Add Student
@api_view(['POST'])
def add_student(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)

#Delete Student
@api_view(['DELETE'])
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return Response("Deleted")

#Update Student
@api_view(['PUT'])
def update_student(request, id):
    student = Student.objects.get(id=id)

    serializer = StudentSerializer(student, data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)


