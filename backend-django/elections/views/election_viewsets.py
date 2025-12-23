"""
ViewSets for Kerala Elections API
=================================
REST API endpoints with optimized queries (eliminating N+1 problem).
"""
from collections import defaultdict
from functools import lru_cache
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Sum, Count, Q, F, Prefetch
from django.shortcuts import get_object_or_404
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

from elections.models import Alliance, Party, District, LocalBody, Ward, Result
from elections.serializers.election_serializers import (
    AllianceSerializer, PartySerializer, DistrictSerializer, DistrictWithStatsSerializer,
    LocalBodySerializer, LocalBodyWithStatsSerializer, WardSerializer, 
    ResultSerializer, WardResultSerializer, PartyResultSerializer,
    AllianceStatsSerializer, StatisticsSerializer, NDADeepDiveSerializer, DetailedStatsSerializer
)
from elections.services.alliance_service import alliance_service


# ============================================================================
# OPTIMIZED: District stats computed in single query with aggregation
# ============================================================================

class DistrictViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/districts/ - List all districts with alliance performance
    GET /api/districts/{code}/ - Get single district
    
    OPTIMIZED: Uses single aggregated query instead of N+1 queries.
    """
    queryset = District.objects.all()
    serializer_class = DistrictWithStatsSerializer
    lookup_field = 'code'
    pagination_class = None  # Disable pagination for districts (only 14)
    
    def get_queryset(self):
        queryset = super().get_queryset().order_by('number')
        
        # OPTIMIZED: Single query to get all party stats for all districts
        all_stats = Result.objects.values(
            'ward__local_body__district__code',
            'party__code'
        ).annotate(
            seats=Count('id', filter=Q(is_winner=True)),
            votes=Sum('votes')
        )
        
        # Build district stats map in Python (fast)
        district_stats = defaultdict(lambda: {
            'LDF': {'seats': 0, 'votes': 0, 'seat_share': 0},
            'UDF': {'seats': 0, 'votes': 0, 'seat_share': 0},
            'NDA': {'seats': 0, 'votes': 0, 'seat_share': 0},
            'OTH': {'seats': 0, 'votes': 0, 'seat_share': 0}
        })
        
        for row in all_stats:
            d_code = row['ward__local_body__district__code']
            party = row['party__code']
            alliance = alliance_service.get_party_alliance(party)
            district_stats[d_code][alliance]['seats'] += row['seats']
            district_stats[d_code][alliance]['votes'] += row['votes'] or 0
        
        # Calculate seat shares
        for d_code, stats in district_stats.items():
            total_seats = sum(s['seats'] for s in stats.values())
            for alliance in stats:
                if total_seats > 0:
                    stats[alliance]['seat_share'] = round(
                        stats[alliance]['seats'] / total_seats * 100, 1
                    )
        
        # Attach stats to districts
        for district in queryset:
            district._stats = dict(district_stats[district.code])
        
        return queryset


# ============================================================================
# LIGHTWEIGHT: Districts list for sidebar (no stats computation)
# ============================================================================

class DistrictListView(APIView):
    """
    GET /api/districts-list/ - Get lightweight list of districts (name + code only)
    
    FAST: No stats computation, just returns district names and codes.
    Use this for sidebar/navigation instead of the full /api/districts/ endpoint.
    """
    def get(self, request):
        districts = District.objects.order_by('number').values('code', 'name', 'number')
        return Response(list(districts))


# ============================================================================
# OPTIMIZED: Local body stats computed in single query
# ============================================================================

class LocalBodyViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/districts/{district_code}/local-bodies/ - List local bodies for a district
    GET /api/local-bodies/{code}/ - Get single local body
    
    OPTIMIZED: Uses aggregated query for all LBs in one shot.
    """
    serializer_class = LocalBodyWithStatsSerializer
    lookup_field = 'code'
    pagination_class = None  # Disable pagination for local bodies list
    
    def get_queryset(self):
        district_code = self.kwargs.get('district_code')
        lb_type = self.request.query_params.get('type')
        
        queryset = LocalBody.objects.select_related('district')
        
        if district_code:
            queryset = queryset.filter(district__code=district_code)
        
        if lb_type:
            queryset = queryset.filter(lb_type=lb_type)
        
        queryset = queryset.order_by('name')
        
        # OPTIMIZED: Single query to get all party stats for all LBs
        lb_codes = list(queryset.values_list('code', flat=True))
        
        all_stats = Result.objects.filter(
            ward__local_body__code__in=lb_codes
        ).values(
            'ward__local_body__code',
            'party__code',
            'is_winner'
        ).annotate(
            total_votes=Sum('votes'),
            seat_count=Count('id', filter=Q(is_winner=True))
        )
        
        # Build LB stats map
        lb_stats = defaultdict(lambda: {
            'UDF': {'seats': 0, 'votes': 0},
            'LDF': {'seats': 0, 'votes': 0},
            'NDA': {'seats': 0, 'votes': 0},
            'OTH': {'seats': 0, 'votes': 0},
            'total_votes': 0
        })
        
        for row in all_stats:
            lb_code = row['ward__local_body__code']
            party = row['party__code']
            alliance = alliance_service.get_party_alliance(party)
            lb_stats[lb_code][alliance]['seats'] += row['seat_count']
            lb_stats[lb_code][alliance]['votes'] += row['total_votes'] or 0
            lb_stats[lb_code]['total_votes'] += row['total_votes'] or 0
        
        # Attach stats to local bodies
        for lb in queryset:
            stats = lb_stats[lb.code]
            total_votes = stats['total_votes']
            
            alliance_summary = {}
            max_seats = 0
            winning_alliance = None
            
            for alliance in ['UDF', 'LDF', 'NDA', 'OTH']:
                data = stats[alliance]
                vote_share = round(data['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
                alliance_summary[alliance] = {
                    'seats': data['seats'],
                    'vote_share': vote_share
                }
                if data['seats'] > max_seats:
                    max_seats = data['seats']
                    winning_alliance = alliance
            
            lb._alliance_summary = alliance_summary
            lb._winning_alliance = winning_alliance
            lb._total_votes = total_votes
        
        return queryset


class LocalBodyResultsView(APIView):
    """
    GET /api/local-bodies/{lb_code}/results/ - Get aggregated party results for a local body
    """
    def get(self, request, lb_code):
        attribute_ind = request.query_params.get('attribute_ind', 'true').lower() == 'true'
        
        lb = get_object_or_404(LocalBody, code=lb_code)
        results = Result.objects.filter(ward__local_body=lb).select_related('party', 'ward')
        
        # Group by ward for attribution
        wards = defaultdict(list)
        for result in results:
            wards[result.ward.code].append(result)
        
        party_totals = defaultdict(lambda: {'seats_won': 0, 'total_votes': 0})
        attributed_ind_seats = {'UDF': 0, 'LDF': 0, 'NDA': 0}
        attributed_ind_votes = {'UDF': 0, 'LDF': 0, 'NDA': 0}
        
        for ward_code, ward_results in wards.items():
            ward_total = sum(r.votes for r in ward_results)
            
            # Build candidate list
            candidates = [{
                'party_code': r.party.code,
                'votes': r.votes,
                'is_winner': r.is_winner
            } for r in ward_results]
            
            # Check attribution
            attributed = None
            if attribute_ind:
                attributed = alliance_service.attribute_independent(candidates, ward_total)
            
            for result in ward_results:
                party_totals[result.party.code]['total_votes'] += result.votes
                
                if result.is_winner:
                    if result.party.code == 'IND' and attributed:
                        attributed_ind_seats[attributed] += 1
                        attributed_ind_votes[attributed] += result.votes
                    else:
                        party_totals[result.party.code]['seats_won'] += 1
        
        # Build response
        response_data = []
        for party_code, data in party_totals.items():
            entry = {
                'party_code': party_code,
                'seats_won': data['seats_won'],
                'total_votes': data['total_votes'],
                'attributed_alliance': None
            }
            response_data.append(entry)
        
        # Add attribution info to IND
        ind_entry = next((r for r in response_data if r['party_code'] == 'IND'), None)
        if ind_entry:
            total_attributed = sum(attributed_ind_seats.values())
            ind_entry['seats_won'] += total_attributed
            ind_entry['attributed_to'] = {
                alliance: {'seats': seats, 'votes': attributed_ind_votes[alliance]}
                for alliance, seats in attributed_ind_seats.items() if seats > 0
            }
        
        response_data.sort(key=lambda x: x['seats_won'], reverse=True)
        return Response(response_data)


class LocalBodyWardsView(APIView):
    """
    GET /api/local-bodies/{lb_code}/wards/ - Get all wards with winners and NDA performance
    """
    def get(self, request, lb_code):
        attribute_ind = request.query_params.get('attribute_ind', 'true').lower() == 'true'
        
        lb = get_object_or_404(LocalBody, code=lb_code)
        results = Result.objects.filter(
            ward__local_body=lb
        ).select_related('party', 'ward').order_by('ward__number')
        
        # Group by ward
        wards_map = {}
        for result in results:
            w_code = result.ward.code
            if w_code not in wards_map:
                wards_map[w_code] = {
                    'ward_code': w_code,
                    'ward_number': result.ward.number,
                    'ward_name': result.ward.name or f"Ward {result.ward.number}",
                    'total_votes': 0,
                    'candidates': []
                }
            
            wards_map[w_code]['total_votes'] += result.votes
            wards_map[w_code]['candidates'].append({
                'name': result.candidate_name_en or result.candidate_name_ml,
                'party': result.party.code,
                'votes': result.votes,
                'is_winner': result.is_winner
            })
        
        # Process wards
        response_data = []
        for w_code, ward in wards_map.items():
            candidates = ward['candidates']
            total_votes = ward['total_votes']
            
            # Find winner and alliances present
            alliances_present = set()
            winner_cand = None
            
            for c in candidates:
                alliance = alliance_service.get_party_alliance(c['party'])
                if alliance in alliance_service.MAJOR_ALLIANCES:
                    alliances_present.add(alliance)
                if c['is_winner']:
                    winner_cand = c
            
            # Attribution logic
            effective_alliance = 'OTH'
            is_attributed = False
            
            if winner_cand:
                raw_alliance = alliance_service.get_party_alliance(winner_cand['party'])
                effective_alliance = raw_alliance
                
                if winner_cand['party'] == 'IND' and attribute_ind:
                    missing = alliance_service.MAJOR_ALLIANCES - alliances_present
                    if len(missing) == 1:
                        target = list(missing)[0]
                        share = winner_cand['votes'] / total_votes if total_votes > 0 else 0
                        if share > 0.10:
                            effective_alliance = target
                            is_attributed = True
            
            winner_info = None
            if winner_cand:
                vote_share = round(winner_cand['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
                winner_info = {
                    'name': winner_cand['name'],
                    'party': winner_cand['party'],
                    'votes': winner_cand['votes'],
                    'vote_share': vote_share,
                    'alliance': effective_alliance,
                    'is_attributed': is_attributed
                }
            
            # Find NDA candidate
            nda_cand = None
            if is_attributed and effective_alliance == 'NDA':
                nda_cand = winner_cand
            else:
                nda_candidates = [c for c in candidates 
                                 if alliance_service.get_party_alliance(c['party']) == 'NDA']
                if nda_candidates:
                    nda_cand = max(nda_candidates, key=lambda x: x['votes'])
            
            nda_info = None
            if nda_cand:
                vote_share = round(nda_cand['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
                nda_info = {
                    'name': nda_cand['name'],
                    'party': nda_cand['party'],
                    'votes': nda_cand['votes'],
                    'vote_share': vote_share,
                    'is_attributed': is_attributed and effective_alliance == 'NDA'
                }
            
            response_data.append({
                'ward_code': w_code,
                'ward_number': ward['ward_number'],
                'ward_name': ward['ward_name'],
                'total_votes': total_votes,
                'winner': winner_info,
                'nda': nda_info
            })
        
        return Response(response_data)


class WardResultsView(APIView):
    """
    GET /api/wards/{ward_code}/results/ - Get detailed results for a ward
    """
    def get(self, request, ward_code):
        results = Result.objects.filter(
            ward__code=ward_code
        ).select_related('party').order_by('rank')
        
        serializer = ResultSerializer(results, many=True)
        return Response(serializer.data)


class AllianceStatsView(APIView):
    """
    GET /api/analysis/alliance-stats/ - Get alliance-wise vote share
    """
    def get(self, request):
        district_code = request.query_params.get('district_code')
        
        results = Result.objects.select_related('party', 'ward__local_body__district')
        
        if district_code:
            results = results.filter(ward__local_body__district__code=district_code)
        
        stats = alliance_service.compute_alliance_stats_for_queryset(results)
        return Response(stats)


# Cache detailed stats for 2 minutes (most expensive query)
@method_decorator(cache_page(120), name='dispatch')
class DetailedStatsView(APIView):
    """
    GET /api/analysis/detailed-stats/ - Get detailed stats (Alliance Grid + Alliance Deep Dive)
    
    Query params:
    - district_code: Filter by district
    - tier: 'All', 'Rural', 'Urban'
    - alliance: 'LDF', 'UDF', 'NDA' (default: NDA for backwards compatibility)
    - attribute_ind: 'true'/'false'
    
    OPTIMIZED: Cached for 2 minutes.
    """
    def get(self, request):
        district_code = request.query_params.get('district_code')
        tier = request.query_params.get('tier', 'All')
        alliance = request.query_params.get('alliance', 'NDA').upper()
        attribute_ind = request.query_params.get('attribute_ind', 'true').lower() == 'true'
        
        # Validate alliance
        if alliance not in ('LDF', 'UDF', 'NDA'):
            alliance = 'NDA'
        
        results = Result.objects.select_related(
            'party', 'ward', 'ward__local_body', 'ward__local_body__district'
        )
        
        if district_code:
            results = results.filter(ward__local_body__district__code=district_code)
        
        if tier == 'Rural':
            results = results.filter(ward__local_body__lb_type='P')
        elif tier == 'Urban':
            results = results.filter(ward__local_body__lb_type__in=['M', 'C'])
        
        alliance_stats = alliance_service.compute_alliance_stats_for_queryset(
            results, attribute_ind=attribute_ind
        )
        # Use generic function for any alliance
        alliance_deep_dive = alliance_service.compute_alliance_deep_dive(
            results, alliance=alliance, attribute_ind=attribute_ind
        )
        
        return Response({
            'alliance_stats': alliance_stats,
            'alliance_deep_dive': alliance_deep_dive,
            'selected_alliance': alliance,
            # Keep nda_deep_dive for backwards compatibility
            'nda_deep_dive': alliance_deep_dive if alliance == 'NDA' else None
        })


class LocalBodyNDAStatsView(APIView):
    """
    GET /api/local-bodies/{lb_code}/nda-stats/ - Get alliance deep dive for a specific local body
    
    Query params:
    - alliance: 'LDF', 'UDF', 'NDA' (default: NDA for backwards compatibility)
    """
    def get(self, request, lb_code):
        alliance = request.query_params.get('alliance', 'NDA').upper()
        if alliance not in ('LDF', 'UDF', 'NDA'):
            alliance = 'NDA'
        
        lb = get_object_or_404(LocalBody, code=lb_code)
        results = Result.objects.filter(
            ward__local_body=lb
        ).select_related('party', 'ward')
        
        alliance_stats = alliance_service.compute_alliance_deep_dive(
            results, alliance=alliance
        )
        return Response({
            'selected_alliance': alliance,
            **alliance_stats
        })


# Cache statistics for 5 minutes (rarely changes)
@method_decorator(cache_page(300), name='dispatch')
class StatisticsView(APIView):
    """
    GET /api/statistics/ - Get overall statistics
    
    OPTIMIZED: Cached for 5 minutes.
    """
    def get(self, request):
        stats = {
            'total_districts': District.objects.count(),
            'total_local_bodies': LocalBody.objects.count(),
            'total_wards': Ward.objects.count(),
            'total_votes': Result.objects.aggregate(total=Sum('votes'))['total'] or 0,
            'party_summary': []
        }
        
        # Party-wise summary
        party_stats = Result.objects.values('party__code').annotate(
            seats_won=Count('id', filter=Q(is_winner=True)),
            total_votes=Sum('votes')
        ).order_by('-seats_won')
        
        for ps in party_stats:
            stats['party_summary'].append({
                'party_code': ps['party__code'],
                'seats_won': ps['seats_won'],
                'total_votes': ps['total_votes']
            })
        
        return Response(stats)


class SearchView(APIView):
    """
    GET /api/search/?q=query - Search local bodies
    """
    def get(self, request):
        query = request.query_params.get('q', '').lower()
        
        if len(query) < 2:
            return Response([])
        
        local_bodies = LocalBody.objects.filter(
            name__icontains=query
        ).select_related('district')[:10]
        
        results = []
        for lb in local_bodies:
            results.append({
                'id': lb.code,
                'name': lb.name,
                'type': 'local_body',
                'district_name': lb.district.name
            })
        
        return Response(results)
