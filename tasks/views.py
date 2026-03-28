from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import PermissionDenied
from .models import Tasks
from .serializers import TaskSerializer

class TaskViewSets(viewsets.ModelViewSet):

    serializer_class = TaskSerializer

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return Tasks.objects.all()
        elif user.role == 'LEADER':
            return Tasks.objects.filter(created_by = user)
        elif user.role == 'MEMBER':
            return Tasks.objects.filter(assigned_to = user)
        return Tasks.objects.none()
    
    def perform_update(self, serializer):
        user = self.request.user
        task = self.get_object()

        if user.role == "ADMIN":
            serializer.save()

        elif user.role == 'LEADER' and task_created_by == user:
            serializer.save()
        elif user.role == 'MEMBER' and task_assigned_to == user:
            serializer.save(status = serializer.validated_date.get('status', task_status)) 


    def perform_create(self, serializer):
        user = self.request.user

        if user == ['ADMIN', 'LEADER']:
            serializer.save(created_by = user)

        else:
            raise PermissionDenied('Only Admin and Leaders can create tasks.')    



        


