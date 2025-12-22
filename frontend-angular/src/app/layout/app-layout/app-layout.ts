import { Component, inject } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { PersistentKpiBar } from '../persistent-kpi-bar/persistent-kpi-bar';
import { DistrictSidebar } from '../district-sidebar/district-sidebar';
import { CommonModule } from '@angular/common';
import { AllianceSelectionService } from '../../core/services/alliance-selection.service';
import { routeAnimations } from '../../shared/animations';

@Component({
  selector: 'app-app-layout',
  imports: [CommonModule, RouterOutlet, PersistentKpiBar, DistrictSidebar],
  templateUrl: './app-layout.html',
  styleUrl: './app-layout.css',
  animations: [routeAnimations]
})
export class AppLayout {
  private allianceService = inject(AllianceSelectionService);

  isSidebarCollapsed = false;

  // Global Filters
  areaFilter: 'all' | 'rural' | 'urban' = 'all';
  indAttributed = false;

  // Alliance Selection
  selectedAlliance$ = this.allianceService.selectedAlliance$;

  toggleSidebar() {
    this.isSidebarCollapsed = !this.isSidebarCollapsed;
  }

  setAreaFilter(filter: 'all' | 'rural' | 'urban') {
    this.areaFilter = filter;
  }

  toggleIndAttributed() {
    this.indAttributed = !this.indAttributed;
  }

  setAlliance(alliance: 'LDF' | 'UDF' | 'NDA') {
    this.allianceService.setAlliance(alliance);
  }

  prepareRoute(outlet: RouterOutlet) {
    return outlet && outlet.activatedRouteData && outlet.activatedRouteData['animation'];
  }
}
