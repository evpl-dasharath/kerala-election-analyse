import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { CountUpDirective } from '../../directives/count-up.directive';

@Component({
    selector: 'app-nda-local-body-presence-card',
    standalone: true,
    imports: [CommonModule, CountUpDirective],
    templateUrl: './nda-local-body-presence-card.html',
})
export class NdaLocalBodyPresenceCard {
    @Input() stats!: {
        leading: number;
        runnerUp: number;
        major: number;
        minor: number;
        hadRepresentation: number;
        noRepresentation: number;
    };
    @Input() alliance: string = 'NDA';

    get colors() {
        switch (this.alliance) {
            case 'LDF': return {
                borderLight: 'border-red-100',
                textMain: 'text-red-600',
                textSecondary: 'text-red-500'
            };
            case 'UDF': return {
                borderLight: 'border-blue-100',
                textMain: 'text-blue-600',
                textSecondary: 'text-blue-500'
            };
            default: return { // NDA
                borderLight: 'border-orange-100',
                textMain: 'text-orange-600',
                textSecondary: 'text-orange-500'
            };
        }
    }
}
