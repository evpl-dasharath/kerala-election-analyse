import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, forkJoin, of } from 'rxjs';
import { map, shareReplay, catchError } from 'rxjs/operators';
import { StateOverview, DeepDiveAnalysis, DeepDiveDTO, DistrictStatsDTO, AlliancePerformance } from '../models/election.models';
import { environment } from '../../../environments/environment';

@Injectable({
  providedIn: 'root',
})
export class ElectionDataService {
  private http = inject(HttpClient);
  private apiUrl = environment.apiUrl;

  // Cache expensive calls
  private detailedStatsCache$: Observable<DeepDiveDTO> | null = null;

  constructor() { }

  private getDetailedStats(): Observable<DeepDiveDTO> {
    if (!this.detailedStatsCache$) {
      this.detailedStatsCache$ = this.http.get<DeepDiveDTO>(`${this.apiUrl}/analysis/detailed-stats/`).pipe(
        shareReplay(1)
      );
    }
    return this.detailedStatsCache$;
  }

  getStateOverview(): Observable<StateOverview> {
    return this.getDetailedStats().pipe(
      map(data => {
        // API returns alliance_stats as an array of objects
        // We need to map it to AlliancePerformance[]
        const statsArray: any[] = data.alliance_stats as any; // Type assertion as DTO definition might be slightly off

        const alliances: AlliancePerformance[] = statsArray.map((stat: any) => ({
          name: stat.alliance,
          seatsWon: stat.seats,
          votes: stat.votes,
          voteShare: stat.vote_share,
          seatsChange: 0,
          voteShareChange: 0
        }));

        // Sort by seats won descending
        alliances.sort((a, b) => b.seatsWon - a.seatsWon);

        // Calculate totals
        const declared = alliances.reduce((acc, curr) => acc + curr.seatsWon, 0);

        return {
          totalWards: data.nda_deep_dive.total_wards || 21900,
          declaredWards: declared,
          alliances: alliances
        };
      })
    );
  }

  getDistricts(): Observable<{ name: string, code: string }[]> {
    // ... existing implementation ...
    return this.http.get<DistrictStatsDTO[]>(`${this.apiUrl}/districts/`).pipe(
      map(districts => districts.map(d => ({
        name: d.name,
        code: d.code
      })))
    );
  }

  getDistrictData(code: string): Observable<any> { // Returns DistrictData structure
    const districtInfo$ = this.http.get<DistrictStatsDTO>(`${this.apiUrl}/districts/${code}/`);
    const lbs$ = this.http.get<any[]>(`${this.apiUrl}/districts/${code}/local-bodies/`);
    const deepDive$ = this.http.get<DeepDiveDTO>(`${this.apiUrl}/analysis/detailed-stats/?district_code=${code}`);

    return forkJoin([districtInfo$, lbs$, deepDive$]).pipe(
      map(([district, lbs, deepDive]) => {
        console.log('District Data:', district);
        console.log('LBs Data:', lbs);
        console.log('Deep Dive Data:', deepDive);

        // Map Local Bodies
        const mappedLBs = lbs.map(lb => {
          const summary = lb.alliance_summary; // Object { LDF: {seats, vote_share}, ... }

          const alliances = [
            { name: 'LDF', won: summary.LDF?.seats || 0, voteShare: summary.LDF?.vote_share || 0, color: 'bg-red-500' },
            { name: 'UDF', won: summary.UDF?.seats || 0, voteShare: summary.UDF?.vote_share || 0, color: 'bg-blue-500' },
            { name: 'NDA', won: summary.NDA?.seats || 0, voteShare: summary.NDA?.vote_share || 0, color: 'bg-orange-500' },
            { name: 'OTH', won: summary.OTH?.seats || 0, voteShare: summary.OTH?.vote_share || 0, color: 'bg-gray-400' }
          ];

          // Determine winner from backend or calc
          let winner = lb.winning_alliance || 'OTH';
          let winnerColor = 'text-gray-600';
          if (winner === 'LDF') winnerColor = 'text-red-600';
          if (winner === 'UDF') winnerColor = 'text-blue-600';
          if (winner === 'NDA') winnerColor = 'text-orange-600';

          return {
            name: lb.name,
            type: lb.lb_type_display || lb.lb_type, // 'Corporation' etc
            totalWards: lb.total_wards,
            winner: winner,
            winnerColor: winnerColor,
            nda: { won: summary.NDA?.seats || 0, voteShare: summary.NDA?.vote_share || 0 },
            alliances: alliances // Needed for internal logic
          };
        });

        // Calculate LBs won per alliance
        const lbsWonMap: Record<string, number> = { 'LDF': 0, 'UDF': 0, 'NDA': 0, 'OTH': 0 };
        lbs.forEach(lb => {
          const winner = lb.winning_alliance || 'OTH';
          if (lbsWonMap[winner] !== undefined) {
            lbsWonMap[winner]++;
          } else {
            lbsWonMap['OTH']++;
          }
        });

        // Map District Stats (from deepDive.alliance_stats array)
        const statsArray: any[] = deepDive.alliance_stats as any;
        const districtAlliances = statsArray.map((stat: any) => ({
          name: stat.alliance,
          seatsWon: stat.seats,
          voteShare: stat.vote_share,
          lbsWon: lbsWonMap[stat.alliance] || 0,
          color: stat.alliance === 'LDF' ? 'bg-red-500' :
            stat.alliance === 'UDF' ? 'bg-blue-500' :
              stat.alliance === 'NDA' ? 'bg-orange-500' : 'bg-gray-400'
        }));

        // Map NDA metrics
        const dd = deepDive.nda_deep_dive || {};
        const ndaMetrics = {
          wardPerformance: {
            won: dd.seats_won || 0,
            secondPlace: dd.seats_second || 0,
            closeThird: dd.seats_third || 0
          },
          voteShareDistribution: [
            { range: '50%+', count: dd.vote_share_50_plus || 0 },
            { range: '30 - 49%', count: dd.vote_share_30_49 || 0 },
            { range: '20 - 29%', count: dd.vote_share_20_29 || 0 },
            { range: '10 - 19%', count: dd.vote_share_10_19 || 0 },
            { range: '< 10%', count: 0 }
          ],
          localBodyPresence: {
            leading: dd.bodies_number_one || 0,
            runnerUp: dd.bodies_second || 0,
            major: dd.bodies_major || 0,
            minor: dd.bodies_minor || 0,
            hadRepresentation: dd.bodies_rep || 0,
            noRepresentation: dd.bodies_no_rep || 0
          },
          replacementAnalysis: [
            { category: 'LDF', count: dd.pushed_ldf_out || 0, percentage: 0 },
            { category: 'UDF', count: dd.pushed_udf_out || 0, percentage: 0 },
            { category: '3-way Fight', count: dd.three_way_fight || 0, percentage: 0 }
          ]
        };

        return {
          name: district.name,
          code: district.code,
          totalWards: dd.total_wards || 0,
          declaredWards: districtAlliances.reduce((s: number, a: any) => s + a.seatsWon, 0),
          alliances: districtAlliances,
          ndaMetrics: ndaMetrics,
          localBodies: mappedLBs
        };
      })
    );
  }

  getDeepDiveAnalysis(): Observable<DeepDiveAnalysis> {
    return this.getDetailedStats().pipe(
      map(data => {
        // Map backend snake_case to frontend model
        // The backend returns 'nda_deep_dive' which likely matches the structure but check keys
        // Assuming backend returns matching keys for now, adjusting if needed.
        const deepDive = data.nda_deep_dive;

        return {
          title: 'NDA Deep Dive Analysis',
          alliance: 'NDA',
          metrics: {
            wardPerformance: {
              won: deepDive.ward_performance?.won || 0,
              secondPlace: deepDive.ward_performance?.second_place || 0,
              closeThird: deepDive.ward_performance?.close_third || 0
            },
            voteShareDistribution: deepDive.vote_share_distribution || [],
            replacementAnalysis: deepDive.replacement_analysis || [],
            localBodyPresence: deepDive.local_body_presence || {
              leading: 0, runnerUp: 0, major: 0, minor: 0, hadRepresentation: 0, noRepresentation: 0
            }
          }
        };
      })
    );
  }
}
