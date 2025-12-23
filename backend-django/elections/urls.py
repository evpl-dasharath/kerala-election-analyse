"""
URL Configuration for Elections API
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from elections.views.election_viewsets import (
    DistrictViewSet, DistrictListView, LocalBodyViewSet,
    LocalBodyResultsView, LocalBodyWardsView, LocalBodyNDAStatsView,
    WardResultsView, AllianceStatsView, DetailedStatsView,
    StatisticsView, SearchView
)

# Router for viewsets
router = DefaultRouter()
router.register(r'districts', DistrictViewSet, basename='district')

urlpatterns = [
    # ViewSet routes
    path('', include(router.urls)),
    
    # Lightweight districts list (for sidebar - no stats computation)
    path('districts-list/',
         DistrictListView.as_view(),
         name='districts-list'),
    
    # District -> Local Bodies
    path('districts/<str:district_code>/local-bodies/', 
         LocalBodyViewSet.as_view({'get': 'list'}), 
         name='district-local-bodies'),
    
    # Local Body endpoints
    path('local-bodies/<str:lb_code>/results/', 
         LocalBodyResultsView.as_view(), 
         name='local-body-results'),
    path('local-bodies/<str:lb_code>/wards/', 
         LocalBodyWardsView.as_view(), 
         name='local-body-wards'),
    path('local-bodies/<str:lb_code>/nda-stats/', 
         LocalBodyNDAStatsView.as_view(), 
         name='local-body-nda-stats'),
    
    # Ward endpoints
    path('wards/<str:ward_code>/results/', 
         WardResultsView.as_view(), 
         name='ward-results'),
    
    # Analysis endpoints
    path('analysis/alliance-stats/', 
         AllianceStatsView.as_view(), 
         name='alliance-stats'),
    path('analysis/detailed-stats/', 
         DetailedStatsView.as_view(), 
         name='detailed-stats'),
    
    # General endpoints
    path('statistics/', 
         StatisticsView.as_view(), 
         name='statistics'),
    path('search/', 
         SearchView.as_view(), 
         name='search'),
]
