import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CountUpDirective } from '../../directives/count-up.directive';

@Component({
    selector: 'app-nda-ward-performance-card',
    standalone: true,
    imports: [CommonModule, CountUpDirective],
    templateUrl: './nda-ward-performance-card.html',
})
export class NdaWardPerformanceCard {
    @Input() stats!: { won: number; closeSecond: number; secondPlace: number; closeThird: number; third: number };
    @Input() voteShareDistribution!: { range: string; count: number }[];
    @Input() alliance: string = 'NDA';
    @Input() totalWards: number = 21900; // Default for state level

    // Calculate total from voteShareDistribution for percentage
    get voteShareTotal(): number {
        if (!this.voteShareDistribution) return this.totalWards;
        const sum = this.voteShareDistribution.reduce((acc, item) => acc + item.count, 0);
        return sum > 0 ? sum : this.totalWards;
    }

    get colors() {
        switch (this.alliance) {
            case 'LDF': return {
                bgLight: 'bg-red-50',
                borderLight: 'border-red-100',
                borderMedium: 'border-red-200',
                textDark: 'text-red-800',
                textMain: 'text-red-600',
                bar: 'bg-red-500' // Darker bar for visibility
            };
            case 'UDF': return {
                bgLight: 'bg-blue-50',
                borderLight: 'border-blue-100',
                borderMedium: 'border-blue-200',
                textDark: 'text-blue-800',
                textMain: 'text-blue-600',
                bar: 'bg-blue-500'
            };
            default: return { // NDA
                bgLight: 'bg-orange-50',
                borderLight: 'border-orange-100',
                borderMedium: 'border-orange-200',
                textDark: 'text-orange-800',
                textMain: 'text-orange-600',
                bar: 'bg-orange-400'
            };
        }
    }
}
