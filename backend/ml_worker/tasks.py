from celery import shared_task
from api.models import Complaint, Department
from .ml_service import MLService
import os

# Initialize ML service
ml_service = MLService()

@shared_task
def process_complaint_ai(complaint_id):
    try:
        complaint = Complaint.objects.get(id=complaint_id)
        
        # Analyze Image
        image_result = ml_service.process_complaint_image(complaint.photo.path)
        complaint.yolo_verified = image_result['verified']
        complaint.yolo_labels = image_result['labels']
        
        # Analyze Text
        text_result = ml_service.process_complaint_text(complaint.description)
        complaint.sentiment_score = text_result['sentiment_score']
        complaint.urgency_tag = text_result['urgency_tag']
        
        # Auto-department (if none assigned)
        if not complaint.department:
            dept_name = ml_service.classify_department(complaint.description)
            dept, _ = Department.objects.get_or_create(name=dept_name)
            complaint.department = dept
            
        # Final priority score
        complaint.calculate_priority()
        complaint.save()
        
        print(f"AI Success for Complaint {complaint_id}")
    except Exception as e:
        print(f"AI Error for Complaint {complaint_id}: {str(e)}")
