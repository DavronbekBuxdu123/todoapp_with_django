from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Todo
from .serializers import (
    ChangePasswordSerializer,
    RegisterSerializer,
    TodoSerializer,
    UserProfileSerializer,
)

class RegisterAPIView(APIView):

  permission_classes = [AllowAny]

  @extend_schema(
      request=RegisterSerializer, responses={201: RegisterSerializer}
  )
  def post(self, request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(
          {'message': "Foydalanuvchi muvaffaqiyatli ro'yxatdan o'tdi"},
          status=status.HTTP_201_CREATED,
      )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileAPIView(APIView):

  permission_classes = [IsAuthenticated]

  @extend_schema(responses={200: UserProfileSerializer})
  def get(self, request):
    serializer = UserProfileSerializer(request.user)
    return Response(serializer.data)

  @extend_schema(
      request=UserProfileSerializer, responses={200: UserProfileSerializer}
  )
  def patch(self, request):
    serializer = UserProfileSerializer(
        request.user, data=request.data, partial=True
    )
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class ChangePasswordAPIView(APIView):
  permission_classes = [IsAuthenticated]

  @extend_schema(request=ChangePasswordSerializer)
  def post(self, request):
    serializer = ChangePasswordSerializer(data=request.data)
    if serializer.is_valid():
      user = request.user
      
      data = serializer.validated_data  
      old_password = data.get('old_password')
      new_password = data.get('new_password')

      if not user.check_password(old_password):
        return Response(
            {'error': "Eski parol noto'g'ri!"},
            status=status.HTTP_400_BAD_REQUEST,
        )

      user.set_password(new_password)
      user.save()
      return Response(
          {'message': "Parol muvaffaqiyatli o'zgartirildi"},
          status=status.HTTP_200_OK,
      )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class TodoListCreateAPIView(APIView):

  permission_classes = [IsAuthenticated]

  @extend_schema(responses={200: TodoSerializer(many=True)})
  def get(self, request):
    todos = Todo.objects.filter(user=request.user)
    serializer = TodoSerializer(todos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

  @extend_schema(request=TodoSerializer, responses={201: TodoSerializer})
  def post(self, request):
    serializer = TodoSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save(user=request.user)
      return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TodoDetailAPIView(APIView):

  permission_classes = [IsAuthenticated]

  def get_object(self, pk, user):
    try:
      return Todo.objects.get(pk=pk, user=user)
    except Todo.DoesNotExist:
      return None

  @extend_schema(responses={200: TodoSerializer})
  def get(self, request, pk):
    todo = self.get_object(pk, request.user)
    if not todo:
      return Response(
          {'error': "Todo topilmadi!"}, status=status.HTTP_404_NOT_FOUND
      )
    serializer = TodoSerializer(todo)
    return Response(serializer.data)

  @extend_schema(request=TodoSerializer, responses={200: TodoSerializer})
  def patch(self, request, pk):
    todo = self.get_object(pk, request.user)
    if not todo:
      return Response(
          {'error': "Todo topilmadi!"}, status=status.HTTP_404_NOT_FOUND
      )

    serializer = TodoSerializer(todo, data=request.data, partial=True)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

  @extend_schema(responses={204: None})
  def delete(self, request, pk):
    todo = self.get_object(pk, request.user)
    if not todo:
      return Response(
          {'error': "Todo topilmadi!"}, status=status.HTTP_404_NOT_FOUND
      )

    todo.delete()
    return Response(
        {'message': "Todo o'chirildi"}, status=status.HTTP_204_NO_CONTENT
    )