import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NDADeepDive } from '../../../core/models/election.models';

/**
 * Horizontal NDA Deep Dive Bar
 * 
 * Persistent bar shown in KPI panel across all views.
 * Values update based on current filters (state/district/tier).
 * 
 * Design: Single horizontal row with all metrics inline.
 */
@Component({
    selector: 'app-nda-horizontal-bar',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div class="nda-bar">
      <!-- Header Badge -->
      <div class="nda-header">
        <div class="nda-badge">
          <span class="badge-text">NDA</span>
        </div>
        <div class="header-text">
          <span class="title">Deep Dive</span>
          @if (voteShare !== undefined) {
            <span class="vote-share">{{ voteShare }}%</span>
          }
        </div>
      </div>

      @if (data) {
        <!-- Ward Performance -->
        <div class="section">
          <div class="metrics">
            <div class="metric won">
              <span class="value">{{ data.seats_won || 0 }}</span>
              <span class="label">Won</span>
            </div>
            <div class="metric second">
              <span class="value">{{ data.seats_second || 0 }}</span>
              <span class="label">2nd</span>
            </div>
            <div class="metric third">
              <span class="value">{{ data.seats_third || 0 }}</span>
              <span class="label">Close 3rd</span>
            </div>
          </div>
        </div>

        <div class="divider"></div>

        <!-- Vote Share Tiers -->
        <div class="section">
          <div class="metrics tiers">
            <div class="tier tier-50">
              <span class="value">{{ data.vote_share_50_plus || 0 }}</span>
              <span class="label">50%+</span>
            </div>
            <div class="tier tier-30">
              <span class="value">{{ data.vote_share_30_49 || 0 }}</span>
              <span class="label">30-49%</span>
            </div>
            <div class="tier tier-20">
              <span class="value">{{ data.vote_share_20_29 || 0 }}</span>
              <span class="label">20-29%</span>
            </div>
            <div class="tier tier-10">
              <span class="value">{{ data.vote_share_10_19 || 0 }}</span>
              <span class="label">10-19%</span>
            </div>
          </div>
        </div>

        <div class="divider"></div>

        <!-- Local Body Presence -->
        <div class="section">
          <div class="metrics presence">
            <div class="metric rank1">
              <span class="value">{{ data.bodies_number_one || 0 }}</span>
              <span class="label">#1</span>
            </div>
            <div class="metric rank2">
              <span class="value">{{ data.bodies_second || 0 }}</span>
              <span class="label">#2</span>
            </div>
            <div class="metric major">
              <span class="value">{{ data.bodies_major || 0 }}</span>
              <span class="label">Major</span>
            </div>
            <div class="metric minor">
              <span class="value">{{ data.bodies_minor || 0 }}</span>
              <span class="label">Minor</span>
            </div>
            <div class="metric rep">
              <span class="value">{{ data.bodies_rep || 0 }}</span>
              <span class="label">Rep</span>
            </div>
            <div class="metric norep">
              <span class="value">{{ data.bodies_no_rep || 0 }}</span>
              <span class="label">No Rep</span>
            </div>
          </div>
        </div>

        <div class="divider"></div>

        <!-- Competitor Displacement -->
        <div class="section">
          <div class="metrics displacement">
            <div class="metric ldf">
              <span class="value">{{ data.pushed_ldf_out || 0 }}</span>
              <span class="label">Pushed LDF</span>
            </div>
            <div class="metric udf">
              <span class="value">{{ data.pushed_udf_out || 0 }}</span>
              <span class="label">Pushed UDF</span>
            </div>
            <div class="metric threeway">
              <span class="value">{{ data.three_way_fight || 0 }}</span>
              <span class="label">3-Way</span>
            </div>
          </div>
        </div>
      } @else {
        <div class="loading">Loading...</div>
      }
    </div>
  `,
    styles: [`
    .nda-bar {
      background: linear-gradient(to right, #fff7ed, #fffbeb, #fff7ed);
      border-radius: 1rem;
      border: 1px solid rgba(251, 146, 60, 0.2);
      padding: 1rem 1.5rem;
      display: flex;
      align-items: center;
      gap: 1.5rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      overflow-x: auto;
    }

    /* Header */
    .nda-header {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      padding-right: 1.5rem;
      border-right: 1px solid rgba(251, 146, 60, 0.2);
      min-width: max-content;
    }

    .nda-badge {
      width: 2.5rem;
      height: 2.5rem;
      background: linear-gradient(135deg, #f97316, #fb923c);
      border-radius: 0.75rem;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 6px -1px rgba(249, 115, 22, 0.3);
    }

    .badge-text {
      color: white;
      font-size: 0.75rem;
      font-weight: 900;
      letter-spacing: 0.05em;
    }

    .header-text {
      display: flex;
      flex-direction: column;
      gap: 0.125rem;
    }

    .title {
      font-size: 0.875rem;
      font-weight: 900;
      color: #c2410c;
    }

    .vote-share {
      font-size: 0.75rem;
      font-weight: 700;
      color: #f97316;
    }

    /* Sections */
    .section {
      display: flex;
      align-items: center;
      min-width: max-content;
    }

    .metrics {
      display: flex;
      gap: 0.75rem;
    }

    .metric, .tier {
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 0.5rem 0.75rem;
      border-radius: 0.5rem;
      min-width: 3.5rem;
    }

    .value {
      font-size: 1.25rem;
      font-weight: 900;
      line-height: 1;
    }

    .label {
      font-size: 0.625rem;
      font-weight: 700;
      text-transform: uppercase;
      margin-top: 0.25rem;
      white-space: nowrap;
    }

    /* Ward Performance */
    .metric.won {
      background: rgba(255, 237, 213, 0.8);
    }
    .metric.won .value { color: #ea580c; }
    .metric.won .label { color: #f97316; }

    .metric.second {
      background: rgba(241, 245, 249, 0.8);
    }
    .metric.second .value { color: #64748b; }
    .metric.second .label { color: #94a3b8; }

    .metric.third {
      background: rgba(254, 249, 195, 0.8);
    }
    .metric.third .value { color: #d97706; }
    .metric.third .label { color: #f59e0b; }

    /* Vote Share Tiers */
    .tiers {
      gap: 0.5rem;
    }

    .tier-50 { background: #f97316; }
    .tier-50 .value, .tier-50 .label { color: white; }

    .tier-30 { background: #fb923c; }
    .tier-30 .value, .tier-30 .label { color: white; }

    .tier-20 { background: #fdba74; }
    .tier-20 .value { color: #9a3412; }
    .tier-20 .label { color: #ea580c; }

    .tier-10 { background: #fed7aa; }
    .tier-10 .value { color: #c2410c; }
    .tier-10 .label { color: #f97316; }

    /* Local Body Presence */
    .presence {
      gap: 0.5rem;
    }

    .metric.rank1 { background: rgba(255, 237, 213, 0.8); }
    .metric.rank1 .value { color: #ea580c; }
    .metric.rank1 .label { color: #f97316; }

    .metric.rank2 { background: rgba(241, 245, 249, 0.8); }
    .metric.rank2 .value { color: #475569; }
    .metric.rank2 .label { color: #64748b; }

    .metric.major { background: rgba(254, 249, 195, 0.8); }
    .metric.major .value { color: #ca8a04; }
    .metric.major .label { color: #eab308; }

    .metric.minor { background: rgba(255, 251, 235, 0.8); }
    .metric.minor .value { color: #d97706; }
    .metric.minor .label { color: #f59e0b; }

    .metric.rep { background: rgba(220, 252, 231, 0.8); }
    .metric.rep .value { color: #16a34a; }
    .metric.rep .label { color: #22c55e; }

    .metric.norep { background: rgba(254, 242, 242, 0.8); }
    .metric.norep .value { color: #f87171; }
    .metric.norep .label { color: #f87171; }

    /* Competitor Displacement */
    .displacement {
      gap: 0.75rem;
    }

    .metric.ldf { background: rgba(254, 242, 242, 0.8); }
    .metric.ldf .value { color: #EE4B4B; }
    .metric.ldf .label { color: #64748b; }

    .metric.udf { background: rgba(239, 246, 255, 0.8); }
    .metric.udf .value { color: #4A90E2; }
    .metric.udf .label { color: #64748b; }

    .metric.threeway { background: rgba(250, 245, 255, 0.8); }
    .metric.threeway .value { color: #9333ea; }
    .metric.threeway .label { color: #64748b; }

    /* Divider */
    .divider {
      width: 1px;
      height: 2.5rem;
      background: rgba(251, 146, 60, 0.2);
      flex-shrink: 0;
    }

    .loading {
      color: #94a3b8;
      font-size: 0.875rem;
      padding: 0 1rem;
    }
  `]
})
export class NdaHorizontalBarComponent {
    @Input() data: NDADeepDive | null = null;
    @Input() voteShare?: number;
}
