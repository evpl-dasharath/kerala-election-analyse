import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NDADeepDive } from '../../../core/models/election.models';

/**
 * Reusable NDA Deep Dive Component
 * 
 * Displays NDA performance metrics in a visually rich card format.
 * Can be used at state, district, or local body level.
 * 
 * Usage:
 * <app-nda-deep-dive 
 *   [data]="ndaStats" 
 *   level="state" 
 *   [voteShare]="14.7">
 * </app-nda-deep-dive>
 */
@Component({
    selector: 'app-nda-deep-dive',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div class="nda-container" [class.compact]="level === 'local-body'">
      <!-- Header -->
      <div class="nda-header">
        <div class="nda-badge">
          <span class="nda-icon">NDA</span>
        </div>
        <div class="nda-title">
          <h3>NDA Deep Dive</h3>
          <p class="subtitle">{{ getSubtitle() }}</p>
        </div>
        @if (voteShare !== undefined) {
          <div class="vote-share-badge">
            <span class="share-value">{{ voteShare }}%</span>
            <span class="share-label">Vote Share</span>
          </div>
        }
      </div>

      @if (data) {
        <!-- Ward Performance Section -->
        <div class="section">
          <div class="section-title">Ward Performance</div>
          <div class="ward-grid">
            <div class="stat-box won">
              <div class="stat-value">{{ data.seats_won || 0 }}</div>
              <div class="stat-label">Won</div>
            </div>
            <div class="stat-box second">
              <div class="stat-value">{{ data.seats_second || 0 }}</div>
              <div class="stat-label">2nd Place</div>
            </div>
            <div class="stat-box third">
              <div class="stat-value">{{ data.seats_third || 0 }}</div>
              <div class="stat-label">Close 3rd</div>
            </div>
          </div>
        </div>

        <!-- Vote Share Tiers -->
        <div class="section">
          <div class="section-title">Vote Share Tiers</div>
          <div class="tier-grid">
            <div class="tier tier-50">
              <div class="tier-value">{{ data.vote_share_50_plus || 0 }}</div>
              <div class="tier-label">50%+</div>
            </div>
            <div class="tier tier-30">
              <div class="tier-value">{{ data.vote_share_30_49 || 0 }}</div>
              <div class="tier-label">30-49%</div>
            </div>
            <div class="tier tier-20">
              <div class="tier-value">{{ data.vote_share_20_29 || 0 }}</div>
              <div class="tier-label">20-29%</div>
            </div>
            <div class="tier tier-10">
              <div class="tier-value">{{ data.vote_share_10_19 || 0 }}</div>
              <div class="tier-label">10-19%</div>
            </div>
          </div>
          <div class="tier-footer">Out of {{ data.total_wards || 0 }} total wards</div>
        </div>

        <!-- Local Body Presence (hide for local-body level) -->
        @if (level !== 'local-body') {
          <div class="section">
            <div class="section-title">Local Body Presence</div>
            <div class="presence-grid">
              <div class="presence-box rank1">
                <div class="presence-value">{{ data.bodies_number_one || 0 }}</div>
                <div class="presence-label">#1 Rank</div>
              </div>
              <div class="presence-box rank2">
                <div class="presence-value">{{ data.bodies_second || 0 }}</div>
                <div class="presence-label">#2 Rank</div>
              </div>
              <div class="presence-box major">
                <div class="presence-value">{{ data.bodies_major || 0 }}</div>
                <div class="presence-label">Major</div>
              </div>
            </div>
            <div class="presence-grid-secondary">
              <div class="presence-box minor">
                <div class="presence-value">{{ data.bodies_minor || 0 }}</div>
                <div class="presence-label">Minor</div>
              </div>
              <div class="presence-box rep">
                <div class="presence-value">{{ data.bodies_rep || 0 }}</div>
                <div class="presence-label">Rep</div>
              </div>
              <div class="presence-box norep">
                <div class="presence-value">{{ data.bodies_no_rep || 0 }}</div>
                <div class="presence-label">No Rep</div>
              </div>
            </div>
          </div>
        }

        <!-- Competitor Displacement -->
        <div class="section">
          <div class="section-title">Competitor Displacement</div>
          <div class="displacement-grid">
            <div class="displacement-box ldf">
              <div class="displacement-value">{{ data.pushed_ldf_out || 0 }}</div>
              <div class="displacement-label">Pushed LDF</div>
            </div>
            <div class="displacement-box udf">
              <div class="displacement-value">{{ data.pushed_udf_out || 0 }}</div>
              <div class="displacement-label">Pushed UDF</div>
            </div>
            <div class="displacement-box threeway">
              <div class="displacement-value">{{ data.three_way_fight || 0 }}</div>
              <div class="displacement-label">3-Way Fight</div>
            </div>
          </div>
          <div class="displacement-footer">NDA in top 2 pushing rival to distant 3rd | 3-Way = all within 10%</div>
        </div>
      } @else {
        <div class="loading">Loading NDA stats...</div>
      }
    </div>
  `,
    styles: [`
    .nda-container {
      background: linear-gradient(to bottom right, #fff7ed, #fffbeb);
      border-radius: 1rem;
      border: 1px solid #fed7aa;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }
    
    .nda-container.compact {
      padding: 1rem;
      gap: 0.75rem;
    }

    /* Header */
    .nda-header {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 0.25rem;
    }

    .nda-badge {
      width: 2rem;
      height: 2rem;
      background: linear-gradient(to bottom right, #f97316, #f59e0b);
      border-radius: 0.5rem;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 6px -1px rgba(249, 115, 22, 0.3);
    }

    .nda-icon {
      color: white;
      font-size: 0.625rem;
      font-weight: 900;
    }

    .nda-title h3 {
      font-size: 0.875rem;
      font-weight: 900;
      color: #c2410c;
      margin: 0;
    }

    .nda-title .subtitle {
      font-size: 0.625rem;
      color: rgba(194, 65, 12, 0.7);
      margin: 0;
    }

    .vote-share-badge {
      margin-left: auto;
      background: rgba(255, 255, 255, 0.8);
      padding: 0.5rem 0.75rem;
      border-radius: 1rem;
      border: 1px solid #fed7aa;
      text-align: center;
    }

    .share-value {
      font-size: 0.875rem;
      font-weight: 900;
      color: #ea580c;
    }

    .share-label {
      display: block;
      font-size: 0.5625rem;
      color: #f97316;
      font-weight: 600;
    }

    /* Sections */
    .section {
      background: rgba(255, 255, 255, 0.8);
      border-radius: 0.75rem;
      padding: 1rem;
      border: 1px solid #ffedd5;
    }

    .section-title {
      font-size: 0.625rem;
      font-weight: 700;
      color: #475569;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.75rem;
    }

    /* Ward Performance Grid */
    .ward-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.5rem;
    }

    .stat-box {
      text-align: center;
      padding: 0.75rem;
      border-radius: 0.75rem;
    }

    .stat-box.won {
      background: #ffedd5;
      border: 1px solid #fdba74;
    }

    .stat-box.won .stat-value { color: #ea580c; }
    .stat-box.won .stat-label { color: #f97316; }

    .stat-box.second {
      background: #f1f5f9;
      border: 1px solid #e2e8f0;
    }

    .stat-box.second .stat-value { color: #64748b; }
    .stat-box.second .stat-label { color: #94a3b8; }

    .stat-box.third {
      background: #fef9c3;
      border: 1px solid #fde047;
    }

    .stat-box.third .stat-value { color: #d97706; }
    .stat-box.third .stat-label { color: #f59e0b; }

    .stat-value {
      font-size: 1.5rem;
      font-weight: 900;
    }

    .stat-label {
      font-size: 0.5625rem;
      font-weight: 700;
      text-transform: uppercase;
      margin-top: 0.25rem;
    }

    /* Vote Share Tiers */
    .tier-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 0.5rem;
    }

    .tier {
      text-align: center;
      padding: 0.5rem;
      border-radius: 0.5rem;
    }

    .tier-50 { background: #f97316; }
    .tier-50 .tier-value { color: white; }
    .tier-50 .tier-label { color: #ffedd5; }

    .tier-30 { background: #fb923c; }
    .tier-30 .tier-value { color: white; }
    .tier-30 .tier-label { color: #ffedd5; }

    .tier-20 { background: #fdba74; }
    .tier-20 .tier-value { color: #9a3412; }
    .tier-20 .tier-label { color: #ea580c; }

    .tier-10 { background: #fed7aa; }
    .tier-10 .tier-value { color: #c2410c; }
    .tier-10 .tier-label { color: #f97316; }

    .tier-value {
      font-size: 1.125rem;
      font-weight: 900;
    }

    .tier-label {
      font-size: 0.5625rem;
      font-weight: 700;
    }

    .tier-footer {
      font-size: 0.5625rem;
      color: #94a3b8;
      text-align: center;
      margin-top: 0.5rem;
    }

    /* Local Body Presence */
    .presence-grid, .presence-grid-secondary {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.5rem;
    }

    .presence-grid-secondary {
      margin-top: 0.5rem;
    }

    .presence-box {
      text-align: center;
      padding: 0.5rem;
      border-radius: 0.5rem;
    }

    .presence-box.rank1 { background: #ffedd5; }
    .presence-box.rank1 .presence-value { color: #ea580c; }
    .presence-box.rank1 .presence-label { color: #f97316; }

    .presence-box.rank2 { background: #f1f5f9; }
    .presence-box.rank2 .presence-value { color: #475569; }
    .presence-box.rank2 .presence-label { color: #64748b; }

    .presence-box.major { background: #fef9c3; }
    .presence-box.major .presence-value { color: #ca8a04; }
    .presence-box.major .presence-label { color: #eab308; }

    .presence-box.minor { background: #fffbeb; }
    .presence-box.minor .presence-value { color: #d97706; }
    .presence-box.minor .presence-label { color: #f59e0b; }

    .presence-box.rep { background: #dcfce7; }
    .presence-box.rep .presence-value { color: #16a34a; }
    .presence-box.rep .presence-label { color: #22c55e; }

    .presence-box.norep { background: #fef2f2; }
    .presence-box.norep .presence-value { color: #f87171; }
    .presence-box.norep .presence-label { color: #f87171; }

    .presence-value {
      font-size: 1.125rem;
      font-weight: 900;
    }

    .presence-label {
      font-size: 0.5625rem;
      font-weight: 700;
    }

    /* Competitor Displacement */
    .displacement-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.5rem;
    }

    .displacement-box {
      text-align: center;
      padding: 0.5rem;
      border-radius: 0.5rem;
    }

    .displacement-box.ldf { 
      background: #fef2f2; 
      border: 1px solid #fecaca;
    }
    .displacement-box.ldf .displacement-value { color: #EE4B4B; }

    .displacement-box.udf { 
      background: #eff6ff; 
      border: 1px solid #bfdbfe;
    }
    .displacement-box.udf .displacement-value { color: #4A90E2; }

    .displacement-box.threeway { 
      background: #faf5ff; 
      border: 1px solid #e9d5ff;
    }
    .displacement-box.threeway .displacement-value { color: #9333ea; }

    .displacement-value {
      font-size: 1.125rem;
      font-weight: 900;
    }

    .displacement-label {
      font-size: 0.5625rem;
      font-weight: 700;
      color: #64748b;
    }

    .displacement-footer {
      font-size: 0.5625rem;
      color: #94a3b8;
      text-align: center;
      margin-top: 0.5rem;
    }

    .loading {
      text-align: center;
      color: #94a3b8;
      padding: 2rem;
    }
  `]
})
export class NdaDeepDiveComponent {
    @Input() data: NDADeepDive | null = null;
    @Input() level: 'state' | 'district' | 'local-body' = 'state';
    @Input() title?: string;
    @Input() voteShare?: number;

    getSubtitle(): string {
        if (this.title) {
            return `${this.title} Performance Analysis`;
        }
        switch (this.level) {
            case 'state': return 'State-Level Performance Analysis';
            case 'district': return 'District-Level Performance Analysis';
            case 'local-body': return 'Ward-Level Performance Analysis';
            default: return 'Performance Analysis';
        }
    }
}
