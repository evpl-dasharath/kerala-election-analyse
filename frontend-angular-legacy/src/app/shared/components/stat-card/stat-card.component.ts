import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

/**
 * Generic Stat Card Component
 * 
 * Displays a single stat value with label.
 * Used for KPI cards and summary statistics.
 */
@Component({
    selector: 'app-stat-card',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div class="stat-card" [style.border-left-color]="color">
      <div class="stat-value" [style.color]="color || '#1e293b'">{{ formatValue() }}</div>
      <div class="stat-label">{{ label }}</div>
      @if (subtitle) {
        <div class="stat-subtitle">{{ subtitle }}</div>
      }
    </div>
  `,
    styles: [`
    .stat-card {
      background: #1e293b;
      border-radius: 0.75rem;
      padding: 1.5rem;
      border-left: 4px solid transparent;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }

    .stat-value {
      font-size: 2rem;
      font-weight: 700;
      color: white;
    }

    .stat-label {
      font-size: 0.875rem;
      color: #94a3b8;
      margin-top: 0.25rem;
    }

    .stat-subtitle {
      font-size: 0.75rem;
      color: #64748b;
      margin-top: 0.5rem;
    }
  `]
})
export class StatCardComponent {
    @Input() value: number | string = 0;
    @Input() label: string = '';
    @Input() subtitle?: string;
    @Input() color?: string;
    @Input() format: 'number' | 'compact' | 'none' = 'number';

    formatValue(): string {
        if (this.format === 'none' || typeof this.value === 'string') {
            return String(this.value);
        }

        const num = Number(this.value);
        if (this.format === 'compact') {
            if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
            if (num >= 1000) return (num / 1000).toFixed(1) + 'K';
        }
        return num.toLocaleString();
    }
}
