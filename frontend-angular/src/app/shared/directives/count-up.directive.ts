import { Directive, ElementRef, Input, OnChanges, SimpleChanges, NgZone, DestroyRef, inject } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';

@Directive({
    selector: '[appCountUp]',
    standalone: true
})
export class CountUpDirective implements OnChanges {
    @Input('appCountUp') targetValue: number = 0;
    @Input() duration: number = 2000;
    @Input() prefix: string = '';
    @Input() suffix: string = '';

    private elementRef = inject(ElementRef);
    private zone = inject(NgZone);
    private destroyRef = inject(DestroyRef);

    private startTime: number | null = null;
    private startValue: number = 0;
    private animationFrameId: number | null = null;

    ngOnChanges(changes: SimpleChanges): void {
        if (changes['targetValue']) {
            this.animate();
        }
    }

    private animate() {
        this.zone.runOutsideAngular(() => {
            this.startValue = 0; // Or current value if we want to transition between updates
            this.startTime = null;
            if (this.animationFrameId) cancelAnimationFrame(this.animationFrameId);

            const step = (timestamp: number) => {
                if (!this.startTime) this.startTime = timestamp;
                const progress = Math.min((timestamp - this.startTime) / this.duration, 1);

                // Easing function (easeOutExpo)
                const ease = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);

                const current = Math.floor(ease * (this.targetValue - this.startValue) + this.startValue);

                this.elementRef.nativeElement.textContent = `${this.prefix}${current}${this.suffix}`;

                if (progress < 1) {
                    this.animationFrameId = requestAnimationFrame(step);
                } else {
                    // Ensure precise final value
                    this.elementRef.nativeElement.textContent = `${this.prefix}${this.targetValue}${this.suffix}`;
                }
            };

            this.animationFrameId = requestAnimationFrame(step);
        });
    }
}
