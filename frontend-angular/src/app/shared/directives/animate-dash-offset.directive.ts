import { Directive, ElementRef, Input, OnChanges, SimpleChanges, Renderer2, AfterViewInit } from '@angular/core';

@Directive({
    selector: '[appAnimateDashOffset]',
    standalone: true
})
export class AnimateDashOffsetDirective implements OnChanges, AfterViewInit {
    @Input('appAnimateDashOffset') targetDashArray: string = '';
    @Input() duration: number = 2000;

    constructor(private el: ElementRef, private renderer: Renderer2) { }

    ngAfterViewInit() {
        // Initial state: hidden (stroke-dasharray 0 followed by large gap)
        this.renderer.setAttribute(this.el.nativeElement, 'stroke-dasharray', '0 1000');
        // Force reflow
        this.el.nativeElement.getBoundingClientRect();

        // Set transition
        this.renderer.setStyle(this.el.nativeElement, 'transition', `stroke-dasharray ${this.duration}ms cubic-bezier(0.25, 0.8, 0.25, 1)`);

        // Trigger animation to target
        setTimeout(() => {
            this.renderer.setAttribute(this.el.nativeElement, 'stroke-dasharray', this.targetDashArray);
        }, 100);
    }

    ngOnChanges(changes: SimpleChanges) {
        if (changes['targetDashArray'] && !changes['targetDashArray'].firstChange) {
            this.renderer.setAttribute(this.el.nativeElement, 'stroke-dasharray', this.targetDashArray);
        }
    }
}
