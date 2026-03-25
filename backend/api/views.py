from rest_framework import viewsets, permissions, status, generics
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import User, Complaint, Department, ResolutionProof
from .serializers import UserSerializer, ComplaintSerializer, DepartmentSerializer, ResolutionProofSerializer
from ml_worker.tasks import process_complaint_ai, HAS_CELERY

class UserCreateView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (permissions.AllowAny,)

class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class ComplaintViewSet(viewsets.ModelViewSet):
    queryset = Complaint.objects.all().order_by('-priority_score', '-created_at')
    serializer_class = ComplaintSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

    def perform_create(self, serializer):
        complaint = serializer.save(user=self.request.user)
        if HAS_CELERY:
            process_complaint_ai.delay(complaint.id)
            print(f"[AI] Task queued for Complaint {complaint.id}")
        else:
            # No Redis – run AI synchronously (local dev)
            process_complaint_ai(complaint.id)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def upvote(self, request, pk=None):
        complaint = self.get_object()
        user = request.user
        if user in complaint.upvoted_by.all():
            complaint.upvoted_by.remove(user)
            complaint.votes -= 1
        else:
            complaint.upvoted_by.add(user)
            complaint.votes += 1
        
        complaint.calculate_priority()
        return Response({'status': 'vote recorded', 'votes': complaint.votes})

class ResolutionProofViewSet(viewsets.ModelViewSet):
    queryset = ResolutionProof.objects.all()
    serializer_class = ResolutionProofSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        if not request.user.is_authority:
            return Response({'error': 'Only authorities can resolve complaints.'}, status=status.HTTP_403_FORBIDDEN)
        return super().create(request, *args, **kwargs)
