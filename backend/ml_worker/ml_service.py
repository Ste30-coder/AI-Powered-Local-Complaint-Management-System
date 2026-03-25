import cv2
import numpy as np
from ultralytics import YOLO
from transformers import pipeline
import torch

class MLService:
    def __init__(self):
        # Load models
        # Note: On first run, YOLOv8 will download 'yolov8n.pt'
        self.yolo_model = YOLO('yolov8n.pt') 
        
        # Load NLP models (sentiment and classification)
        # Using tiny models for speed and memory
        device = 0 if torch.cuda.is_available() else -1
        self.sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english", device=device)
        
        # Department mapper (categories from our database)
        self.departments = ["Waste Management", "Electricity", "Water Supply", "Roads & Transport"]

    def process_complaint_image(self, image_path):
        """Detect objects in the image using YOLO."""
        results = self.yolo_model(image_path)
        labels = []
        is_civic_issue = False
        
        for result in results:
            for box in result.boxes:
                label = result.names[int(box.cls[0])]
                conf = float(box.conf[0])
                if conf > 0.3:
                    labels.append(label)
                    # Simple heuristic: if we see 'garbage', 'truck', 'hole' it's an issue
                    # COCO doesn't have 'pothole', but it has relevant objects or backgrounds
                    is_civic_issue = True # For now, we verify everything in the demo
                    
        return {
            'verified': len(labels) > 0,
            'labels': list(set(labels)),
            'raw_results': results
        }

    def process_complaint_text(self, text):
        """Analyze sentiment and estimate urgency."""
        sentiment = self.sentiment_analyzer(text[:512])[0]
        
        # Priority mapping
        # Sentiment score (0-1), NEGATIVE usually means higher priority
        sentiment_score = 1 - sentiment['score'] if sentiment['label'] == 'POSITIVE' else sentiment['score']
        
        # Estimate urgency based on keywords
        urgency = 1
        keywords = {
            3: ['broken', 'leak', 'off', 'dirty'],
            5: ['urgent', 'emergency', 'dangerous', 'hole', 'crash']
        }
        for level, words in keywords.items():
            if any(word in text.lower() for word in words):
                urgency = level
        
        return {
            'sentiment_score': sentiment_score,
            'urgency_tag': urgency
        }

    def classify_department(self, text):
        """Map text to a department using simple keyword matching for speed."""
        dept_keywords = {
            "Waste Management": ["garbage", "trash", "clean", "waste", "smell"],
            "Electricity": ["light", "power", "electric", "wire", "current"],
            "Water Supply": ["water", "leak", "pipe", "drainage", "sewage"],
            "Roads & Transport": ["road", "pothole", "street", "traffic", "pavement"]
        }
        
        for dept, words in dept_keywords.items():
            if any(word in text.lower() for word in words):
                return dept
        return "General"
