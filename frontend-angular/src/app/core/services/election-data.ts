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
  // Cache for alliance-specific deep dive (LDF, UDF, NDA)
  private allianceDeepDiveCache = new Map<string, Observable<DeepDiveAnalysis>>();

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
    // Use lightweight endpoint for sidebar (no stats computation)
    return this.http.get<{ code: string, name: string, number: number }[]>(`${this.apiUrl}/districts-list/`).pipe(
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
            closeSecond: dd.seats_close_second || 0,
            secondPlace: dd.seats_second || 0,
            closeThird: dd.seats_close_third || 0,
            third: dd.seats_third || 0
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

  // Keep old method for backwards compatibility - uses cached call for NDA
  getDeepDiveAnalysis(): Observable<DeepDiveAnalysis> {
    // For NDA, use the already-cached getDetailedStats() call (shared with getStateOverview)
    return this.getDetailedStats().pipe(
      map(data => {
        const dd = data.nda_deep_dive;
        return this.mapDeepDiveResponse(dd, 'NDA');
      })
    );
  }

  // Helper to map backend response to frontend model
  private mapDeepDiveResponse(dd: any, alliance: string): DeepDiveAnalysis {
    // Build replacement analysis dynamically based on selected alliance
    // Show which OTHER alliances are being displaced by this alliance
    const pushedLdf = dd?.pushed_ldf_out || 0;
    const pushedUdf = dd?.pushed_udf_out || 0;
    const pushedNda = dd?.pushed_nda_out || 0;
    const threeWay = dd?.three_way_fight || 0;

    // Total displacement events (sum of all when target alliance is in top 2)
    const totalDisplacement = pushedLdf + pushedUdf + pushedNda + threeWay;

    const replacementAnalysis = [];
    if (alliance !== 'LDF') {
      const pct = totalDisplacement > 0 ? Math.round((pushedLdf / totalDisplacement) * 100) : 0;
      replacementAnalysis.push({ category: 'LDF', count: pushedLdf, percentage: pct });
    }
    if (alliance !== 'UDF') {
      const pct = totalDisplacement > 0 ? Math.round((pushedUdf / totalDisplacement) * 100) : 0;
      replacementAnalysis.push({ category: 'UDF', count: pushedUdf, percentage: pct });
    }
    if (alliance !== 'NDA') {
      const pct = totalDisplacement > 0 ? Math.round((pushedNda / totalDisplacement) * 100) : 0;
      replacementAnalysis.push({ category: 'NDA', count: pushedNda, percentage: pct });
    }
    const threeWayPct = totalDisplacement > 0 ? Math.round((threeWay / totalDisplacement) * 100) : 0;
    replacementAnalysis.push({ category: '3-way Fight', count: threeWay, percentage: threeWayPct });

    return {
      title: `${alliance} Deep Dive Analysis`,
      alliance: alliance,
      metrics: {
        wardPerformance: {
          won: dd?.seats_won || 0,
          closeSecond: dd?.seats_close_second || 0,
          secondPlace: dd?.seats_second || 0,
          closeThird: dd?.seats_close_third || 0,
          third: dd?.seats_third || 0
        },
        voteShareDistribution: [
          { range: '50%+', count: dd?.vote_share_50_plus || 0 },
          { range: '40 - 49%', count: dd?.vote_share_40_49 || 0 },
          { range: '30 - 39%', count: dd?.vote_share_30_39 || 0 },
          { range: '20 - 29%', count: dd?.vote_share_20_29 || 0 },
          { range: '10 - 19%', count: dd?.vote_share_10_19 || 0 },
          { range: '< 10%', count: dd?.vote_share_below_10 || 0 }
        ],
        replacementAnalysis: replacementAnalysis,
        localBodyPresence: {
          leading: dd?.bodies_number_one || 0,
          runnerUp: dd?.bodies_second || 0,
          major: dd?.bodies_major || 0,
          minor: dd?.bodies_minor || 0,
          hadRepresentation: dd?.bodies_rep || 0,
          noRepresentation: dd?.bodies_no_rep || 0
        }
      }
    };
  }

  // New generic method for any alliance (CACHED per alliance)
  getDeepDiveForAlliance(alliance: string): Observable<DeepDiveAnalysis> {
    // For NDA, use the already-cached getDetailedStats() call (shared with getStateOverview)
    if (alliance === 'NDA') {
      return this.getDetailedStats().pipe(
        map(data => this.mapDeepDiveResponse(data.nda_deep_dive, 'NDA'))
      );
    }

    // For LDF/UDF, check cache first
    if (this.allianceDeepDiveCache.has(alliance)) {
      return this.allianceDeepDiveCache.get(alliance)!;
    }

    // Make API call for LDF/UDF and cache the result
    const result$ = this.http.get<any>(`${this.apiUrl}/analysis/detailed-stats/?alliance=${alliance}`).pipe(
      map(data => {
        const dd = data.alliance_deep_dive || {};
        return this.mapDeepDiveResponse(dd, alliance);
      }),
      shareReplay(1)
    );

    this.allianceDeepDiveCache.set(alliance, result$);
    return result$;
  }

  // Get deep dive for a specific local body
  getLocalBodyDeepDive(lbCode: string, alliance: string): Observable<DeepDiveAnalysis> {
    return this.http.get<any>(`${this.apiUrl}/local-bodies/${lbCode}/nda-stats/?alliance=${alliance}`).pipe(
      map(data => {
        const selectedAlliance = data.selected_alliance || alliance;

        return {
          title: `${selectedAlliance} Deep Dive`,
          alliance: selectedAlliance,
          metrics: {
            wardPerformance: {
              won: data.seats_won || 0,
              closeSecond: data.seats_close_second || 0,
              secondPlace: data.seats_second || 0,
              closeThird: data.seats_close_third || 0,
              third: data.seats_third || 0
            },
            voteShareDistribution: [
              { range: '50%+', count: data.vote_share_50_plus || 0 },
              { range: '30 - 49%', count: data.vote_share_30_49 || 0 },
              { range: '20 - 29%', count: data.vote_share_20_29 || 0 },
              { range: '10 - 19%', count: data.vote_share_10_19 || 0 },
              { range: '< 10%', count: 0 }
            ],
            replacementAnalysis: [],
            localBodyPresence: {
              leading: data.bodies_number_one || 0,
              runnerUp: data.bodies_second || 0,
              major: data.bodies_major || 0,
              minor: data.bodies_minor || 0,
              hadRepresentation: data.bodies_rep || 0,
              noRepresentation: data.bodies_no_rep || 0
            }
          }
        };
      })
    );
  }
}
