import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common'; // AsyncPipe
import { ElectionDataService } from '../../../core/services/election-data';
import { Observable } from 'rxjs';
import { StateOverview } from '../../../core/models/election.models';
import { staggerList } from '../../../shared/animations';
import { CountUpDirective } from '../../../shared/directives/count-up.directive';
import { SkeletonLoaderComponent } from '../../../shared/components/skeleton-loader/skeleton-loader.component';

@Component({
  selector: 'app-state-alliance-kpi',
  imports: [CommonModule, CountUpDirective, SkeletonLoaderComponent],
  templateUrl: './state-alliance-kpi.html',
  styleUrl: './state-alliance-kpi.css',
  animations: [staggerList]
})
export class StateAllianceKpi implements OnInit {
  overview$!: Observable<StateOverview>;

  constructor(private electionData: ElectionDataService) { }

  ngOnInit() {
    this.overview$ = this.electionData.getStateOverview();
  }
}
