import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ComplaintService } from '../../services/complaint.service';
import { Complaint } from '../../models/models';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.css',
})
export class Dashboard implements OnInit {
  complaints: Complaint[] = [];
  loading = true;

  get total() { return this.complaints.length; }
  get open() { return this.complaints.filter(c => c.status === 'OPEN').length; }
  get inProgress() { return this.complaints.filter(c => c.status === 'IN_PROGRESS').length; }
  get resolved() { return this.complaints.filter(c => c.status === 'RESOLVED').length; }
  get aiVerified() { return this.complaints.filter(c => c.yolo_verified).length; }

  constructor(private complaintService: ComplaintService) {}

  ngOnInit() {
    this.complaintService.getComplaints().subscribe({
      next: data => { this.complaints = data; this.loading = false; },
      error: () => { this.loading = false; }
    });
  }

  getStatusClass(status: string) {
    return {
      'status-open': status === 'OPEN',
      'status-progress': status === 'IN_PROGRESS',
      'status-resolved': status === 'RESOLVED'
    };
  }
}
