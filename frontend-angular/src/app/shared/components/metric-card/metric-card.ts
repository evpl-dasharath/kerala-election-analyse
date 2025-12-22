import { Component, Input } from '@angular/core';
import { NgIf } from '@angular/common';

@Component({
  selector: 'app-metric-card',
  imports: [NgIf],
  templateUrl: './metric-card.html',
  styleUrl: './metric-card.css',
})
export class MetricCard {
  @Input() title: string = '';
  @Input() subtitle: string = '';
  @Input() icon: string = '';
}
