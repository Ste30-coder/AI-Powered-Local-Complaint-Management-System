import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Complaint, Department, ResolutionProof } from '../models/models';

@Injectable({
  providedIn: 'root'
})
export class ComplaintService {
  private apiUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  getComplaints(): Observable<Complaint[]> {
    return this.http.get<Complaint[]>(`${this.apiUrl}/complaints/`);
  }

  getDepartments(): Observable<Department[]> {
    return this.http.get<Department[]>(`${this.apiUrl}/departments/`);
  }

  submitComplaint(formData: FormData): Observable<Complaint> {
    const headers = new HttpHeaders({
        //'Content-Type': 'multipart/form-data' // Note: Angular automatically sets this if using FormData
    });
    return this.http.post<Complaint>(`${this.apiUrl}/complaints/`, formData);
  }

  upvote(complaintId: number): Observable<any> {
    return this.http.post(`${this.apiUrl}/complaints/${complaintId}/upvote/`, {});
  }

  resolve(formData: FormData): Observable<ResolutionProof> {
    return this.http.post<ResolutionProof>(`${this.apiUrl}/resolutions/`, formData);
  }
}
