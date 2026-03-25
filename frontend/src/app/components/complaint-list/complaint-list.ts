import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ComplaintService } from '../../services/complaint.service';
import { Complaint } from '../../models/models';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-complaint-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './complaint-list.html',
  styleUrl: './complaint-list.css',
})
export class ComplaintList implements OnInit {
  complaints: Complaint[] = [];
  loading = true;

  constructor(
    private complaintService: ComplaintService,
    public auth: AuthService
  ) {}

  ngOnInit() {
    this.loadComplaints();
  }

  loadComplaints() {
    this.complaintService.getComplaints().subscribe({
      next: (data) => {
        this.complaints = data;
        this.loading = false;
      },
      error: (err) => {
        console.error(err);
        this.loading = false;
      }
    });
  }

  onUpvote(id: number) {
    if (!this.auth.isLoggedIn()) {
      alert('Please login to upvote.');
      return;
    }
    this.complaintService.upvote(id).subscribe({
      next: (res) => {
        const index = this.complaints.findIndex(c => c.id === id);
        if (index !== -1) {
          this.complaints[index].votes = res.votes;
        }
      }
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
