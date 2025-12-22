import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

/**
 * Alliance Card Component
 * 
 * Displays alliance performance with seats, votes, and vote share.
 * Matches the React design with border-top color accent.
 */
@Component({
    selector: 'app-alliance-card',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div class="alliance-card" [style.border-top-color]="getColor()">
      <div class="card-header">
        <h3 [style.color]="getColor()">{{ alliance }}</h3>
        <span class="vote-badge">{{ voteShare }}% Votes</span>
      </div>
      <div class="card-body">
        <span class="seats-value">{{ seats | number }}</span>
        <span class="seats-label">Seats Won</span>
      </div>
      <div class="card-footer">
        {{ formatVotes(votes) }} Votes
      </div>
    </div>
  `,
    styles: [`
    .alliance-card {
      background: white;
      border-radius: 1rem;
      padding: 1rem;
      border-top: 4px solid;
      box-shadow: 0 1px 3px rgba(0,0,0,0.1);
      transition: transform 0.2s;
      position: relative;
      overflow: hidden;
    }

    .alliance-card:hover {
      transform: translateY(-4px);
    }

    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 0.5rem;
    }

    .card-header h3 {
      font-size: 1.125rem;
      font-weight: 900;
      letter-spacing: -0.025em;
      margin: 0;
    }

    .vote-badge {
      font-size: 0.75rem;
      font-weight: 700;
      background: #f1f5f9;
      padding: 0.25rem 0.5rem;
      border-radius: 0.5rem;
      color: #64748b;
    }

    .card-body {
      display: flex;
      align-items: baseline;
      gap: 0.5rem;
    }

    .seats-value {
      font-size: 2.25rem;
      font-weight: 900;
      color: #1e293b;
    }

    .seats-label {
      font-size: 0.75rem;
      font-weight: 700;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    .card-footer {
      margin-top: 0.5rem;
      font-size: 0.75rem;
      font-weight: 500;
      color: #94a3b8;
    }
  `]
})
export class AllianceCardComponent {
    @Input() alliance: 'UDF' | 'LDF' | 'NDA' | 'OTH' = 'UDF';
    @Input() seats: number = 0;
    @Input() votes: number = 0;
    @Input() voteShare: number = 0;

    private readonly colors: Record<string, string> = {
        'UDF': '#4A90E2',
        'LDF': '#EE4B4B',
        'NDA': '#E86A33',
        'OTH': '#6b7280'
    };

    getColor(): string {
        return this.colors[this.alliance] || '#6b7280';
    }

    formatVotes(votes: number): string {
        if (votes >= 100000) {
            return (votes / 100000).toFixed(2) + ' Lakh';
        }
        if (votes >= 1000) {
            return (votes / 1000).toFixed(1) + 'K';
        }
        return votes.toLocaleString();
    }
}
