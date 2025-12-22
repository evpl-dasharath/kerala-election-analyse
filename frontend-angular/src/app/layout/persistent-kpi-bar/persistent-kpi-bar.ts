import { Component } from '@angular/core';
import { StateAllianceKpi } from './state-alliance-kpi/state-alliance-kpi';
import { NdaKpiBar } from './nda-kpi-bar/nda-kpi-bar';

@Component({
  selector: 'app-persistent-kpi-bar',
  imports: [StateAllianceKpi, NdaKpiBar],
  templateUrl: './persistent-kpi-bar.html',
  styleUrl: './persistent-kpi-bar.css',
})
export class PersistentKpiBar {

}
