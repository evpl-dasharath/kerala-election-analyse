import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ElectionDataService } from '../../../core/services/election-data';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { DeepDiveAnalysis } from '../../../core/models/election.models';

@Component({
  selector: 'app-nda-kpi-bar',
  imports: [CommonModule],
  templateUrl: './nda-kpi-bar.html',
  styleUrl: './nda-kpi-bar.css',
})
export class NdaKpiBar implements OnInit {
  metrics$!: Observable<any>;

  constructor(private electionData: ElectionDataService) { }

  ngOnInit() {
    this.metrics$ = this.electionData.getDeepDiveAnalysis().pipe(
      map((data: DeepDiveAnalysis) => {
        const lb = data.metrics.localBodyPresence;
        const ward = data.metrics.wardPerformance;
        return {
          lbMetrics: [
            { label: 'Leading', value: lb.leading, color: 'text-orange-600' },
            { label: '2nd Place', value: lb.runnerUp, color: 'text-orange-500' },
            { label: 'Major', value: lb.major, color: 'text-yellow-600' },
            { label: 'Minor', value: lb.minor, color: 'text-gray-500' }
          ],
          wardMetrics: [
            { label: 'WON', value: ward.won, color: 'text-green-600' },
            { label: '2nd Place', value: ward.secondPlace, color: 'text-blue-600' },
            { label: 'Close 3rd', value: ward.closeThird, color: 'text-red-500' }
          ]
        };
      })
    );
  }
}
