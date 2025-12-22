import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

export type AllianceType = 'LDF' | 'UDF' | 'NDA';

@Injectable({
    providedIn: 'root'
})
export class AllianceSelectionService {
    private selectedAllianceSubject = new BehaviorSubject<AllianceType>('NDA');
    selectedAlliance$ = this.selectedAllianceSubject.asObservable();

    setAlliance(alliance: AllianceType) {
        this.selectedAllianceSubject.next(alliance);
    }

    getCurrentAlliance(): AllianceType {
        return this.selectedAllianceSubject.value;
    }
}
