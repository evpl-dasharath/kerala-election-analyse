import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common'; // AsyncPipe
import { ElectionDataService } from '../../../core/services/election-data';
import { Observable, of } from 'rxjs';
import { switchMap } from 'rxjs/operators';
import { DeepDiveAnalysis } from '../../../core/models/election.models';
import { NdaDeepDiveComponent } from '../../../shared/components/nda-deep-dive/nda-deep-dive';
import { AllianceSelectionService } from '../../../core/services/alliance-selection.service';
import { generateMockDeepDive } from '../../../core/utils/deep-dive-mock';
import { slideInUp } from '../../../shared/animations';
import { SkeletonLoaderComponent } from '../../../shared/components/skeleton-loader/skeleton-loader.component';

@Component({
  selector: 'app-nda-deep-dive-section',
  imports: [CommonModule, NdaDeepDiveComponent, SkeletonLoaderComponent],
  templateUrl: './nda-deep-dive-section.html',
  styleUrl: './nda-deep-dive-section.css',
  animations: [slideInUp]
})
export class NdaDeepDiveSection implements OnInit {
  private electionData = inject(ElectionDataService);
  private allianceService = inject(AllianceSelectionService);

  analysis$!: Observable<DeepDiveAnalysis>;

  ngOnInit() {
    this.analysis$ = this.allianceService.selectedAlliance$.pipe(
      switchMap(alliance => {
        if (alliance === 'NDA') {
          return this.electionData.getDeepDiveAnalysis();
        } else {
          // Use mock generator for LDF/UDF
          // Assuming approx 21900 total wards for state level
          return of(generateMockDeepDive(alliance, 21900));
        }
      })
    );
  }
}
