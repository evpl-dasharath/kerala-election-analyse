import { Component, EventEmitter, Input, OnInit, Output, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { ElectionDataService } from '../../core/services/election-data';
import { Observable } from 'rxjs';

@Component({
  selector: 'app-district-sidebar',
  imports: [CommonModule, RouterModule],
  templateUrl: './district-sidebar.html',
  styleUrl: './district-sidebar.css',
})
export class DistrictSidebar implements OnInit {
  @Input() isCollapsed = false;
  @Output() toggle = new EventEmitter<void>();

  private electionData = inject(ElectionDataService);
  districts$!: Observable<{ name: string, code: string }[]>;

  constructor() { }

  ngOnInit() {
    this.districts$ = this.electionData.getDistricts();
  }

  onToggle() {
    this.toggle.emit();
  }
}
