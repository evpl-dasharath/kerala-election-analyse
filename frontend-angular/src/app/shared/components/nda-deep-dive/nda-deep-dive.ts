import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NdaWardPerformanceCard } from '../nda-ward-performance-card/nda-ward-performance-card';
import { NdaLocalBodyPresenceCard } from '../nda-local-body-presence-card/nda-local-body-presence-card';
import { NdaReplacementAnalysisCard } from '../nda-replacement-analysis-card/nda-replacement-analysis-card';
import { DeepDiveAnalysis } from '../../../core/models/election.models';

@Component({
    selector: 'app-nda-deep-dive',
    standalone: true,
    imports: [CommonModule, NdaWardPerformanceCard, NdaLocalBodyPresenceCard, NdaReplacementAnalysisCard],
    templateUrl: './nda-deep-dive.html',
})
export class NdaDeepDiveComponent {
    @Input() data!: DeepDiveAnalysis;

    get colors() {
        if (!this.data) return {}; // Safety check
        switch (this.data.alliance) {
            case 'LDF': return {
                bgTranslucent: 'bg-red-50/50',
                borderLight: 'border-red-100',
                borderMedium: 'border-red-200',
                textMain: 'text-red-500' // Icon
            };
            case 'UDF': return {
                bgTranslucent: 'bg-blue-50/50',
                borderLight: 'border-blue-100',
                borderMedium: 'border-blue-200',
                textMain: 'text-blue-500'
            };
            default: return { // NDA
                bgTranslucent: 'bg-orange-50/50',
                borderLight: 'border-orange-100',
                borderMedium: 'border-orange-200',
                textMain: 'text-orange-500'
            };
        }
    }
}
