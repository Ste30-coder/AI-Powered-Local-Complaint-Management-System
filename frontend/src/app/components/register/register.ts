import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../services/auth.service';
import { Router, RouterLink } from '@angular/router';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './register.html',
  styleUrl: './register.css',
})
export class Register {
  username = '';
  email = '';
  password = '';
  isAuthority = false;
  loading = false;
  error = '';

  constructor(private auth: AuthService, private router: Router) {}

  onSubmit() {
    this.loading = true;
    this.error = '';
    
    const userData = {
      username: this.username,
      email: this.email,
      password: this.password,
      is_authority: this.isAuthority
    };

    this.auth.register(userData).subscribe({
      next: (res) => {
        this.loading = false;
        alert('Account created! Please log in.');
        this.router.navigate(['/login']);
      },
      error: (err) => {
        this.loading = false;
        this.error = 'Registration failed. Check if username or email already exists.';
        console.error(err);
      }
    });
  }
}
