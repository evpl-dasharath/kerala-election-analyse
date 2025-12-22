import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable, map, of, tap } from 'rxjs';
import { environment } from '../../../environments/environment';
import {
    District,
    LocalBody,
    WardResult,
    DetailedStats,
    Statistics,
    AllianceStats,
    StatsFilter,
    NDADeepDive
} from '../models/election.models';
import { CacheService } from './cache.service';

interface PaginatedResponse<T> {
    count: number;
    next: string | null;
    previous: string | null;
    results: T[];
}

@Injectable({
    providedIn: 'root'
})
export class ApiService {
    private readonly baseUrl = environment.apiUrl;

    constructor(
        private http: HttpClient,
        private cacheService: CacheService
    ) { }

    /**
     * Get all districts with alliance performance stats
     * Cached for 5 minutes
     */
    getDistricts(): Observable<District[]> {
        const cacheKey = 'districts';
        const cached = this.cacheService.get<District[]>(cacheKey);
        if (cached) return of(cached);

        return this.http.get<PaginatedResponse<District> | District[]>(`${this.baseUrl}/districts/`).pipe(
            map(response => {
                if (Array.isArray(response)) return response;
                return response.results || [];
            }),
            tap(data => this.cacheService.set(cacheKey, data, 300)) // 5 min cache
        );
    }

    /**
     * Get local bodies for a district
     * Cached for 5 minutes per district
     */
    getLocalBodies(districtCode: string, lbType?: string): Observable<LocalBody[]> {
        const cacheKey = `local-bodies-${districtCode}-${lbType || 'all'}`;
        const cached = this.cacheService.get<LocalBody[]>(cacheKey);
        if (cached) return of(cached);

        let params = new HttpParams();
        if (lbType) {
            params = params.set('type', lbType);
        }
        return this.http.get<PaginatedResponse<LocalBody> | LocalBody[]>(
            `${this.baseUrl}/districts/${districtCode}/local-bodies/`,
            { params }
        ).pipe(
            map(response => Array.isArray(response) ? response : response.results || []),
            tap(data => this.cacheService.set(cacheKey, data, 300))
        );
    }

    /**
     * Get ward results for a local body
     */
    getWardResults(lbCode: string, attributeInd: boolean = true): Observable<WardResult[]> {
        const params = new HttpParams()
            .set('attribute_ind', attributeInd.toString());
        return this.http.get<WardResult[]>(
            `${this.baseUrl}/local-bodies/${lbCode}/wards/`,
            { params }
        );
    }

    /**
     * Get party results for a local body
     */
    getLocalBodyResults(lbCode: string, attributeInd: boolean = true): Observable<any[]> {
        const params = new HttpParams()
            .set('attribute_ind', attributeInd.toString());
        return this.http.get<any[]>(
            `${this.baseUrl}/local-bodies/${lbCode}/results/`,
            { params }
        );
    }

    /**
     * Get NDA deep dive for a local body
     */
    getLocalBodyNDAStats(lbCode: string): Observable<NDADeepDive> {
        return this.http.get<NDADeepDive>(
            `${this.baseUrl}/local-bodies/${lbCode}/nda-stats/`
        );
    }

    /**
     * Get alliance stats (overall or by district)
     */
    getAllianceStats(districtCode?: string): Observable<AllianceStats[]> {
        let params = new HttpParams();
        if (districtCode) {
            params = params.set('district_code', districtCode);
        }
        return this.http.get<AllianceStats[]>(
            `${this.baseUrl}/analysis/alliance-stats/`,
            { params }
        );
    }

    /**
     * Get detailed stats (alliance grid + NDA deep dive)
     * Cached for 2 minutes (matches Django cache)
     */
    getDetailedStats(filter?: StatsFilter): Observable<DetailedStats> {
        const cacheKey = `detailed-stats-${filter?.district_code || 'all'}-${filter?.tier || 'All'}`;
        const cached = this.cacheService.get<DetailedStats>(cacheKey);
        if (cached) return of(cached);

        let params = new HttpParams();
        if (filter?.district_code) {
            params = params.set('district_code', filter.district_code);
        }
        if (filter?.tier) {
            params = params.set('tier', filter.tier);
        }
        if (filter?.attribute_ind !== undefined) {
            params = params.set('attribute_ind', filter.attribute_ind.toString());
        }
        return this.http.get<DetailedStats>(
            `${this.baseUrl}/analysis/detailed-stats/`,
            { params }
        ).pipe(
            tap(data => this.cacheService.set(cacheKey, data, 120)) // 2 min cache
        );
    }

    /**
     * Get overall statistics
     * Cached for 5 minutes
     */
    getStatistics(): Observable<Statistics> {
        const cacheKey = 'statistics';
        const cached = this.cacheService.get<Statistics>(cacheKey);
        if (cached) return of(cached);

        return this.http.get<Statistics>(`${this.baseUrl}/statistics/`).pipe(
            tap(data => this.cacheService.set(cacheKey, data, 300))
        );
    }

    /**
     * Search local bodies
     */
    search(query: string): Observable<any[]> {
        const params = new HttpParams().set('q', query);
        return this.http.get<any[]>(`${this.baseUrl}/search/`, { params });
    }

    /**
     * Clear all caches (useful when filters change)
     */
    clearCache(): void {
        this.cacheService.clearAll();
    }
}
