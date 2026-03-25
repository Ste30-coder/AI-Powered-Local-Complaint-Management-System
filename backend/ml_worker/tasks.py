import os

try:
    from celery import shared_task
    HAS_CELERY = True
except ImportError:
    # Fallback decorator when celery is not installed
    def shared_task(func):
        return func
    HAS_CELERY = False

from api.models import Complaint, Department

# -------------------------------------------------------
# Lazy-init: MLService is loaded on FIRST task execution,
# not at module import time (prevents startup crash if
# torch/ultralytics is not installed yet).
# -------------------------------------------------------
_ml_service = None

def _get_ml_service():
    global _ml_service
    if _ml_service is None:
        from .ml_service import MLService
        _ml_service = MLService()
    return _ml_service


@shared_task
def process_complaint_ai(complaint_id):
    """Run YOLO + NLP on a complaint. Safe to call directly (no Celery needed)."""
    try:
        ml = _get_ml_service()
        complaint = Complaint.objects.get(id=complaint_id)

        # --- Image analysis (YOLO) ---
        image_result = ml.process_complaint_image(complaint.photo.path)
        complaint.yolo_verified = image_result['verified']
        complaint.yolo_labels = image_result['labels']

        # --- Text analysis (NLP) ---
        text_result = ml.process_complaint_text(complaint.description)
        complaint.sentiment_score = text_result['sentiment_score']
        complaint.urgency_tag = text_result['urgency_tag']

        # --- Auto-department mapping ---
        if not complaint.department:
            dept_name = ml.classify_department(complaint.description)
            dept, _ = Department.objects.get_or_create(name=dept_name)
            complaint.department = dept

        # --- Recalculate priority ---
        complaint.calculate_priority()
        complaint.save()

        print(f"[AI] ✔ Complaint {complaint_id} processed – score: {complaint.priority_score:.1f}")

    except Complaint.DoesNotExist:
        print(f"[AI] Complaint {complaint_id} not found.")
    except Exception as e:
        import traceback
        print(f"[AI] Error on Complaint {complaint_id}: {e}")
        traceback.print_exc()
