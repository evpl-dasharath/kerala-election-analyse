import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common'; // AsyncPipe
import { NdaDeepDiveComponent } from '../../../shared/components/nda-deep-dive/nda-deep-dive';
import { CountUpDirective } from '../../../shared/directives/count-up.directive';
import { AnimateDashOffsetDirective } from '../../../shared/directives/animate-dash-offset.directive';
import { DeepDiveAnalysis } from '../../../core/models/election.models';
import { ActivatedRoute, RouterModule } from '@angular/router';
import { Observable, of } from 'rxjs';
import { map, switchMap, delay, catchError } from 'rxjs/operators';
import { AllianceSelectionService, AllianceType } from '../../../core/services/alliance-selection.service';
import { ElectionDataService } from '../../../core/services/election-data';
import { generateMockDeepDive } from '../../../core/utils/deep-dive-mock';
import { fadeIn, staggerList, slideInUp } from '../../../shared/animations';

export interface LocalBody {
  name: string;
  type: 'Corporation' | 'Municipality' | 'Panchayat';
  totalWards: number;
  winner: 'LDF' | 'UDF' | 'NDA' | 'OTH';
  winnerColor: string;
  nda: { won: number; voteShare: number };
  alliances: { name: string; won: number; voteShare: number; color: string }[];
}

interface DistrictData {
  name: string;
  code: string;
  totalWards: number;
  declaredWards: number;
  alliances: {
    name: string;
    seatsWon: number;
    voteShare: number;
    lbsWon: number;
    color: string;
  }[];
  ndaMetrics: {
    wardPerformance: { won: number; closeSecond: number; secondPlace: number; closeThird: number; third: number };
    voteShareDistribution: { range: string; count: number }[];
    localBodyPresence: {
      leading: number;
      runnerUp: number;
      major: number;
      minor: number;
      hadRepresentation: number;
      noRepresentation: number;
    };
    replacementAnalysis: { category: string; count: number; percentage: number }[];
  };
  localBodies: LocalBody[];
}

import { SkeletonLoaderComponent } from '../../../shared/components/skeleton-loader/skeleton-loader.component';

@Component({
  selector: 'app-district',
  imports: [CommonModule, RouterModule, NdaDeepDiveComponent, CountUpDirective, AnimateDashOffsetDirective, SkeletonLoaderComponent],
  templateUrl: './district.html',
  styleUrl: './district.css',
  animations: [fadeIn, staggerList, slideInUp]
})
export class District implements OnInit {
  private route = inject(ActivatedRoute);
  private allianceService = inject(AllianceSelectionService);
  private electionData = inject(ElectionDataService);

  districtId$!: Observable<string>;
  districtData$!: Observable<DistrictData>;

  // View State: 'overview' | 'rural' | 'urban'
  currentView: 'overview' | 'rural' | 'urban' = 'overview';

  // Details Panel State
  selectedLocalBody: LocalBody | null = null;
  detailsTab: 'overview' | 'wards' | 'analysis' = 'overview';

  // Alliance Selection State (Synced with Global Service)
  selectedAlliance: AllianceType = 'NDA';

  // Get performance of the SELECTED alliance in a specific Local Body
  getSelectedAllianceData(lb: LocalBody): { won: number; voteShare: number } {
    const alliance = lb.alliances.find(a => a.name === this.selectedAlliance);
    return alliance ? { won: alliance.won, voteShare: alliance.voteShare } : { won: 0, voteShare: 0 };
  }

  ngOnInit() {
    this.districtId$ = this.route.paramMap.pipe(
      map(params => params.get('id') || '')
    );

    this.districtData$ = this.districtId$.pipe(
      switchMap(id => {
        // Map URL param id (name or code) to code if possible, but API likely expects Code.
        // The component currently receives 'kasaragod' etc. API expects 'KSD'.
        // We need a mapper here or in service.
        // For now, let's use the hardcoded mapper locally or assume helper.
        const code = this.getDistrictCode(id);
        return this.electionData.getDistrictData(code).pipe(
          catchError(err => {
            console.error('Failed to load district data', err);
            return of(null); // Handle error appropriately
          })
        );
      })
    );

    // Subscribe to global alliance changes
    this.allianceService.selectedAlliance$.subscribe((alliance: AllianceType) => {
      this.selectedAlliance = alliance;
    });
  }

  getDistrictCode(name: string): string {
    // Map lowercase district names to actual database codes (D01001 format)
    const map: Record<string, string> = {
      'thiruvananthapuram': 'D01001',
      'kollam': 'D02001',
      'pathanamthitta': 'D03001',
      'alappuzha': 'D04001',
      'kottayam': 'D05001',
      'idukki': 'D06001',
      'ernakulam': 'D07001',
      'thrissur': 'D08001',
      'palakkad': 'D09001',
      'malappuram': 'D10001',
      'kozhikode': 'D11001',
      'wayanad': 'D12001',
      'kannur': 'D13001',
      'kasaragod': 'D14001'
    };
    return map[name.toLowerCase()] || name.toUpperCase();
  }


  getDeepDiveData(data: DistrictData): DeepDiveAnalysis {
    if (this.selectedAlliance === 'NDA') {
      return {
        title: 'NDA Deep Dive',
        alliance: 'NDA',
        metrics: data.ndaMetrics
      };
    }
    // Mock metrics for LDF/UDF using shared util
    return generateMockDeepDive(this.selectedAlliance, data.totalWards);
  }

  setView(view: 'overview' | 'rural' | 'urban') {
    this.currentView = view;
    this.selectedLocalBody = null; // Reset selection when changing tabs
  }

  selectLocalBody(lb: LocalBody) {
    this.selectedLocalBody = lb;
    this.detailsTab = 'overview'; // Default to overview tab on selection
  }

  setDetailsTab(tab: 'overview' | 'wards' | 'analysis') {
    this.detailsTab = tab;
  }

  // Generate Mock Deep Dive Data for a specific Local Body
  getLBDeepDiveData(lb: LocalBody): DeepDiveAnalysis {
    // Determine stats for the SELECTED alliance
    const allianceData = this.getSelectedAllianceData(lb);
    const won = allianceData.won;
    const totalWards = lb.totalWards;
    const remaining = totalWards - won;
    const closeSecond = Math.round(remaining * 0.1); // Mock logic
    const second = Math.round(remaining * 0.20);
    const closeThird = Math.round(remaining * 0.1);
    const third = Math.round(remaining * 0.1);

    return {
      title: `${lb.name} - ${this.selectedAlliance} Analysis`,
      alliance: this.selectedAlliance,
      metrics: {
        wardPerformance: { won: won, closeSecond: closeSecond, secondPlace: second, closeThird: closeThird, third: third },
        voteShareDistribution: [
          { range: '50%+', count: Math.round(won * 0.8) },
          { range: '30 - 49%', count: Math.round(won * 0.2 + second * 0.5) },
          { range: '20 - 29%', count: Math.round(second * 0.5 + closeThird) },
          { range: '10 - 19%', count: Math.max(0, totalWards - (won + second + closeThird)) },
          { range: '< 10%', count: 0 }
        ],
        localBodyPresence: {
          leading: won > second ? 1 : 0,
          runnerUp: second > won ? 1 : 0,
          major: 1,
          minor: 0,
          hadRepresentation: won > 0 ? 1 : 0,
          noRepresentation: won === 0 ? 1 : 0
        },
        replacementAnalysis: [ // Just mock some data
          { category: 'Opponent', count: Math.round(won * 0.4), percentage: 40 },
          { category: 'NDA', count: Math.round(won * 0.2), percentage: 20 },
          { category: '3-way Fight', count: Math.round(won * 0.4), percentage: 40 }
        ]
      }
    };
  }

  getFilteredLocalBodies(data: DistrictData) {
    if (this.currentView === 'rural') {
      return data.localBodies.filter(lb => lb.type === 'Panchayat');
    } else if (this.currentView === 'urban') {
      return data.localBodies.filter(lb => lb.type === 'Corporation' || lb.type === 'Municipality');
    }
    return data.localBodies;
  }

  // Wards List Accordion State
  expandedWardId: number | null = null;

  toggleWard(wardId: number) {
    if (this.expandedWardId === wardId) {
      this.expandedWardId = null; // Collapse if already open
    } else {
      this.expandedWardId = wardId; // Expand new one
    }
  }

  getMockWards(count: number) {
    return Array.from({ length: count }, (_, i) => {
      const alliances = ['LDF', 'UDF', 'NDA', 'OTH'];
      // Random winner
      const winnerIdx = Math.floor(Math.random() * 3); // Favors main alliances slightly
      const winner = alliances[winnerIdx];

      const candidates = [
        { name: 'Candidate A', party: 'LDF', votes: 0, percent: 0, color: 'text-red-600', bg: 'bg-red-50' },
        { name: 'Candidate B', party: 'UDF', votes: 0, percent: 0, color: 'text-blue-600', bg: 'bg-blue-50' },
        { name: 'Candidate C', party: 'NDA', votes: 0, percent: 0, color: 'text-orange-600', bg: 'bg-orange-50' }
      ];

      // Assign votes based on winner
      const baseVotes = 800 + Math.floor(Math.random() * 400);
      candidates.forEach(c => {
        if (c.party === winner) {
          c.votes = baseVotes;
        } else {
          c.votes = Math.floor(baseVotes * (0.4 + Math.random() * 0.5));
        }
      });

      // Recalculate percentages
      const totalVotes = candidates.reduce((sum, c) => sum + c.votes, 0);
      candidates.forEach(c => c.percent = Math.round((c.votes / totalVotes) * 100));

      // Sort by votes desc
      candidates.sort((a, b) => b.votes - a.votes);

      // Selected Alliance Specifics for Summary
      // Use this.selectedAlliance to determine which data to show
      const allianceCand = candidates.find(c => c.party === this.selectedAlliance);
      const allianceVotes = allianceCand ? allianceCand.votes : 0;
      const alliancePercent = allianceCand ? allianceCand.percent : 0;
      const allianceColor = this.selectedAlliance === 'LDF' ? 'text-red-600' :
        this.selectedAlliance === 'UDF' ? 'text-blue-600' :
          'text-orange-600';

      return {
        number: i + 1,
        name: `Ward ${i + 1}`,
        winner: winner,
        margin: candidates[0].votes - candidates[1].votes,
        candidates: candidates,
        ndaPerf: { votes: allianceVotes, percent: alliancePercent, color: allianceColor }
      };
    });
  }

  // Helper to get alliances sorted by dominance (Winner -> Opposition -> ... -> OTH)
  getSortedAlliances(lb: LocalBody): any[] {
    return [...lb.alliances].sort((a, b) => {
      if (a.name === 'OTH') return 1; // OTH last
      if (b.name === 'OTH') return -1;
      return b.won - a.won; // Descending by seats won
    });
  }

  // Helper to generate an array of length 'n' for NG-FOR loops
  getSeatsArray(count: number): number[] {
    return Array(count).fill(0);
  }

  // Helper for Speedometer/Gauge Chart
  // Returns stroke-dasharray for a semi-circle (180 deg) based on percentage
  getGaugeStrokeDashArray(percentage: number): string {
    const c = 251.327;
    const arcLength = c / 2; // 125.66
    const dash = (percentage / 100) * arcLength;
    return `${dash} ${c}`;
  }

  getStrokeColor(bgClass: string): string {
    switch (bgClass) {
      case 'bg-red-500': return 'stroke-red-500';
      case 'bg-blue-500': return 'stroke-blue-500';
      case 'bg-orange-500': return 'stroke-orange-500';
      case 'bg-gray-400': return 'stroke-gray-400';
      default: return 'stroke-gray-200';
    }
  }
}
