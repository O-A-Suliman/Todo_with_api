from django.shortcuts import render
from .models import Task
from .serializers import TaskSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.status import HTTP_400_BAD_REQUEST,HTTP_204_NO_CONTENT
from django.shortcuts import get_object_or_404

# Create your views here.
@api_view(['GET'])
def apiOverview(request):
	api_urls = {
		'List':'/task_list/',
		'Detail View':'/task_detail/<str:pk>/',
		'Create':'/task_create/',
		'Update':'/task_update/<str:pk>/',
		'Delete':'/task_delete/<str:pk>/',
		}

	return Response(api_urls)


@api_view(["GET"])
def task_list(request):
    tasks=Task.objects.all().order_by("-id")
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def task_create(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

@api_view(["PATCH"])
def task_update (request,pk):
    task=get_object_or_404(Task,id=pk)
    serializer=TaskSerializer(instance=task,data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def task_delete(request,pk):
    task=get_object_or_404(Task,id=pk)
    task.delete()
    return Response(status=HTTP_204_NO_CONTENT)

@api_view(["GET"])
def task_detail(request,pk):
    task=get_object_or_404(Task,id=pk)
    serializer=TaskSerializer(task,many=False)
    return Response(serializer.data)
