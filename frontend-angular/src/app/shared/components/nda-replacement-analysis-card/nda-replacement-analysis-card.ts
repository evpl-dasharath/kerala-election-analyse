import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CountUpDirective } from '../../directives/count-up.directive';

@Component({
    selector: 'app-nda-replacement-analysis-card',
    standalone: true,
    imports: [CommonModule, CountUpDirective],
    templateUrl: './nda-replacement-analysis-card.html',
})
export class NdaReplacementAnalysisCard {
    @Input() replacementAnalysis!: {
        category: string;
        count: number;
        percentage: number;
    }[];
    @Input() alliance: string = 'NDA';

    get headerColor() {
        switch (this.alliance) {
            case 'LDF': return 'border-red-500';
            case 'UDF': return 'border-blue-500';
            default: return 'border-orange-500'; // NDA
        }
    }
}
