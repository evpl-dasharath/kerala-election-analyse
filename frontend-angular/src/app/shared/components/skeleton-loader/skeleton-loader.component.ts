import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
    selector: 'app-skeleton-loader',
    standalone: true,
    imports: [CommonModule],
    template: `
    <div 
      class="skeleton-loader relative overflow-hidden bg-gray-200"
      [class.rounded-full]="shape === 'circle'"
      [class.rounded-lg]="shape === 'rect'"
      [style.width]="width"
      [style.height]="height"
    >
      <div class="shimmer absolute inset-0"></div>
    </div>
  `,
    styles: [`
    .skeleton-loader {
      /* Base background color is set via Tailwind classes */
    }
    .shimmer {
      background: linear-gradient(
        90deg,
        rgba(255, 255, 255, 0) 0%,
        rgba(255, 255, 255, 0.4) 50%,
        rgba(255, 255, 255, 0) 100%
      );
      transform: skewX(-20deg) translateX(-150%);
      animation: shimmer 1.5s infinite;
    }
    @keyframes shimmer {
      0% { transform: skewX(-20deg) translateX(-150%); }
      100% { transform: skewX(-20deg) translateX(150%); }
    }
  `]
})
export class SkeletonLoaderComponent {
    @Input() width: string = '100%';
    @Input() height: string = '20px';
    @Input() shape: 'rect' | 'circle' = 'rect';
}
