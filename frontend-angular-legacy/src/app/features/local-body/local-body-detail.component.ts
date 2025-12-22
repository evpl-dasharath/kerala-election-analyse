import { Component, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { WardResult, NDADeepDive } from '../../core/models/election.models';
import { NdaCardComponent } from '../../shared/components/nda-card/nda-card.component';

@Component({
  selector: 'app-local-body-detail',
  standalone: true,
  imports: [CommonModule, RouterLink, NdaCardComponent],
  template: `
    <div class="page">
      <!-- Header -->
      <header class="header">
        <a routerLink="/dashboard" class="back-link">← Back to Dashboard</a>
        <h1>{{ lbCode() }}</h1>
      </header>

      <!-- View Mode Tabs -->
      <div class="view-tabs">
        <button [class.active]="viewMode() === 'wards'" (click)="setViewMode('wards')">
          Ward Results
        </button>
        <button [class.active]="viewMode() === 'nda'" (click)="setViewMode('nda')">
          NDA Deep Dive
        </button>
      </div>

      <!-- Content -->
      <main class="content">
        @if (viewMode() === 'nda') {
          <!-- NDA Deep Dive Card (compact 1-column for local body view) -->
          <app-nda-card
            [data]="ndaStats()"
            level="local-body"
            [compact]="true"
            [contextLabel]="lbCode()"
            [voteShare]="ndaStats()?.nda_vote_share">
          </app-nda-card>
        } @else {
          <!-- Ward Results Table -->
          <div class="table-container">
            <table>
              <thead>
                <tr>
                  <th>Ward</th>
                  <th>Winner</th>
                  <th class="right">Votes</th>
                  <th>NDA Candidate</th>
                  <th class="right">NDA Votes</th>
                </tr>
              </thead>
              <tbody>
                @for (ward of wardResults(); track ward.ward_code) {
                  <tr>
                    <td>
                      <div class="ward-name">{{ ward.ward_name }}</div>
                      <div class="ward-number">Ward {{ ward.ward_number }}</div>
                    </td>
                    <td>
                      @if (ward.winner) {
                        <div class="winner-info">
                          <span class="dot" [style.background]="getAllianceColor(ward.winner.alliance)"></span>
                          <span>{{ ward.winner.name }}</span>
                          <span class="party-badge" [style.background]="getAllianceColor(ward.winner.alliance)">
                            {{ ward.winner.party }}
                          </span>
                          @if (ward.winner.is_attributed) {
                            <span class="attributed">*</span>
                          }
                        </div>
                      }
                    </td>
                    <td class="right">
                      {{ ward.winner?.votes | number }}
                      <span class="pct">({{ ward.winner?.vote_share }}%)</span>
                    </td>
                    <td>
                      @if (ward.nda) {
                        <div>{{ ward.nda.name }}</div>
                        <div class="party-name">{{ ward.nda.party }}</div>
                      } @else {
                        <span class="empty">-</span>
                      }
                    </td>
                    <td class="right nda-votes">
                      @if (ward.nda) {
                        {{ ward.nda.votes | number }}
                        <span class="pct">({{ ward.nda.vote_share }}%)</span>
                      } @else {
                        <span class="empty">-</span>
                      }
                    </td>
                  </tr>
                }
              </tbody>
            </table>
          </div>
        }
      </main>
    </div>
  `,
  styles: [`
    .page { min-height: 100vh; background: #0f172a; color: #f1f5f9; }
    .header { background: #1e293b; border-bottom: 1px solid #334155; padding: 1rem 1.5rem; }
    .header h1 { font-size: 1.5rem; margin-top: 0.5rem; }
    .back-link { color: #60a5fa; font-size: 0.875rem; text-decoration: none; }
    .back-link:hover { text-decoration: underline; }
    
    .view-tabs {
      display: flex;
      gap: 0.5rem;
      padding: 1rem 1.5rem;
      background: #1e293b;
      border-bottom: 1px solid #334155;
    }

    .view-tabs button {
      padding: 0.5rem 1rem;
      font-size: 0.875rem;
      font-weight: 600;
      border: none;
      border-radius: 0.5rem;
      background: #334155;
      color: #94a3b8;
      cursor: pointer;
      transition: all 0.2s;
    }

    .view-tabs button.active {
      background: #f97316;
      color: white;
    }

    .view-tabs button:hover:not(.active) {
      background: #475569;
      color: #f1f5f9;
    }

    .content { padding: 1.5rem; }
    
    .table-container { 
      background: #1e293b; 
      border: 1px solid #334155; 
      border-radius: 0.75rem; 
      overflow-x: auto; 
    }
    
    table { width: 100%; border-collapse: collapse; font-size: 0.875rem; }
    th { text-align: left; padding: 0.75rem 1rem; border-bottom: 1px solid #334155; color: #94a3b8; font-weight: 600; }
    th.right { text-align: right; }
    td { padding: 0.75rem 1rem; border-bottom: 1px solid rgba(51, 65, 85, 0.5); }
    td.right { text-align: right; }
    tr:hover { background: rgba(51, 65, 85, 0.3); }
    
    .ward-name { font-weight: 500; }
    .ward-number { font-size: 0.75rem; color: #64748b; }
    .winner-info { display: flex; align-items: center; gap: 0.5rem; }
    .dot { width: 8px; height: 8px; border-radius: 50%; }
    .party-badge { font-size: 0.75rem; padding: 0.125rem 0.375rem; border-radius: 0.25rem; color: white; }
    .attributed { color: #facc15; }
    .pct { color: #64748b; font-size: 0.75rem; }
    .party-name { font-size: 0.75rem; color: #64748b; }
    .empty { color: #64748b; }
    .nda-votes { color: #FF7722; }
  `]
})
export class LocalBodyDetailComponent implements OnInit {
  lbCode = signal<string>('');
  wardResults = signal<WardResult[]>([]);
  ndaStats = signal<NDADeepDive | null>(null);
  viewMode = signal<'wards' | 'nda'>('wards');
  loading = signal(true);

  constructor(
    private route: ActivatedRoute,
    private apiService: ApiService
  ) { }

  ngOnInit(): void {
    this.route.params.subscribe(params => {
      this.lbCode.set(params['lbCode']);
      this.loadData();
    });
  }

  loadData(): void {
    const code = this.lbCode();

    this.apiService.getWardResults(code).subscribe({
      next: (data) => {
        this.wardResults.set(data);
        this.loading.set(false);
      },
      error: (err) => console.error('Failed to load ward results:', err)
    });

    this.apiService.getLocalBodyNDAStats(code).subscribe({
      next: (data) => this.ndaStats.set(data),
      error: (err) => console.error('Failed to load NDA stats:', err)
    });
  }

  setViewMode(mode: 'wards' | 'nda'): void {
    this.viewMode.set(mode);
  }

  getAllianceColor(alliance: string): string {
    const colors: Record<string, string> = {
      'UDF': '#4A90E2',
      'LDF': '#EE4B4B',
      'NDA': '#E86A33',
      'OTH': '#6b7280'
    };
    return colors[alliance] || '#6b7280';
  }
}
