import { Routes } from '@angular/router';

import { Dashboard } from './components/dashboard/dashboard';
import { Books } from './components/books/books';
import { Members } from './components/members/members';
import { Issues } from './components/issues/issues';

export const routes: Routes = [
  {
    path: '',
    component: Dashboard
  },
  {
    path: 'books',
    component: Books
  },
  {
    path: 'members',
    component: Members
  },
  {
    path: 'issues',
    component: Issues
  }
];