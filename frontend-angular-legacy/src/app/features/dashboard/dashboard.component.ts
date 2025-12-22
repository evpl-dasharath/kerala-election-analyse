import { Component, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { District, DetailedStats, Statistics, AllianceStats } from '../../core/models/election.models';
import { NdaCardComponent } from '../../shared/components/nda-card/nda-card.component';
import { AllianceCardComponent } from '../../shared/components/alliance-card/alliance-card.component';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink, NdaCardComponent, AllianceCardComponent],
  template: `
    <div class="page">
      <!-- Sidebar -->
      <aside class="sidebar">
        <div class="logo-section">
          <div class="logo">
            <span class="logo-icon">🗳️</span>
            <div class="logo-text">
              <span>Kerala</span>
              <span>Elections</span>
            </div>
          </div>
        </div>

        <!-- Tier Filter -->
        <div class="filter-section">
          <div class="filter-tabs">
            @for (t of tierOptions; track t) {
              <button 
                [class.active]="tier() === t" 
                (click)="setTier(t)">
                {{ t }}
              </button>
            }
          </div>
        </div>

        <!-- Attribution Toggle -->
        <div class="filter-section">
          <div class="attribution-toggle">
            <div class="toggle-label">
              <span class="label-main">Ind → Alliance</span>
              <span class="label-sub">Attribute INDs to missing alliance</span>
            </div>
            <button 
              (click)="toggleAttribution()"
              [class.active]="attributeInd()"
              class="toggle-button">
              <span class="toggle-slider"></span>
            </button>
          </div>
        </div>
        <div class="districts-section">
          <h3 class="section-label">Districts</h3>
          <div class="districts-list">
            @for (district of districts(); track district.code) {
              <a [routerLink]="['/local-bodies', district.code]"
                 class="district-item">
                <span>{{ district.name }}</span>
                <span class="chevron">›</span>
              </a>
            }
          </div>
        </div>
      </aside>

      <!-- Main Content -->
      <main class="main-content">
        <!-- KPI Panel -->
        <div class="kpi-panel">
          <!-- Alliance Cards Row -->
          <div class="alliance-grid">
            @for (alliance of allianceOrder; track alliance) {
              @if (getAllianceData(alliance); as data) {
                <app-alliance-card
                  [alliance]="alliance"
                  [seats]="data.seats"
                  [votes]="data.votes"
                  [voteShare]="data.vote_share">
                </app-alliance-card>
              }
            }
          </div>
        </div>

        <!-- Main Content -->
        <div class="main-section">
          <!-- Alliance Performance (State Overall) -->
          <div class="alliance-performance">
            <h2 class="section-title">Alliance Performance</h2>
            <div class="alliance-cards-grid">
              @for (alliance of allianceOrder; track alliance) {
                @if (getAllianceData(alliance); as data) {
                  <div class="alliance-performance-card" [attr.data-alliance]="alliance">
                    <div class="card-header-row">
                      <h3 class="alliance-name" [style.color]="getAllianceColor(alliance)">
                        {{ alliance === 'OTH' ? 'Others' : alliance }}
                      </h3>
                      <span class="vote-share-badge">{{ data.vote_share }}%</span>
                    </div>
                    <div class="card-stats">
                      <div class="stat-large">
                        <div class="stat-value">{{ formatNumber(data.seats) }}</div>
                        <div class="stat-label">Seats Won</div>
                      </div>
                      <div class="stat-small">
                        <div class="stat-value">{{ formatNumber(data.votes) }}</div>
                        <div class="stat-label">Total Votes</div>
                      </div>
                    </div>
                    <!-- Progress bar -->
                    <div class="progress-bar-container">
                      <div class="progress-bar" 
                           [style.width.%]="data.vote_share"
                           [style.background-color]="getAllianceColor(alliance)">
                      </div>
                    </div>
                  </div>
                }
              }
            </div>
          </div>

          <!-- NDA Deep Dive Card -->
          <div class="nda-section">
            <h2 class="section-title">NDA Deep Dive</h2>
            <app-nda-card
              [data]="detailedStats()?.nda_deep_dive || null"
              [voteShare]="getNDAVoteShare()"
              level="state"
              [compact]="false">
            </app-nda-card>
          </div>
        </div>
      </main>
    </div>
  `,
  styles: [`
    /* Page Layout */
    .page {
      display: flex;
      min-height: 100vh;
      background: #faf5f0;
      color: #1e293b;
    }

    /* Sidebar */
    .sidebar {
      width: 280px;
      background: rgba(255, 255, 255, 0.5);
      backdrop-filter: blur(8px);
      border-right: 1px solid rgba(180, 83, 9, 0.1);
      display: flex;
      flex-direction: column;
      position: fixed;
      height: 100vh;
      overflow: hidden;
    }

    .logo-section {
      padding: 1.5rem;
    }

    .logo {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }

    .logo-icon {
      font-size: 1.5rem;
      padding: 0.625rem;
      background: #b45309;
      border-radius: 0.75rem;
      box-shadow: 0 4px 6px -1px rgba(180, 83, 9, 0.2);
    }

    .logo-text {
      display: flex;
      flex-direction: column;
      font-size: 1.25rem;
      font-weight: 900;
      letter-spacing: -0.025em;
      line-height: 1.2;
    }

    .filter-section {
      padding: 0 1.5rem 1rem;
    }

    .filter-tabs {
      display: flex;
      background: white;
      border: 1px solid rgba(180, 83, 9, 0.1);
      border-radius: 0.75rem;
      padding: 0.25rem;
    }

    .filter-tabs button {
      flex: 1;
      padding: 0.375rem;
      font-size: 0.75rem;
      font-weight: 700;
      background: none;
      border: none;
      border-radius: 0.5rem;
      color: #94a3b8;
      cursor: pointer;
      transition: all 0.2s;
    }

    .filter-tabs button.active {
      background: #b45309;
      color: white;
      box-shadow: 0 2px 4px rgba(180, 83, 9, 0.2);
    }

    /* Attribution Toggle */
    .attribution-toggle {
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: white;
      border: 1px solid rgba(180, 83, 9, 0.1);
      border-radius: 0.75rem;
      padding: 0.75rem;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }

    .toggle-label {
      display: flex;
      flex-direction: column;
    }

    .label-main {
      font-size: 0.625rem;
      font-weight: 700;
      color: #b45309;
      text-transform: uppercase;
      letter-spacing: 0.1em;
    }

    .label-sub {
      font-size: 0.5625rem;
      color: #94a3b8;
    }

    .toggle-button {
      position: relative;
      width: 2.75rem;
      height: 1.5rem;
      background: #cbd5e1;
      border: none;
      border-radius: 0.75rem;
      cursor: pointer;
      transition: background-color 0.2s;
    }

    .toggle-button.active {
      background: #b45309;
    }

    .toggle-slider {
      position: absolute;
      top: 0.125rem;
      left: 0.125rem;
      width: 1.25rem;
      height: 1.25rem;
      background: white;
      border-radius: 50%;
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
      transition: transform 0.2s;
    }

    .toggle-button.active .toggle-slider {
      transform: translateX(1.25rem);
    }

    .districts-section {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      padding: 0 1rem 1rem;
    }

    .section-label {
      font-size: 0.625rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: #b45309;
      font-weight: 700;
      margin-bottom: 0.75rem;
      padding: 0 0.5rem;
    }

    .districts-list {
      flex: 1;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
    }

    .district-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0.75rem;
      border-radius: 0.75rem;
      font-size: 0.875rem;
      font-weight: 700;
      color: #64748b;
      text-decoration: none;
      transition: all 0.2s;
    }

    .district-item:hover {
      background: white;
      color: #b45309;
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }

    .chevron {
      font-size: 1rem;
      color: #94a3b8;
    }

    /* Main Content */
    .main-content {
      flex: 1;
      margin-left: 280px;
      display: flex;
      flex-direction: column;
    }

    /* Main Section */
    .main-section {
      padding: 1.5rem;
      display: flex;
      flex-direction: column;
      gap: 2rem;
    }

    /* Alliance Performance Section */
    .alliance-performance {
      /* Section styling */
    }

    .section-title {
      font-size: 0.75rem;
      font-weight: 900;
      color: #b45309;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      margin-bottom: 1rem;
    }

    .alliance-cards-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1rem;
    }

    .alliance-performance-card {
      background: white;
      border-radius: 1rem;
      padding: 1.5rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      border: 1px solid rgba(0, 0, 0, 0.05);
      border-top: 4px solid;
      transition: all 0.2s;
    }

    .alliance-performance-card[data-alliance="LDF"] {
      border-top-color: #EE4B4B;
    }

    .alliance-performance-card[data-alliance="UDF"] {
      border-top-color: #4A90E2;
    }

    .alliance-performance-card[data-alliance="NDA"] {
      border-top-color: #E86A33;
    }

    .alliance-performance-card[data-alliance="OTH"] {
      border-top-color: #6b7280;
    }

    .alliance-performance-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }

    .card-header-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
    }

    .alliance-name {
      font-size: 1.125rem;
      font-weight: 900;
      margin: 0;
    }

    .vote-share-badge {
      font-size: 0.75rem;
      font-weight: 700;
      background: #f1f5f9;
      padding: 0.25rem 0.625rem;
      border-radius: 0.5rem;
      color: #64748b;
    }

    .card-stats {
      display: flex;
      justify-content: space-between;
      margin-bottom: 1rem;
    }

    .stat-large .stat-value {
      font-size: 2.5rem;
      font-weight: 900;
      color: #0f172a;
      line-height: 1;
    }

    .stat-large .stat-label {
      font-size: 0.625rem;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
      margin-top: 0.25rem;
    }

    .stat-small .stat-value {
      font-size: 1.125rem;
      font-weight: 700;
      color: #475569;
      line-height: 1;
    }

    .stat-small .stat-label {
      font-size: 0.625rem;
      color: #94a3b8;
      margin-top: 0.25rem;
    }

    .progress-bar-container {
      height: 0.5rem;
      background: #f1f5f9;
      border-radius: 0.25rem;
      overflow: hidden;
    }

    .progress-bar {
      height: 100%;
      border-radius: 0.25rem;
      transition: width 1s ease-out;
    }

    /* NDA Section */
    .nda-section {
      /* Section styling */
    }

    /* KPI Panel */
    .kpi-panel {

    .alliance-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1rem;
    }

    /* Hero Section */
    .hero-section {
      padding: 2rem 1.5rem;
    }

    .hero-content {
      display: flex;
      align-items: center;
      gap: 1.5rem;
      padding: 2rem;
      background: white;
      border-radius: 1rem;
      border: 2px solid rgba(180, 83, 9, 0.1);
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }

    .hero-icon {
      font-size: 3rem;
      padding: 1rem;
      background: rgba(180, 83, 9, 0.1);
      border-radius: 1rem;
    }

    .hero-text h1 {
      font-size: 1.875rem;
      font-weight: 900;
      color: #0f172a;
      margin: 0 0 0.5rem;
      letter-spacing: -0.025em;
    }

    .hero-text .year {
      color: #b45309;
    }

    .hero-text p {
      color: #64748b;
      margin: 0;
    }

    /* Stats Row */
    .stats-row {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1rem;
      padding: 0 1.5rem 2rem;
    }

    .stat-card {
      background: white;
      border-radius: 0.75rem;
      padding: 1.5rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      border: 1px solid rgba(0, 0, 0, 0.05);
    }

    .stat-value {
      font-size: 1.5rem;
      font-weight: 700;
      color: #0f172a;
    }

    .stat-label {
      font-size: 0.875rem;
      color: #64748b;
      margin-top: 0.25rem;
    }

    /* Districts Grid */
    .districts-grid-section {
      padding: 0 1.5rem 2rem;
    }

    .section-title {
      font-size: 0.75rem;
      font-weight: 900;
      color: #b45309;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      margin-bottom: 1rem;
    }

    .districts-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 1rem;
    }

    .district-card {
      background: rgba(255, 255, 255, 0.7);
      padding: 1rem;
      border-radius: 0.5rem;
      text-decoration: none;
      color: inherit;
      transition: all 0.2s;
      border: 1px solid rgba(0, 0, 0, 0.05);
    }

    .district-card:hover {
      background: #334155;
      color: white;
    }

    .district-name {
      font-weight: 600;
      margin-bottom: 0.5rem;
    }

    .district-stats {
      display: flex;
      gap: 1rem;
    }

    .district-stats span {
      font-weight: 700;
      font-size: 0.875rem;
    }

    .udf { color: #4A90E2; }
    .ldf { color: #EE4B4B; }
    .nda { color: #E86A33; }
  `]
})
export class DashboardComponent implements OnInit {
  stats = signal<Statistics | null>(null);
  detailedStats = signal<DetailedStats | null>(null);
  districts = signal<District[]>([]);
  tier = signal<'All' | 'Rural' | 'Urban'>('All');
  attributeInd = signal<boolean>(true);
  loading = signal(true);

  allianceOrder: ('LDF' | 'UDF' | 'NDA' | 'OTH')[] = ['LDF', 'UDF', 'NDA', 'OTH'];
  tierOptions: ('All' | 'Rural' | 'Urban')[] = ['All', 'Rural', 'Urban'];

  constructor(private apiService: ApiService) { }

  ngOnInit(): void {
    this.loadData();
  }

  loadData(): void {
    this.apiService.getStatistics().subscribe({
      next: (data) => this.stats.set(data),
      error: (err) => console.error('Failed to load statistics:', err)
    });

    this.loadDetailedStats();

    this.apiService.getDistricts().subscribe({
      next: (data) => {
        this.districts.set(data);
        this.loading.set(false);
      },
      error: (err) => console.error('Failed to load districts:', err)
    });
  }

  loadDetailedStats(): void {
    const filter = {
      tier: this.tier(),
      attribute_ind: this.attributeInd()
    };

    this.apiService.getDetailedStats(filter).subscribe({
      next: (data) => this.detailedStats.set(data),
      error: (err) => console.error('Failed to load detailed stats:', err)
    });
  }

  setTier(t: 'All' | 'Rural' | 'Urban'): void {
    this.tier.set(t);
    this.loadDetailedStats();
  }

  toggleAttribution(): void {
    this.attributeInd.set(!this.attributeInd());
    this.loadDetailedStats();
  }

  formatNumber(num: number): string {
    if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
    if (num >= 1000) return (num / 1000).toFixed(1) + 'K';
    return num.toString();
  }

  getAllianceData(alliance: string): AllianceStats | null {
    const stats = this.detailedStats()?.alliance_stats;
    if (!stats) return null;
    return stats.find(s => s.alliance === alliance) || null;
  }

  getNDAVoteShare(): number {
    const nda = this.getAllianceData('NDA');
    return nda?.vote_share || 0;
  }

  getAllianceColor(alliance: string): string {
    const colors: Record<string, string> = {
      'LDF': '#EE4B4B',
      'UDF': '#4A90E2',
      'NDA': '#E86A33',
      'OTH': '#6b7280'
    };
    return colors[alliance] || '#6b7280';
  }

  getDistrictSeats(district: District, alliance: string): number {
    const stats = district.stats as Record<string, { seats: number; votes: number; seat_share: number }>;
    return stats[alliance]?.seats || 0;
  }
}
