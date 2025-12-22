import { Component, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { LocalBody } from '../../core/models/election.models';

@Component({
  selector: 'app-local-body-list',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    <div class="page">
      <!-- Header -->
      <header class="header">
        <a routerLink="/dashboard" class="back-link">&larr; Back to Dashboard</a>
        <h1>{{ districtCode() }} Local Bodies</h1>
      </header>

      <!-- Filter Tabs -->
      <div class="filters">
        <button (click)="setFilter('All')" [class.active]="filter() === 'All'">All</button>
        <button (click)="setFilter('P')" [class.active]="filter() === 'P'">Panchayats</button>
        <button (click)="setFilter('M')" [class.active]="filter() === 'M'">Municipalities</button>
        <button (click)="setFilter('C')" [class.active]="filter() === 'C'">Corporations</button>
      </div>

      <!-- Local Bodies Grid -->
      <main class="content">
        <div class="grid">
          @for (lb of filteredLocalBodies(); track lb.code) {
            <a [routerLink]="['/local-body', lb.code]" class="card">
              <div class="card-header">
                <h3>{{ lb.name }}</h3>
                <span class="badge">{{ lb.lb_type_display }}</span>
              </div>
              <div class="ward-count">{{ lb.total_wards }} Wards</div>
              
              <!-- Alliance Summary -->
              <div class="alliance-row">
                <div class="alliance-stat">
                  <span class="value udf">{{ getAllianceSeats(lb, 'UDF') }}</span>
                  <span class="label">UDF</span>
                </div>
                <div class="alliance-stat">
                  <span class="value ldf">{{ getAllianceSeats(lb, 'LDF') }}</span>
                  <span class="label">LDF</span>
                </div>
                <div class="alliance-stat">
                  <span class="value nda">{{ getAllianceSeats(lb, 'NDA') }}</span>
                  <span class="label">NDA</span>
                </div>
                <div class="alliance-stat">
                  <span class="value oth">{{ getAllianceSeats(lb, 'OTH') }}</span>
                  <span class="label">OTH</span>
                </div>
              </div>

              @if (lb.winning_alliance) {
                <div class="winner">
                  Winner: <span [class]="lb.winning_alliance.toLowerCase()">{{ lb.winning_alliance }}</span>
                </div>
              }
            </a>
          }
        </div>
      </main>
    </div>
  `,
  styles: [`
    .page { min-height: 100vh; background: #0f172a; color: #f1f5f9; }
    .header { background: #1e293b; border-bottom: 1px solid #334155; padding: 1rem 1.5rem; }
    .header h1 { font-size: 1.5rem; margin-top: 0.5rem; }
    .back-link { color: #60a5fa; font-size: 0.875rem; }
    .filters { padding: 1rem 1.5rem; border-bottom: 1px solid #334155; display: flex; gap: 1rem; }
    .filters button { padding: 0.5rem 1rem; background: #334155; border: none; color: #f1f5f9; border-radius: 0.5rem; cursor: pointer; }
    .filters button.active { background: #3b82f6; }
    .content { padding: 1.5rem; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1rem; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 0.75rem; padding: 1rem; text-decoration: none; color: inherit; display: block; }
    .card:hover { border-color: #475569; }
    .card-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem; }
    .card-header h3 { font-size: 1rem; font-weight: 600; }
    .badge { font-size: 0.75rem; background: #334155; padding: 0.25rem 0.5rem; border-radius: 0.25rem; }
    .ward-count { font-size: 0.875rem; color: #94a3b8; margin-bottom: 0.75rem; }
    .alliance-row { display: flex; gap: 0.5rem; }
    .alliance-stat { flex: 1; text-align: center; }
    .alliance-stat .value { display: block; font-size: 0.875rem; font-weight: 700; }
    .alliance-stat .label { font-size: 0.75rem; color: #64748b; }
    .udf { color: #1188EE; }
    .ldf { color: #CC2222; }
    .nda { color: #FF7722; }
    .oth { color: #888888; }
    .winner { margin-top: 0.75rem; padding-top: 0.75rem; border-top: 1px solid #334155; font-size: 0.875rem; color: #94a3b8; }
  `]
})
export class LocalBodyListComponent implements OnInit {
  districtCode = signal<string>('');
  localBodies = signal<LocalBody[]>([]);
  filter = signal<string>('All');
  loading = signal(true);

  filteredLocalBodies = () => {
    const lbs = this.localBodies();
    const f = this.filter();
    if (f === 'All') return lbs;
    return lbs.filter(lb => lb.lb_type === f);
  };

  constructor(
    private route: ActivatedRoute,
    private apiService: ApiService
  ) { }

  ngOnInit(): void {
    this.route.params.subscribe(params => {
      this.districtCode.set(params['districtCode']);
      this.loadData();
    });
  }

  loadData(): void {
    this.apiService.getLocalBodies(this.districtCode()).subscribe({
      next: (data) => {
        this.localBodies.set(data);
        this.loading.set(false);
      },
      error: (err) => console.error('Failed to load local bodies:', err)
    });
  }

  setFilter(f: string): void {
    this.filter.set(f);
  }

  getAllianceSeats(lb: LocalBody, alliance: string): number {
    const summary = lb.alliance_summary as Record<string, { seats: number; vote_share: number }>;
    return summary[alliance]?.seats || 0;
  }
}
