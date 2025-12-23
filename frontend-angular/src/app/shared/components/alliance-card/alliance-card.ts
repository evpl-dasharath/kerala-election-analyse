import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common'; // NgClass
import { AlliancePerformance } from '../../../core/models/election.models';

@Component({
  selector: 'app-alliance-card',
  imports: [CommonModule],
  templateUrl: './alliance-card.html',
  styleUrl: './alliance-card.css',
})
export class AllianceCard {
  @Input() data!: AlliancePerformance;

  get colorClass(): string {
    switch (this.data?.name) {
      case 'LDF': return 'border-l-red-600 border-l-4';
      case 'UDF': return 'border-l-blue-600 border-l-4';
      case 'NDA': return 'border-l-orange-500 border-l-4';
      case 'OTH': return 'border-l-gray-400 border-l-4';
      default: return 'border-l-gray-200 border-l-4';
    }
  }

  formatVotes(votes: number): string {
    if (!votes) return '0';
    if (votes >= 10000000) {
      return (votes / 10000000).toFixed(1) + 'Cr';
    } else if (votes >= 100000) {
      return (votes / 100000).toFixed(1) + 'L';
    } else if (votes >= 1000) {
      return (votes / 1000).toFixed(0) + 'K';
    }
    return votes.toString();
  }
}
