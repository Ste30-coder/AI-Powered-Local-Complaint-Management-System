import { Routes } from '@angular/router';
import { Landing } from './components/landing/landing';
import { ComplaintList } from './components/complaint-list/complaint-list';
import { ComplaintForm } from './components/complaint-form/complaint-form';
import { Login } from './components/login/login';
import { Register } from './components/register/register';
import { Dashboard } from './components/dashboard/dashboard';
import { authGuard } from './guards/auth.guard';

export const routes: Routes = [
  { path: '', component: Landing },
  { path: 'complaints', component: ComplaintList },
  { path: 'submit', component: ComplaintForm, canActivate: [authGuard] },
  { path: 'login', component: Login },
  { path: 'register', component: Register },
  { path: 'dashboard', component: Dashboard, canActivate: [authGuard] },
];
