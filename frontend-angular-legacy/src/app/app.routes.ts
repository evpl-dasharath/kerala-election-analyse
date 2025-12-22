import { Routes } from '@angular/router';

export const routes: Routes = [
    {
        path: '',
        redirectTo: 'dashboard',
        pathMatch: 'full'
    },
    {
        path: 'dashboard',
        loadComponent: () => import('./features/dashboard/dashboard.component')
            .then(m => m.DashboardComponent)
    },
    {
        path: 'local-bodies/:districtCode',
        loadComponent: () => import('./features/local-body/local-body-list.component')
            .then(m => m.LocalBodyListComponent)
    },
    {
        path: 'local-body/:lbCode',
        loadComponent: () => import('./features/local-body/local-body-detail.component')
            .then(m => m.LocalBodyDetailComponent)
    }
];
