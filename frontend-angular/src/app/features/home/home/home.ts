import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { AlliancePerformanceSection } from '../alliance-performance-section/alliance-performance-section';
import { NdaDeepDiveSection } from '../nda-deep-dive-section/nda-deep-dive-section';
import { SkeletonLoaderComponent } from '../../../shared/components/skeleton-loader/skeleton-loader.component';

@Component({
  selector: 'app-home',
  imports: [CommonModule, AlliancePerformanceSection, NdaDeepDiveSection],
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export class Home {

}
