import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { AllianceCard } from '../../../shared/components/alliance-card/alliance-card';
import { ElectionDataService } from '../../../core/services/election-data';
import { StateOverview } from '../../../core/models/election.models';
import { Observable } from 'rxjs';
import { staggerList } from '../../../shared/animations';
import { SkeletonLoaderComponent } from '../../../shared/components/skeleton-loader/skeleton-loader.component';

@Component({
  selector: 'app-alliance-performance-section',
  imports: [CommonModule, AllianceCard, SkeletonLoaderComponent],
  templateUrl: './alliance-performance-section.html',
  styleUrl: './alliance-performance-section.css',
  animations: [staggerList]
})
export class AlliancePerformanceSection implements OnInit {
  overview$!: Observable<StateOverview>;

  constructor(private electionData: ElectionDataService) { }

  ngOnInit() {
    this.overview$ = this.electionData.getStateOverview();
  }
}
