import { Component, Input } from '@angular/core';
import { NgIf, NgClass } from '@angular/common';

@Component({
  selector: 'app-kpi-tile',
  imports: [NgIf, NgClass],
  templateUrl: './kpi-tile.html',
  styleUrl: './kpi-tile.css',
})
export class KpiTile {
  @Input() label: string = '';
  @Input() value: string | number = '';
  @Input() subValue: string = '';
  @Input() trend: 'up' | 'down' | 'neutral' = 'neutral';
}
