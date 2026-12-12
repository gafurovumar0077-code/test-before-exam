from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializer import *
# Create your views here.


@api_view(['POST'])
@login_required
def add_category(request):
    name = request.data.get("name")
    if not name:
        return Response({"message":"wrong enter of name"})
    name = Category.objects.create(name=name)
    return Response({"message":"task created successfully", "id":name.id, "name":name.name}, status=status.HTTP_200_OK)



@api_view(['GET'])
@login_required
def show_category(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['PUT'])
@login_required
def update_categories(request, pk):
    category = Category.objects.filter(id=pk).first()
    if not category:
        return Response({'message':"category not found"}, status=status.HTTP_400_BAD_REQUEST)
    serializer = CategorySerializer(category, data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['DELETE'])
@login_required
def delete_cateogry(request, pk):
    category = Category.objects.filter(id=pk).first()
    if not category:
        return Response({"error":"categor not found"}, status=status.HTTP_404_NOT_FOUND)
    category.delete()
    return Response({"message":"category deleted successfully"}, status=status.HTTP_200_OK)



@api_view(['POST'])
@login_required
def add_vacansiya(request):
    title = request.data.get("title")
    description = request.data.get("description")
    salary = request.data.get("salary")
    category_id = request.data.get("category")
    
    if not title or not description or not salary or not category_id:
        return Response({"message": "please enter all fields"}, status=status.HTTP_400_BAD_REQUEST)
    category = Category.objects.filter(id=category_id).first()
    if not category:
        return Response({"message": "category not found"}, status=status.HTTP_404_NOT_FOUND)
    vacansiya = Vacansiya.objects.create(title=title, description=description, salary=salary, category=category, user=request.user)
    return Response({
        "message": "vacansiya created successfully",
        "id": vacansiya.id,
        "title": vacansiya.title
    }, status=status.HTTP_200_OK)



@api_view(['GET'])
@login_required
def show_vacansiya(request):
    vacansiyas = Vacansiya.objects.all()
    serializer = VacansiyaSerializer(vacansiyas, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['PUT'])
@login_required
def update_vacansiya(request, pk):
    vacansiya = Vacansiya.objects.filter(id=pk).first()
    if not vacansiya:
        return Response({"message": "vacansiya not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = VacansiyaSerializer(vacansiya, data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['DELETE'])
@login_required
def delete_vacansiya(request, pk):
    vacansiya = Vacansiya.objects.filter(id=pk).first()
    if not vacansiya:
        return Response({"message": "vacansiya not found"}, status=status.HTTP_404_NOT_FOUND)
    vacansiya.delete()
    return Response({"message": "vacansiya deleted successfully"}, status=status.HTTP_200_OK)

    