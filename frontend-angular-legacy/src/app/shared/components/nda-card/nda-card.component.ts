import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NDADeepDive } from '../../../core/models/election.models';

/**
 * Responsive NDA Deep Dive Card
 * 
 * A single reusable component that displays NDA performance metrics.
 * Adapts layout based on available space:
 * - 2 columns: State view (main page with full width)
 * - 1 column: District/Local Body views (constrained width)
 * 
 * Usage:
 * <app-nda-card [data]="ndaStats" [compact]="false"></app-nda-card>
 */
@Component({
    selector: 'app-nda-card',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div class="nda-card" [class.compact]="compact">
      <!-- Header -->
      <div class="card-header">
        <div class="header-left">
          <div class="nda-badge">NDA</div>
          <div class="header-text">
            <h3>Deep Dive</h3>
            @if (contextLabel) {
              <span class="context">{{ contextLabel }}</span>
            }
          </div>
        </div>
        @if (voteShare !== undefined) {
          <div class="vote-share-badge">
            <span class="share-value">{{ voteShare }}%</span>
            <span class="share-label">Vote Share</span>
          </div>
        }
      </div>

      @if (data) {
        <div class="sections-grid" [class.two-col]="!compact">
          <!-- Ward Performance -->
          <div class="section">
            <div class="section-header">
              <span class="icon">🎯</span>
              <span class="section-title">Ward Results</span>
            </div>
            <div class="metrics-row">
              <div class="metric-box won">
                <div class="metric-value">{{ data.seats_won || 0 }}</div>
                <div class="metric-label">Won</div>
              </div>
              <div class="metric-box second">
                <div class="metric-value">{{ data.seats_second || 0 }}</div>
                <div class="metric-label">2nd Place</div>
              </div>
              <div class="metric-box third">
                <div class="metric-value">{{ data.seats_third || 0 }}</div>
                <div class="metric-label">Close 3rd</div>
              </div>
            </div>
          </div>

          <!-- Vote Share Tiers -->
          <div class="section">
            <div class="section-header">
              <span class="icon">📊</span>
              <span class="section-title">Vote Share Distribution</span>
            </div>
            <div class="tiers-row">
              <div class="tier t50">
                <div class="tier-value">{{ data.vote_share_50_plus || 0 }}</div>
                <div class="tier-label">50%+</div>
              </div>
              <div class="tier t30">
                <div class="tier-value">{{ data.vote_share_30_49 || 0 }}</div>
                <div class="tier-label">30-49%</div>
              </div>
              <div class="tier t20">
                <div class="tier-value">{{ data.vote_share_20_29 || 0 }}</div>
                <div class="tier-label">20-29%</div>
              </div>
              <div class="tier t10">
                <div class="tier-value">{{ data.vote_share_10_19 || 0 }}</div>
                <div class="tier-label">10-19%</div>
              </div>
            </div>
            <div class="tier-footer">Out of {{ data.total_wards || 0 }} wards</div>
          </div>

          <!-- Local Body Presence (hide for local-body level) -->
          @if (level !== 'local-body') {
            <div class="section">
              <div class="section-header">
                <span class="icon">🏛️</span>
                <span class="section-title">Local Body Presence</span>
              </div>
              <div class="presence-grid">
                <div class="presence-box rank1">
                  <div class="presence-value">{{ data.bodies_number_one || 0 }}</div>
                  <div class="presence-label">#1 Rank</div>
                  <div class="presence-desc">Leading</div>
                </div>
                <div class="presence-box rank2">
                  <div class="presence-value">{{ data.bodies_second || 0 }}</div>
                  <div class="presence-label">#2 Rank</div>
                  <div class="presence-desc">Runner-up</div>
                </div>
                <div class="presence-box major">
                  <div class="presence-value">{{ data.bodies_major || 0 }}</div>
                  <div class="presence-label">Major</div>
                  <div class="presence-desc">20%+ share</div>
                </div>
                <div class="presence-box minor">
                  <div class="presence-value">{{ data.bodies_minor || 0 }}</div>
                  <div class="presence-label">Minor</div>
                  <div class="presence-desc">10-19%</div>
                </div>
                <div class="presence-box rep">
                  <div class="presence-value">{{ data.bodies_rep || 0 }}</div>
                  <div class="presence-label">Rep</div>
                  <div class="presence-desc">Has seats</div>
                </div>
                <div class="presence-box norep">
                  <div class="presence-value">{{ data.bodies_no_rep || 0 }}</div>
                  <div class="presence-label">No Rep</div>
                  <div class="presence-desc">Zero seats</div>
                </div>
              </div>
            </div>
          }

          <!-- Competitor Displacement -->
          <div class="section">
            <div class="section-header">
              <span class="icon">⚔️</span>
              <span class="section-title">Competitive Impact</span>
            </div>
            <div class="displacement-row">
              <div class="displacement-box ldf">
                <div class="displacement-value">{{ data.pushed_ldf_out || 0 }}</div>
                <div class="displacement-label">Pushed LDF</div>
                <div class="displacement-desc">to 3rd place</div>
              </div>
              <div class="displacement-box udf">
                <div class="displacement-value">{{ data.pushed_udf_out || 0 }}</div>
                <div class="displacement-label">Pushed UDF</div>
                <div class="displacement-desc">to 3rd place</div>
              </div>
              <div class="displacement-box threeway">
                <div class="displacement-value">{{ data.three_way_fight || 0 }}</div>
                <div class="displacement-label">3-Way Fight</div>
                <div class="displacement-desc">All within 10%</div>
              </div>
            </div>
          </div>
        </div>
      } @else {
        <div class="loading">
          <div class="loading-spinner"></div>
          <span>Loading NDA stats...</span>
        </div>
      }
    </div>
  `,
    styles: [`
    .nda-card {
      background: linear-gradient(135deg, #fff7ed 0%, #fffbeb 50%, #fff7ed 100%);
      border-radius: 1rem;
      border: 1px solid rgba(251, 146, 60, 0.2);
      overflow: hidden;
      box-shadow: 0 4px 6px -1px rgba(249, 115, 22, 0.1);
    }

    /* Header */
    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 1.25rem;
      border-bottom: 1px solid rgba(251, 146, 60, 0.15);
      background: rgba(255, 255, 255, 0.5);
    }

    .header-left {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }

    .nda-badge {
      background: linear-gradient(135deg, #f97316, #fb923c);
      color: white;
      font-size: 0.75rem;
      font-weight: 900;
      padding: 0.5rem 0.75rem;
      border-radius: 0.5rem;
      letter-spacing: 0.05em;
      box-shadow: 0 4px 6px -1px rgba(249, 115, 22, 0.3);
    }

    .header-text h3 {
      font-size: 1rem;
      font-weight: 900;
      color: #c2410c;
      margin: 0;
    }

    .context {
      font-size: 0.75rem;
      color: rgba(194, 65, 12, 0.7);
    }

    .vote-share-badge {
      background: white;
      padding: 0.5rem 1rem;
      border-radius: 2rem;
      border: 1px solid rgba(251, 146, 60, 0.2);
      text-align: center;
    }

    .share-value {
      font-size: 1.125rem;
      font-weight: 900;
      color: #ea580c;
    }

    .share-label {
      display: block;
      font-size: 0.625rem;
      color: #f97316;
      font-weight: 600;
    }

    /* Sections Grid */
    .sections-grid {
      padding: 1rem;
      display: grid;
      gap: 1rem;
      grid-template-columns: 1fr;
    }

    .sections-grid.two-col {
      grid-template-columns: repeat(2, 1fr);
    }

    /* Section */
    .section {
      background: rgba(255, 255, 255, 0.8);
      border-radius: 0.75rem;
      padding: 1rem;
      border: 1px solid rgba(251, 146, 60, 0.1);
    }

    .section-header {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      margin-bottom: 0.75rem;
    }

    .icon {
      font-size: 1rem;
    }

    .section-title {
      font-size: 0.6875rem;
      font-weight: 700;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    /* Ward Performance */
    .metrics-row {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.5rem;
    }

    .metric-box {
      text-align: center;
      padding: 0.75rem 0.5rem;
      border-radius: 0.5rem;
    }

    .metric-box.won { background: rgba(255, 237, 213, 0.8); }
    .metric-box.won .metric-value { color: #ea580c; }
    .metric-box.won .metric-label { color: #f97316; }

    .metric-box.second { background: rgba(241, 245, 249, 0.8); }
    .metric-box.second .metric-value { color: #64748b; }
    .metric-box.second .metric-label { color: #94a3b8; }

    .metric-box.third { background: rgba(254, 249, 195, 0.8); }
    .metric-box.third .metric-value { color: #d97706; }
    .metric-box.third .metric-label { color: #f59e0b; }

    .metric-value {
      font-size: 1.5rem;
      font-weight: 900;
      line-height: 1;
    }

    .metric-label {
      font-size: 0.625rem;
      font-weight: 700;
      text-transform: uppercase;
      margin-top: 0.25rem;
    }

    /* Vote Share Tiers */
    .tiers-row {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 0.375rem;
    }

    .tier {
      text-align: center;
      padding: 0.5rem;
      border-radius: 0.375rem;
    }

    .t50 { background: #f97316; }
    .t50 .tier-value, .t50 .tier-label { color: white; }

    .t30 { background: #fb923c; }
    .t30 .tier-value, .t30 .tier-label { color: white; }

    .t20 { background: #fdba74; }
    .t20 .tier-value { color: #9a3412; }
    .t20 .tier-label { color: #ea580c; }

    .t10 { background: #fed7aa; }
    .t10 .tier-value { color: #c2410c; }
    .t10 .tier-label { color: #f97316; }

    .tier-value {
      font-size: 1.125rem;
      font-weight: 900;
      line-height: 1;
    }

    .tier-label {
      font-size: 0.5625rem;
      font-weight: 700;
      margin-top: 0.125rem;
    }

    .tier-footer {
      text-align: center;
      font-size: 0.625rem;
      color: #94a3b8;
      margin-top: 0.5rem;
    }

    /* Local Body Presence */
    .presence-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.375rem;
    }

    .presence-box {
      text-align: center;
      padding: 0.5rem;
      border-radius: 0.375rem;
    }

    .presence-box.rank1 { background: rgba(255, 237, 213, 0.8); }
    .presence-box.rank1 .presence-value { color: #ea580c; }

    .presence-box.rank2 { background: rgba(241, 245, 249, 0.8); }
    .presence-box.rank2 .presence-value { color: #475569; }

    .presence-box.major { background: rgba(254, 249, 195, 0.8); }
    .presence-box.major .presence-value { color: #ca8a04; }

    .presence-box.minor { background: rgba(255, 251, 235, 0.8); }
    .presence-box.minor .presence-value { color: #d97706; }

    .presence-box.rep { background: rgba(220, 252, 231, 0.8); }
    .presence-box.rep .presence-value { color: #16a34a; }

    .presence-box.norep { background: rgba(254, 242, 242, 0.8); }
    .presence-box.norep .presence-value { color: #ef4444; }

    .presence-value {
      font-size: 1.25rem;
      font-weight: 900;
      line-height: 1;
    }

    .presence-label {
      font-size: 0.625rem;
      font-weight: 700;
      color: #64748b;
      margin-top: 0.125rem;
    }

    .presence-desc {
      font-size: 0.5625rem;
      color: #94a3b8;
    }

    /* Competitor Displacement */
    .displacement-row {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.5rem;
    }

    .displacement-box {
      text-align: center;
      padding: 0.625rem;
      border-radius: 0.5rem;
    }

    .displacement-box.ldf { 
      background: rgba(254, 242, 242, 0.8);
      border: 1px solid rgba(239, 68, 68, 0.2);
    }
    .displacement-box.ldf .displacement-value { color: #EE4B4B; }

    .displacement-box.udf { 
      background: rgba(239, 246, 255, 0.8);
      border: 1px solid rgba(74, 144, 226, 0.2);
    }
    .displacement-box.udf .displacement-value { color: #4A90E2; }

    .displacement-box.threeway { 
      background: rgba(250, 245, 255, 0.8);
      border: 1px solid rgba(147, 51, 234, 0.2);
    }
    .displacement-box.threeway .displacement-value { color: #9333ea; }

    .displacement-value {
      font-size: 1.25rem;
      font-weight: 900;
      line-height: 1;
    }

    .displacement-label {
      font-size: 0.625rem;
      font-weight: 700;
      color: #475569;
      margin-top: 0.25rem;
    }

    .displacement-desc {
      font-size: 0.5625rem;
      color: #94a3b8;
    }

    /* Loading */
    .loading {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 3rem;
      gap: 0.75rem;
      color: #94a3b8;
    }

    .loading-spinner {
      width: 2rem;
      height: 2rem;
      border: 3px solid #fed7aa;
      border-top-color: #f97316;
      border-radius: 50%;
      animation: spin 1s linear infinite;
    }

    @keyframes spin {
      to { transform: rotate(360deg); }
    }

    /* Compact Mode Adjustments */
    .compact .card-header {
      padding: 1rem;
    }

    .compact .sections-grid {
      padding: 0.75rem;
      gap: 0.75rem;
    }

    .compact .section {
      padding: 0.75rem;
    }

    .compact .metric-value,
    .compact .presence-value,
    .compact .displacement-value {
      font-size: 1.125rem;
    }

    .compact .tier-value {
      font-size: 1rem;
    }
  `]
})
export class NdaCardComponent {
    @Input() data: NDADeepDive | null = null;
    @Input() level: 'state' | 'district' | 'local-body' = 'state';
    @Input() compact: boolean = false;
    @Input() contextLabel?: string;
    @Input() voteShare?: number;
}
