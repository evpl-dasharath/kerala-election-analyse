import { Routes } from '@angular/router';
import { AppLayout } from './layout/app-layout/app-layout';
import { Home } from './features/home/home/home';
import { District } from './features/district/district/district';
import { LocalBody } from './features/local-body/local-body/local-body';

export const routes: Routes = [
    {
        path: '',
        component: AppLayout,
        children: [
            { path: '', component: Home },
            { path: 'districts/:id', component: District },
            { path: 'local-body/:id', component: LocalBody },
            { path: '**', redirectTo: '' }
        ]
    }
];
