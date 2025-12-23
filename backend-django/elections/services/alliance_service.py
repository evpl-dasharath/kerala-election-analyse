"""
Alliance Attribution Service
=============================
Centralized logic for alliance attribution and statistics computation.
Ported from flask_api_backend.py to ensure consistency.
"""
from typing import Dict, List, Optional, Set, Tuple
from collections import defaultdict
from django.db.models import Sum, Count, Q, F
from elections.models import Alliance, Party, Result, Ward, LocalBody


class AllianceAttributionService:
    """
    Handles alliance attribution for independent candidates
    and computes alliance-level statistics.
    """
    
    MAJOR_ALLIANCES = {'UDF', 'LDF', 'NDA'}
    
    def __init__(self):
        # Cache alliance lookup
        self._alliance_cache = None
    
    @property
    def alliance_lookup(self) -> Dict[str, str]:
        """Get party to alliance mapping"""
        if self._alliance_cache is None:
            self._alliance_cache = {}
            for party in Party.objects.select_related('alliance').all():
                alliance_code = party.alliance.code if party.alliance else 'OTH'
                self._alliance_cache[party.code] = alliance_code
        return self._alliance_cache
    
    def get_party_alliance(self, party_code: str) -> str:
        """Get alliance code for a party"""
        return self.alliance_lookup.get(party_code, 'OTH')
    
    def attribute_independent(
        self, 
        ward_candidates: List[Dict], 
        total_votes: int,
        threshold: float = 0.10
    ) -> Optional[str]:
        """
        Determine if IND winner should be attributed to a missing alliance.
        
        Rules:
        1. Exactly one major alliance must be missing from the ward
        2. Winner must be IND
        3. Winner must have more than threshold (10%) of votes
        
        Returns:
            Alliance code to attribute to, or None
        """
        # Find which alliances are present
        alliances_present: Set[str] = set()
        winner = None
        
        for candidate in ward_candidates:
            alliance = self.get_party_alliance(candidate['party_code'])
            if alliance in self.MAJOR_ALLIANCES:
                alliances_present.add(alliance)
            if candidate.get('is_winner'):
                winner = candidate
        
        # Check for attribution conditions
        if not winner or winner['party_code'] != 'IND':
            return None
        
        missing_alliances = self.MAJOR_ALLIANCES - alliances_present
        
        if len(missing_alliances) != 1:
            return None
        
        # Check vote share threshold
        if total_votes > 0:
            vote_share = winner.get('votes', 0) / total_votes
            if vote_share > threshold:
                return list(missing_alliances)[0]
        
        return None
    
    def compute_ward_alliance_stats(
        self, 
        ward_results: List[Result],
        attribute_ind: bool = True
    ) -> Tuple[Dict, Optional[Dict], Optional[str]]:
        """
        Compute alliance stats for a single ward.
        
        Returns:
            (alliance_votes, winner_info, attributed_alliance)
        """
        alliance_votes = defaultdict(int)
        candidates = []
        winner = None
        total_votes = 0
        
        for result in ward_results:
            alliance = self.get_party_alliance(result.party.code)
            alliance_votes[alliance] += result.votes
            total_votes += result.votes
            
            candidate_info = {
                'party_code': result.party.code,
                'votes': result.votes,
                'is_winner': result.is_winner,
                'candidate_name': result.candidate_name_en or result.candidate_name_ml
            }
            candidates.append(candidate_info)
            
            if result.is_winner:
                winner = candidate_info
        
        # Check for attribution
        attributed = None
        if attribute_ind and winner:
            attributed = self.attribute_independent(candidates, total_votes)
        
        winner_info = None
        if winner:
            raw_alliance = self.get_party_alliance(winner['party_code'])
            effective_alliance = attributed if attributed else raw_alliance
            winner_info = {
                'name': winner['candidate_name'],
                'party': winner['party_code'],
                'votes': winner['votes'],
                'alliance': effective_alliance,
                'is_attributed': attributed is not None
            }
        
        return dict(alliance_votes), winner_info, attributed
    
    def compute_alliance_stats_for_queryset(
        self, 
        results_qs,
        attribute_ind: bool = True
    ) -> Dict:
        """
        Compute alliance-level statistics from a results queryset.
        
        Returns dict with:
        - alliance_stats: {alliance: {seats, votes, vote_share}}
        """
        alliance_data = {
            'UDF': {'seats': 0, 'votes': 0},
            'LDF': {'seats': 0, 'votes': 0},
            'NDA': {'seats': 0, 'votes': 0},
            'OTH': {'seats': 0, 'votes': 0}
        }
        
        total_votes = 0
        
        # Group by ward for attribution
        wards_data = defaultdict(list)
        for result in results_qs.select_related('party', 'ward'):
            wards_data[result.ward.code].append(result)
        
        for ward_code, ward_results in wards_data.items():
            ward_total = sum(r.votes for r in ward_results)
            total_votes += ward_total
            
            # Build candidate list for attribution check
            candidates = [{
                'party_code': r.party.code,
                'votes': r.votes,
                'is_winner': r.is_winner
            } for r in ward_results]
            
            # Check attribution
            attributed = None
            if attribute_ind:
                attributed = self.attribute_independent(candidates, ward_total)
            
            for result in ward_results:
                alliance = self.get_party_alliance(result.party.code)
                
                # Handle attribution for winners
                effective_alliance = alliance
                if result.is_winner and result.party.code == 'IND' and attributed:
                    effective_alliance = attributed
                
                alliance_data[alliance]['votes'] += result.votes
                
                if result.is_winner:
                    alliance_data[effective_alliance]['seats'] += 1
        
        # Calculate vote shares
        result = []
        for alliance_code in ['LDF', 'UDF', 'NDA', 'OTH']:
            data = alliance_data[alliance_code]
            vote_share = round(data['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
            result.append({
                'alliance': alliance_code,
                'seats': data['seats'],
                'votes': data['votes'],
                'vote_share': vote_share
            })
        
        return result
    
    def compute_nda_deep_dive(
        self, 
        results_qs,
        attribute_ind: bool = True
    ) -> Dict:
        """
        Compute NDA deep dive metrics.
        
        Metrics include:
        - Seat position (1st, 2nd, 3rd)
        - Vote share tiers
        - Local body rankings
        - Competitor displacement
        """
        nda_stats = {
            'seats_won': 0,
            'seats_close_second': 0,  # Close 2nd (within 5% margin of 1st)
            'seats_second': 0,
            'seats_close_third': 0,   # Close 3rd (within 5% margin of 2nd)
            'seats_third': 0,
            'vote_share_50_plus': 0,
            'vote_share_30_49': 0,
            'vote_share_20_29': 0,
            'vote_share_10_19': 0,
            'bodies_number_one': 0,
            'bodies_second': 0,
            'bodies_major': 0,
            'bodies_minor': 0,
            'bodies_rep': 0,
            'bodies_no_rep': 0,
            'pushed_ldf_out': 0,
            'pushed_udf_out': 0,
            'three_way_fight': 0,
            'total_wards': 0
        }
        
        # Group by ward
        wards_data = defaultdict(list)
        for result in results_qs.select_related('party', 'ward', 'ward__local_body'):
            wards_data[result.ward.code].append(result)
        
        lb_nda_seats = defaultdict(int)
        lb_total_wards = defaultdict(int)
        lb_alliance_seats = defaultdict(lambda: defaultdict(int))
        
        for ward_code, ward_results in wards_data.items():
            nda_stats['total_wards'] += 1
            ward_total = sum(r.votes for r in ward_results)
            lb_code = ward_code[:6]
            lb_total_wards[lb_code] += 1
            
            # Compute alliance totals for this ward
            alliance_ward_votes = defaultdict(int)
            nda_votes = 0
            winner = None
            
            # Build candidate list for attribution
            candidates = [{
                'party_code': r.party.code,
                'votes': r.votes,
                'is_winner': r.is_winner
            } for r in ward_results]
            
            attributed = None
            if attribute_ind:
                attributed = self.attribute_independent(candidates, ward_total)
            
            for result in ward_results:
                alliance = self.get_party_alliance(result.party.code)
                alliance_ward_votes[alliance] += result.votes
                
                if alliance == 'NDA':
                    nda_votes += result.votes
                
                if result.is_winner:
                    winner = result
            
            # NDA vote share in this ward
            if ward_total > 0:
                nda_share = nda_votes / ward_total * 100
                if nda_share >= 50:
                    nda_stats['vote_share_50_plus'] += 1
                elif nda_share >= 30:
                    nda_stats['vote_share_30_49'] += 1
                elif nda_share >= 20:
                    nda_stats['vote_share_20_29'] += 1
                elif nda_share >= 10:
                    nda_stats['vote_share_10_19'] += 1
            
            # Determine NDA position
            sorted_alliances = sorted(
                alliance_ward_votes.items(), 
                key=lambda x: x[1], 
                reverse=True
            )
            
            nda_position = None
            for i, (alliance, votes) in enumerate(sorted_alliances):
                if alliance == 'NDA':
                    nda_position = i + 1
                    break
            
            # Check winner and attribution
            if winner:
                winner_alliance = self.get_party_alliance(winner.party.code)
                effective_winner = winner_alliance
                
                if winner.party.code == 'IND' and attributed:
                    effective_winner = attributed
                
                lb_alliance_seats[lb_code][effective_winner] += 1
                
                if effective_winner == 'NDA':
                    nda_stats['seats_won'] += 1
                    lb_nda_seats[lb_code] += 1
                elif nda_position == 2:
                    # Check if close 2nd (within 5% margin of winner)
                    winner_votes = sorted_alliances[0][1] if sorted_alliances else 0
                    nda_votes_pos = alliance_ward_votes.get('NDA', 0)
                    margin = (winner_votes - nda_votes_pos) / ward_total * 100 if ward_total > 0 else 100
                    if margin <= 5:
                        nda_stats['seats_close_second'] += 1
                    else:
                        nda_stats['seats_second'] += 1
                elif nda_position == 3:
                    # Check if close 3rd (gap to 1st <= 10% - meaning 3-way competitive race)
                    # This matches the original Flask logic
                    if len(sorted_alliances) >= 1:
                        first_votes = sorted_alliances[0][1]
                        nda_votes_pos = alliance_ward_votes.get('NDA', 0)
                        first_place_share = (first_votes / ward_total * 100) if ward_total > 0 else 0
                        nda_share = (nda_votes_pos / ward_total * 100) if ward_total > 0 else 0
                        gap_from_first = first_place_share - nda_share
                        if gap_from_first <= 10:
                            nda_stats['seats_close_third'] += 1
                        else:
                            nda_stats['seats_third'] += 1
                    else:
                        nda_stats['seats_third'] += 1
            
            # Check for competitor displacement
            if nda_position and nda_position <= 2 and len(sorted_alliances) >= 3:
                # NDA is in top 2
                third_alliance = sorted_alliances[2][0]
                third_votes = sorted_alliances[2][1]
                second_votes = sorted_alliances[1][1]
                
                # Gap analysis
                if ward_total > 0:
                    gap_to_second = (second_votes - third_votes) / ward_total * 100
                    
                    if gap_to_second > 10:  # Distant 3rd
                        if third_alliance == 'LDF':
                            nda_stats['pushed_ldf_out'] += 1
                        elif third_alliance == 'UDF':
                            nda_stats['pushed_udf_out'] += 1
                    else:  # Close fight
                        nda_stats['three_way_fight'] += 1
        
        # Compute local body metrics
        for lb_code, nda_seats in lb_nda_seats.items():
            total_wards = lb_total_wards[lb_code]
            alliance_seats = lb_alliance_seats[lb_code]
            
            # Rank alliances by seats
            sorted_lb_alliances = sorted(
                alliance_seats.items(),
                key=lambda x: x[1],
                reverse=True
            )
            
            nda_rank = None
            for i, (alliance, seats) in enumerate(sorted_lb_alliances):
                if alliance == 'NDA':
                    nda_rank = i + 1
                    break
            
            if nda_seats == 0:
                nda_stats['bodies_no_rep'] += 1
            elif nda_rank == 1:
                nda_stats['bodies_number_one'] += 1
            elif nda_rank == 2:
                nda_stats['bodies_second'] += 1
            else:
                # Check for major/minor/rep
                seat_share = nda_seats / total_wards * 100 if total_wards > 0 else 0
                
                if seat_share >= 20 or nda_seats >= 10:
                    nda_stats['bodies_major'] += 1
                elif seat_share >= 5 and nda_seats >= 2:
                    nda_stats['bodies_minor'] += 1
                else:
                    nda_stats['bodies_rep'] += 1
        
        # Count bodies with no NDA at all
        all_lbs = set(ward_code[:6] for ward_code in wards_data.keys())
        lbs_with_nda = set(lb_nda_seats.keys())
        lbs_without_nda = all_lbs - lbs_with_nda
        nda_stats['bodies_no_rep'] += len(lbs_without_nda)
        
        return nda_stats

    def compute_alliance_deep_dive(
        self, 
        results_qs,
        alliance: str = 'NDA',
        attribute_ind: bool = True
    ) -> Dict:
        """
        Compute deep dive metrics for ANY alliance (LDF, UDF, NDA).
        Uses generic logic that applies the same Close 2nd/Close 3rd rules.
        
        Args:
            results_qs: QuerySet of Result objects
            alliance: The alliance to analyze ('LDF', 'UDF', 'NDA')
            attribute_ind: Whether to apply independent attribution
        """
        # Use same generic logic for ALL alliances (LDF, UDF, NDA)
        # This ensures consistent data structure across all alliances
        
        # Generic alliance stats - dynamic based on target alliance
        # For displacement: track which specific alliances got pushed to 3rd
        other_alliances = [a for a in ['LDF', 'UDF', 'NDA'] if a != alliance]
        
        stats = {
            'seats_won': 0,
            'seats_close_second': 0,  # Close 2nd (within 5% margin of 1st)
            'seats_second': 0,
            'seats_close_third': 0,   # Close 3rd (gap from 1st <= 10%)
            'seats_third': 0,
            'vote_share_50_plus': 0,
            'vote_share_40_49': 0,
            'vote_share_30_39': 0,
            'vote_share_20_29': 0,
            'vote_share_10_19': 0,
            'vote_share_below_10': 0,
            'bodies_number_one': 0,
            'bodies_second': 0,
            'bodies_major': 0,
            'bodies_minor': 0,
            'bodies_rep': 0,
            'bodies_no_rep': 0,
            # Displacement metrics - which rival alliances got pushed to distant 3rd
            'pushed_ldf_out': 0,
            'pushed_udf_out': 0,
            'pushed_nda_out': 0,
            'three_way_fight': 0,
            'total_wards': 0
        }
        
        # Group by ward
        wards_data = defaultdict(list)
        for result in results_qs.select_related('party', 'ward', 'ward__local_body'):
            wards_data[result.ward.code].append(result)
        
        lb_alliance_seats = defaultdict(int)
        lb_total_wards = defaultdict(int)
        lb_all_alliance_seats = defaultdict(lambda: defaultdict(int))
        
        for ward_code, ward_results in wards_data.items():
            stats['total_wards'] += 1
            ward_total = sum(r.votes for r in ward_results)
            lb_code = ward_code[:6]
            lb_total_wards[lb_code] += 1
            
            # Compute alliance totals for this ward
            alliance_ward_votes = defaultdict(int)
            target_votes = 0
            winner = None
            
            # Build candidate list for attribution
            candidates = [{
                'party_code': r.party.code,
                'votes': r.votes,
                'is_winner': r.is_winner
            } for r in ward_results]
            
            attributed = None
            if attribute_ind:
                attributed = self.attribute_independent(candidates, ward_total)
            
            for result in ward_results:
                result_alliance = self.get_party_alliance(result.party.code)
                alliance_ward_votes[result_alliance] += result.votes
                
                if result_alliance == alliance:
                    target_votes += result.votes
                
                if result.is_winner:
                    winner = result
            
            # Target alliance vote share in this ward
            if ward_total > 0:
                target_share = target_votes / ward_total * 100
                if target_share >= 50:
                    stats['vote_share_50_plus'] += 1
                elif target_share >= 40:
                    stats['vote_share_40_49'] += 1
                elif target_share >= 30:
                    stats['vote_share_30_39'] += 1
                elif target_share >= 20:
                    stats['vote_share_20_29'] += 1
                elif target_share >= 10:
                    stats['vote_share_10_19'] += 1
                else:
                    stats['vote_share_below_10'] += 1
            
            # Determine target alliance position
            sorted_alliances = sorted(
                alliance_ward_votes.items(), 
                key=lambda x: x[1], 
                reverse=True
            )
            
            target_position = None
            for i, (a, votes) in enumerate(sorted_alliances):
                if a == alliance:
                    target_position = i + 1
                    break
            
            # Check winner and attribution
            if winner:
                winner_alliance = self.get_party_alliance(winner.party.code)
                effective_winner = winner_alliance
                
                if winner.party.code == 'IND' and attributed:
                    effective_winner = attributed
                
                lb_all_alliance_seats[lb_code][effective_winner] += 1
                
                if effective_winner == alliance:
                    stats['seats_won'] += 1
                    lb_alliance_seats[lb_code] += 1
                elif target_position == 2:
                    # Check if close 2nd (within 5% margin of winner)
                    winner_votes = sorted_alliances[0][1] if sorted_alliances else 0
                    target_votes_pos = alliance_ward_votes.get(alliance, 0)
                    margin = (winner_votes - target_votes_pos) / ward_total * 100 if ward_total > 0 else 100
                    if margin <= 5:
                        stats['seats_close_second'] += 1
                    else:
                        stats['seats_second'] += 1
                elif target_position == 3:
                    # Check if close 3rd (gap from 1st <= 10% - 3-way competitive)
                    if len(sorted_alliances) >= 1:
                        first_votes = sorted_alliances[0][1]
                        target_votes_pos = alliance_ward_votes.get(alliance, 0)
                        first_place_share = (first_votes / ward_total * 100) if ward_total > 0 else 0
                        target_share = (target_votes_pos / ward_total * 100) if ward_total > 0 else 0
                        gap_from_first = first_place_share - target_share
                        if gap_from_first <= 10:
                            stats['seats_close_third'] += 1
                        else:
                            stats['seats_third'] += 1
                    else:
                        stats['seats_third'] += 1
                
                # Check for competitor displacement (when target alliance is in top 2)
                if target_position and target_position <= 2 and len(sorted_alliances) >= 3:
                    third_alliance = sorted_alliances[2][0]
                    third_votes = sorted_alliances[2][1]
                    second_votes = sorted_alliances[1][1]
                    
                    # Gap analysis - is 3rd place distant?
                    if ward_total > 0:
                        gap_to_second = (second_votes - third_votes) / ward_total * 100
                        
                        if gap_to_second > 10:  # Distant 3rd
                            if third_alliance == 'LDF':
                                stats['pushed_ldf_out'] += 1
                            elif third_alliance == 'UDF':
                                stats['pushed_udf_out'] += 1
                            elif third_alliance == 'NDA':
                                stats['pushed_nda_out'] += 1
                
                # 3-way fight: count independently when all 3 major alliances are close
                # This is when the gap between 1st and 3rd is <= 10%
                if len(sorted_alliances) >= 3:
                    first_votes = sorted_alliances[0][1]
                    third_votes = sorted_alliances[2][1]
                    if ward_total > 0:
                        gap_first_to_third = (first_votes - third_votes) / ward_total * 100
                        if gap_first_to_third <= 10:
                            stats['three_way_fight'] += 1
        
        # Compute local body metrics
        for lb_code, alliance_seats in lb_alliance_seats.items():
            total_wards = lb_total_wards[lb_code]
            all_alliance_seats = lb_all_alliance_seats[lb_code]
            
            # Rank alliances by seats
            sorted_lb_alliances = sorted(
                all_alliance_seats.items(),
                key=lambda x: x[1],
                reverse=True
            )
            
            alliance_rank = None
            for i, (a, seats) in enumerate(sorted_lb_alliances):
                if a == alliance:
                    alliance_rank = i + 1
                    break
            
            if alliance_seats == 0:
                stats['bodies_no_rep'] += 1
            elif alliance_rank == 1:
                stats['bodies_number_one'] += 1
            elif alliance_rank == 2:
                stats['bodies_second'] += 1
            else:
                # Check for major/minor/rep
                seat_share = alliance_seats / total_wards * 100 if total_wards > 0 else 0
                
                if seat_share >= 20 or alliance_seats >= 10:
                    stats['bodies_major'] += 1
                elif seat_share >= 5 and alliance_seats >= 2:
                    stats['bodies_minor'] += 1
                else:
                    stats['bodies_rep'] += 1
        
        # Count bodies with no representation
        all_lbs = set(ward_code[:6] for ward_code in wards_data.keys())
        lbs_with_alliance = set(lb_alliance_seats.keys())
        lbs_without_alliance = all_lbs - lbs_with_alliance
        stats['bodies_no_rep'] += len(lbs_without_alliance)
        
        return stats


# Singleton instance
alliance_service = AllianceAttributionService()
