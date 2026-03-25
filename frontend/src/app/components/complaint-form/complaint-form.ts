import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ComplaintService } from '../../services/complaint.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-complaint-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './complaint-form.html',
  styleUrl: './complaint-form.css',
})
export class ComplaintForm implements OnInit {
  description = '';
  photo: File | null = null;
  latitude: number | null = null;
  longitude: number | null = null;
  loading = false;
  imagePreview: string | null = null;

  constructor(private complaintService: ComplaintService, private router: Router) {}

  ngOnInit() {
    this.getCurrentLocation();
  }

  getCurrentLocation() {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition((position) => {
        this.latitude = position.coords.latitude;
        this.longitude = position.coords.longitude;
      });
    }
  }

  onFileChange(event: any) {
    if (event.target.files && event.target.files.length > 0) {
      this.photo = event.target.files[0];
      const reader = new FileReader();
      reader.onload = (e: any) => {
        this.imagePreview = e.target.result;
      };
      reader.readAsDataURL(this.photo!);
    }
  }

  onSubmit() {
    if (!this.description || !this.photo) {
      alert('Please fill all required fields');
      return;
    }

    this.loading = true;
    const formData = new FormData();
    formData.append('description', this.description);
    formData.append('photo', this.photo!);
    formData.append('latitude', (this.latitude || 0).toString());
    formData.append('longitude', (this.longitude || 0).toString());

    this.complaintService.submitComplaint(formData).subscribe({
      next: (res) => {
        this.loading = false;
        alert('Complaint submitted successfully! AI verification is in progress.');
        this.router.navigate(['/complaints']);
      },
      error: (err) => {
        console.error(err);
        this.loading = false;
        alert('Error submitting complaint.');
      }
    });
  }
}
