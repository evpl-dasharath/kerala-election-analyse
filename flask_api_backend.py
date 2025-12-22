from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import pandas as pd
from typing import Dict, List

app = Flask(__name__)
CORS(app)

DB_PATH = "kerala_elections_2025.db"

# Alliance party mappings
ALLIANCES = {
    'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
    'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
    'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
}

def get_party_alliance(party_code):
    for alliance_name, parties in ALLIANCES.items():
        if party_code in parties:
            return alliance_name
    return 'OTH'

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/districts', methods=['GET'])
def get_districts():
    """Get all districts with dynamic alliance performance"""
    conn = get_db_connection()
    districts = conn.execute('SELECT * FROM districts ORDER BY district_number').fetchall()
    
    # Fetch district-wise party performance
    # Group by District and Party
    # Note: Using substr for lb_code linkage
    query = '''
        SELECT 
            lb.district_code,
            r.party_code,
            COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats,
            SUM(r.votes) as votes
        FROM results r
        JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
        GROUP BY lb.district_code, r.party_code
    '''
    raw_stats = conn.execute(query).fetchall()
    conn.close()
    
    # Process Stats in Python
    # district_code -> { alliance: {seats, votes} }
    d_map = {}
    
    for row in raw_stats:
        d_code = row['district_code']
        party = row['party_code']
        seats = row['seats']
        votes = row['votes']
        
        if d_code not in d_map:
            d_map[d_code] = {
                'LDF': {'seats': 0, 'votes': 0},
                'UDF': {'seats': 0, 'votes': 0},
                'NDA': {'seats': 0, 'votes': 0},
                'OTH': {'seats': 0, 'votes': 0}
            }
            
        alliance = get_party_alliance(party)
        if alliance not in d_map[d_code]:
            alliance = 'OTH'
            
        d_map[d_code][alliance]['seats'] += seats
        d_map[d_code][alliance]['votes'] += votes

    # Merge into response
    result = []
    for d in districts:
        d_dict = dict(d)
        d_code = d_dict['district_code']
        
        stats = d_map.get(d_code, {
            'LDF': {'seats': 0, 'votes': 0},
            'UDF': {'seats': 0, 'votes': 0},
            'NDA': {'seats': 0, 'votes': 0},
            'OTH': {'seats': 0, 'votes': 0}
        })
        
        # Calculate percentages for UI bars (based on SEATS or VOTES? Usually Seats for dominance)
        total_seats = sum(a['seats'] for a in stats.values())
        
        for k in stats:
            stats[k]['seat_share'] = (stats[k]['seats'] / total_seats * 100) if total_seats > 0 else 0
            
        d_dict['stats'] = stats
        result.append(d_dict)

    return jsonify(result)

@app.route('/api/districts/<district_code>/local-bodies', methods=['GET'])
def get_local_bodies(district_code):
    """Get local bodies for a district with alliance summaries"""
    lb_type = request.args.get('type', None)  # P, M, C
    
    # Alliance party mappings
    ALLIANCES = {
        'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
        'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
        'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    }
    
    conn = get_db_connection()
    query = 'SELECT * FROM local_bodies WHERE district_code = ?'
    params = [district_code]
    
    if lb_type:
        query += ' AND lb_type = ?'
        params.append(lb_type)
    
    query += ' ORDER BY lb_name'
    
    local_bodies = conn.execute(query, params).fetchall()
    
    result = []
    for lb in local_bodies:
        lb_dict = dict(lb)
        lb_code = lb_dict['lb_code']
        
        # Get party-wise results for this local body
        party_results = conn.execute('''
            SELECT 
                party_code,
                COUNT(CASE WHEN is_winner = 1 THEN 1 END) as seats_won,
                SUM(votes) as total_votes
            FROM results
            WHERE substr(ward_code, 1, 6) = ?
            GROUP BY party_code
        ''', [lb_code]).fetchall()
        
        # Compute alliance summaries
        alliance_data = {'UDF': {'seats': 0, 'votes': 0}, 'LDF': {'seats': 0, 'votes': 0}, 'NDA': {'seats': 0, 'votes': 0}, 'OTH': {'seats': 0, 'votes': 0}}
        total_votes = 0
        total_seats = 0
        
        for pr in party_results:
            party = pr['party_code']
            seats = pr['seats_won'] or 0
            votes = pr['total_votes'] or 0
            total_votes += votes
            total_seats += seats
            
            # Find alliance
            alliance = 'OTH'
            for a_name, a_parties in ALLIANCES.items():
                if party in a_parties:
                    alliance = a_name
                    break
            
            alliance_data[alliance]['seats'] += seats
            alliance_data[alliance]['votes'] += votes
        
        # Find winning alliance
        winning_alliance = max(alliance_data.items(), key=lambda x: x[1]['seats'])[0] if total_seats > 0 else None
        
        lb_dict['alliance_summary'] = {
            'UDF': {'seats': alliance_data['UDF']['seats'], 'vote_share': round(alliance_data['UDF']['votes'] / total_votes * 100, 1) if total_votes > 0 else 0},
            'LDF': {'seats': alliance_data['LDF']['seats'], 'vote_share': round(alliance_data['LDF']['votes'] / total_votes * 100, 1) if total_votes > 0 else 0},
            'NDA': {'seats': alliance_data['NDA']['seats'], 'vote_share': round(alliance_data['NDA']['votes'] / total_votes * 100, 1) if total_votes > 0 else 0},
            'OTH': {'seats': alliance_data['OTH']['seats'], 'vote_share': round(alliance_data['OTH']['votes'] / total_votes * 100, 1) if total_votes > 0 else 0}
        }
        lb_dict['winning_alliance'] = winning_alliance
        lb_dict['total_votes'] = total_votes
        
        result.append(lb_dict)
    
    conn.close()
    return jsonify(result)

@app.route('/api/districts/<district_code>/acs', methods=['GET'])
def get_district_acs(district_code):
    """Get Assembly Constituencies in a district with alliance vote shares - winner by vote share"""
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    conn = get_db_connection()
    
    # Get ACs in this district
    acs = conn.execute('''
        SELECT ac.ac_code, ac.ac_number, ac.ac_name, ac.district,
               COUNT(DISTINCT alb.lb_code) as local_body_count
        FROM assembly_constituencies ac
        LEFT JOIN ac_local_body_mapping alb ON ac.ac_code = alb.ac_code
        WHERE LOWER(ac.district) = LOWER((SELECT district_name FROM districts WHERE district_code = ?))
        GROUP BY ac.ac_code
        ORDER BY ac.ac_number
    ''', [district_code]).fetchall()
    
    result = []
    for ac in acs:
        ac_dict = dict(ac)
        ac_code = ac_dict['ac_code']
        
        # Get ward-level results for this AC
        ward_results = conn.execute('''
            SELECT r.ward_code, r.party_code, r.votes, r.is_winner
            FROM ward_ac_mapping wam
            JOIN results r ON wam.ward_code = r.ward_code
            WHERE wam.ac_code = ?
        ''', [ac_code]).fetchall()
        
        # Group by ward for IND attribution
        wards = {}
        for row in ward_results:
            ward_code = row['ward_code']
            if ward_code not in wards:
                wards[ward_code] = []
            wards[ward_code].append(dict(row))
        
        # Track votes - IND separate from OTH parties
        alliance_votes = {'LDF': 0, 'UDF': 0, 'NDA': 0}
        alliance_seats = {'LDF': 0, 'UDF': 0, 'NDA': 0, 'OTH': 0}
        oth_party_votes = {}  # Per-party votes for OTH
        ind_votes = 0
        total_votes = 0
        total_wards = 0
        
        for ward_code, candidates in wards.items():
            total_wards += 1
            ward_total = sum(c['votes'] or 0 for c in candidates)
            total_votes += ward_total
            
            # Check for IND attribution
            alliances_present = set()
            winner = None
            for c in candidates:
                alliance = get_party_alliance(c['party_code'])
                if alliance in {'UDF', 'LDF', 'NDA'}:
                    alliances_present.add(alliance)
                if c['is_winner']:
                    winner = c
            
            missing = {'UDF', 'LDF', 'NDA'} - alliances_present
            ward_ind_attr = None
            if attribute_ind and len(missing) == 1:
                if winner and winner['party_code'] == 'IND':
                    if ward_total > 0 and (winner['votes'] or 0) / ward_total > 0.10:
                        ward_ind_attr = list(missing)[0]
            
            for c in candidates:
                party = c['party_code']
                votes = c['votes'] or 0
                alliance = get_party_alliance(party)
                
                if alliance in {'LDF', 'UDF', 'NDA'}:
                    alliance_votes[alliance] += votes
                    if c['is_winner']:
                        alliance_seats[alliance] += 1
                elif party == 'IND':
                    ind_votes += votes
                    if ward_ind_attr and c['is_winner']:
                        alliance_votes[ward_ind_attr] += votes
                        alliance_seats[ward_ind_attr] += 1
                    elif c['is_winner']:
                        alliance_seats['OTH'] += 1
                else:
                    # OTH party
                    if party not in oth_party_votes:
                        oth_party_votes[party] = 0
                    oth_party_votes[party] += votes
                    if c['is_winner']:
                        alliance_seats['OTH'] += 1
        
        # Calculate vote shares for display
        oth_total_votes = sum(oth_party_votes.values())
        alliance_summary = {}
        for a_name in ['LDF', 'UDF', 'NDA']:
            alliance_summary[a_name] = {
                'seats': alliance_seats[a_name],
                'votes': alliance_votes[a_name],
                'vote_share': round(alliance_votes[a_name] / total_votes * 100, 1) if total_votes > 0 else 0
            }
        # OTH includes small parties (not IND)
        alliance_summary['OTH'] = {
            'seats': alliance_seats['OTH'],
            'votes': oth_total_votes,
            'vote_share': round(oth_total_votes / total_votes * 100, 1) if total_votes > 0 else 0
        }
        
        # Determine winner by VOTE SHARE (not seats)
        # LDF/UDF/NDA compete with their totals, OTH parties compete individually
        candidates_for_win = [
            ('LDF', alliance_votes['LDF']),
            ('UDF', alliance_votes['UDF']),
            ('NDA', alliance_votes['NDA']),
        ]
        for party, votes in oth_party_votes.items():
            candidates_for_win.append(('OTH', votes))
        
        candidates_for_win.sort(key=lambda x: -x[1])
        winning_alliance = candidates_for_win[0][0] if candidates_for_win and candidates_for_win[0][1] > 0 else None
        
        ac_dict['total_wards'] = total_wards
        ac_dict['total_votes'] = total_votes
        ac_dict['alliances'] = alliance_summary
        ac_dict['winning_alliance'] = winning_alliance
        
        result.append(ac_dict)
    
    conn.close()
    return jsonify(result)


@app.route('/api/ac-stats', methods=['GET'])
def get_ac_stats():
    """Get statewide AC-level statistics - alliance wins by vote share, IND separate from OTH"""
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    
    conn = get_db_connection()
    
    # Get all ACs
    acs = conn.execute('''
        SELECT ac.ac_code, ac.ac_number, ac.ac_name, ac.district
        FROM assembly_constituencies ac
        ORDER BY ac.ac_number
    ''').fetchall()
    
    # Track wins by vote share (LDF/UDF/NDA can win, OTH party can win, IND cannot win as a bloc)
    alliance_wins = {'LDF': 0, 'UDF': 0, 'NDA': 0, 'OTH': 0}
    nda_performance = {
        'won': 0,
        'second_place': 0,
        'close_third': 0,
        'vote_share_30_plus': 0,
        'vote_share_25_plus': 0
    }
    
    for ac in acs:
        ac_code = ac['ac_code']
        
        # Get ALL ward-level results for this AC
        ward_results = conn.execute('''
            SELECT r.ward_code, r.party_code, r.votes, r.is_winner
            FROM ward_ac_mapping wam
            JOIN results r ON wam.ward_code = r.ward_code
            WHERE wam.ac_code = ?
        ''', [ac_code]).fetchall()
        
        # Group by ward for IND attribution
        wards = {}
        for row in ward_results:
            ward_code = row['ward_code']
            if ward_code not in wards:
                wards[ward_code] = []
            wards[ward_code].append(dict(row))
        
        # Track votes by category:
        # - LDF/UDF/NDA: alliance total votes
        # - OTH_parties: per-party votes (small parties, not IND)
        # - IND: total IND votes (shown but can't win)
        alliance_votes = {'LDF': 0, 'UDF': 0, 'NDA': 0}
        oth_party_votes = {}  # {party_code: votes}
        ind_votes = 0
        total_votes = 0
        
        for ward_code, candidates in wards.items():
            ward_total_votes = sum(c['votes'] or 0 for c in candidates)
            total_votes += ward_total_votes
            
            # Check for IND attribution
            alliances_present = set()
            winner = None
            for c in candidates:
                party = c['party_code']
                alliance = get_party_alliance(party)
                if alliance in {'UDF', 'LDF', 'NDA'}:
                    alliances_present.add(alliance)
                if c['is_winner']:
                    winner = c
            
            major_alliances = {'UDF', 'LDF', 'NDA'}
            missing_alliances = major_alliances - alliances_present
            
            ward_ind_attribution = None
            if attribute_ind and len(missing_alliances) == 1:
                missing_alliance = list(missing_alliances)[0]
                if winner and winner['party_code'] == 'IND':
                    if ward_total_votes > 0 and (winner['votes'] or 0) / ward_total_votes > 0.10:
                        ward_ind_attribution = missing_alliance
            
            # Aggregate votes
            for c in candidates:
                party = c['party_code']
                votes = c['votes'] or 0
                alliance = get_party_alliance(party)
                
                if alliance in {'LDF', 'UDF', 'NDA'}:
                    alliance_votes[alliance] += votes
                elif party == 'IND':
                    # IND votes tracked separately - can't be totaled for winning
                    ind_votes += votes
                    # But if attributed, also add to that alliance
                    if ward_ind_attribution and c['is_winner']:
                        alliance_votes[ward_ind_attribution] += votes
                else:
                    # Small OTH party - track per-party
                    if party not in oth_party_votes:
                        oth_party_votes[party] = 0
                    oth_party_votes[party] += votes
        
        if total_votes == 0:
            continue
        
        # Determine winner by VOTE SHARE (First Past the Post)
        # Candidates for winning: LDF, UDF, NDA, or any single OTH party
        candidates_for_win = []
        
        # Add major alliances
        for alliance in ['LDF', 'UDF', 'NDA']:
            candidates_for_win.append((alliance, alliance_votes[alliance]))
        
        # Add OTH parties (each can win individually)
        for party, votes in oth_party_votes.items():
            candidates_for_win.append(('OTH', votes))  # Track as OTH category
        
        # NOTE: IND votes are NOT added as a candidate for winning
        
        # Sort by votes to find winner
        candidates_for_win.sort(key=lambda x: -x[1])
        
        if candidates_for_win and candidates_for_win[0][1] > 0:
            winning_alliance = candidates_for_win[0][0]
            alliance_wins[winning_alliance] += 1
        
        # NDA Performance (using vote share)
        nda_vote_share = (alliance_votes['NDA'] / total_votes * 100) if total_votes > 0 else 0
        
        # Find NDA's rank among major alliances + OTH parties
        nda_rank = next((i+1 for i, (name, votes) in enumerate(candidates_for_win) if name == 'NDA'), 4)
        
        if nda_rank == 1:
            nda_performance['won'] += 1
        elif nda_rank == 2:
            nda_performance['second_place'] += 1
        elif nda_rank == 3:
            # Close 3rd: within 5% of winner
            winner_share = (candidates_for_win[0][1] / total_votes * 100) if total_votes > 0 else 0
            if winner_share - nda_vote_share <= 5:
                nda_performance['close_third'] += 1
        
        # Vote share tiers
        if nda_vote_share >= 30:
            nda_performance['vote_share_30_plus'] += 1
        if nda_vote_share >= 25:
            nda_performance['vote_share_25_plus'] += 1
    
    conn.close()
    return jsonify({
        'alliance_wins': alliance_wins,
        'nda_performance': nda_performance,
        'total_acs': len(acs)
    })




@app.route('/api/local-bodies/<lb_code>/results', methods=['GET'])
def get_local_body_results(lb_code):
    """Get aggregated results for a local body with independent attribution"""
    
    # Toggle for independent attribution logic
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    
    # Alliance party mappings
    ALLIANCES = {
        'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
        'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
        'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    }
    
    def get_party_alliance(party_code):
        for alliance_name, parties in ALLIANCES.items():
            if party_code in parties:
                return alliance_name
        return 'OTH'
    
    conn = get_db_connection()
    
    # Get all ward results for this local body
    ward_results = conn.execute('''
        SELECT ward_code, party_code, votes, is_winner
        FROM results
        WHERE substr(ward_code, 1, 6) = ?
    ''', [lb_code]).fetchall()
    
    # Group results by ward
    wards = {}
    for row in ward_results:
        ward_code = row['ward_code']
        if ward_code not in wards:
            wards[ward_code] = []
        wards[ward_code].append(dict(row))
    
    conn.close()
    
    # Process each ward - track party results and attributed independents separately
    party_totals = {}  # {party_code: {seats_won: 0, total_votes: 0}}
    attributed_ind_seats = {'UDF': 0, 'LDF': 0, 'NDA': 0}  # Attributed IND seats per alliance
    attributed_ind_votes = {'UDF': 0, 'LDF': 0, 'NDA': 0}  # Attributed IND votes per alliance
    
    for ward_code, candidates in wards.items():
        # Calculate ward total votes
        ward_total_votes = sum(c['votes'] or 0 for c in candidates)
        
        # Check which alliances have candidates in this ward
        alliances_present = set()
        independents = []
        winner = None
        
        for c in candidates:
            party = c['party_code']
            alliance = get_party_alliance(party)
            if alliance != 'OTH':
                alliances_present.add(alliance)
            if party == 'IND':
                independents.append(c)
            if c['is_winner']:
                winner = c
        
        # Check for missing major alliances
        major_alliances = {'UDF', 'LDF', 'NDA'}
        missing_alliances = major_alliances - alliances_present
        
        # Determine if this ward's IND winner should be attributed
        ward_ind_attribution = None
        if attribute_ind and len(missing_alliances) == 1:
            missing_alliance = list(missing_alliances)[0]
            # Check if winner is IND with significant votes (>10%)
            if winner and winner['party_code'] == 'IND':
                if ward_total_votes > 0 and (winner['votes'] or 0) / ward_total_votes > 0.10:
                    ward_ind_attribution = missing_alliance
        
        # Aggregate results for this ward
        for c in candidates:
            party = c['party_code']
            votes = c['votes'] or 0
            is_winner = c['is_winner']
            
            # Initialize party entry
            if party not in party_totals:
                party_totals[party] = {'seats_won': 0, 'total_votes': 0}
            
            party_totals[party]['total_votes'] += votes
            
            # Handle winning candidates
            if is_winner:
                if party == 'IND' and ward_ind_attribution:
                    # This IND winner is attributed to an alliance
                    attributed_ind_seats[ward_ind_attribution] += 1
                    attributed_ind_votes[ward_ind_attribution] += votes
                else:
                    party_totals[party]['seats_won'] += 1
    
    # Convert to list format
    results = []
    for party_code, data in party_totals.items():
        result_entry = {
            'party_code': party_code,
            'seats_won': data['seats_won'],
            'total_votes': data['total_votes'],
            'attributed_alliance': None
        }
        results.append(result_entry)
    
    # Add attributed IND info to the results
    # Find or create IND entry and add attribution breakdown
    ind_entry = next((r for r in results if r['party_code'] == 'IND'), None)
    if ind_entry:
        # Add total attributed seats to seats_won so it reflects ALL IND wins (attributed + non-attributed)
        total_attributed_seats = sum(attributed_ind_seats.values())
        ind_entry['seats_won'] += total_attributed_seats
        
        # Add attributed seats info
        ind_entry['attributed_to'] = {
            alliance: {'seats': seats, 'votes': attributed_ind_votes[alliance]}
            for alliance, seats in attributed_ind_seats.items() if seats > 0
        }
    
    # Sort by seats won
    results.sort(key=lambda x: x['seats_won'], reverse=True)
    
    return jsonify(results)

@app.route('/api/wards/<ward_code>/results', methods=['GET'])
def get_ward_results(ward_code):
    """Get detailed results for a ward"""
    conn = get_db_connection()
    results = conn.execute('''
        SELECT * FROM results 
        WHERE ward_code = ?
        ORDER BY rank
    ''', [ward_code]).fetchall()
    conn.close()
    return jsonify([dict(row) for row in results])

@app.route('/api/local-bodies/<lb_code>/wards', methods=['GET'])
def get_local_body_wards(lb_code):
    """Get all wards with their winners and NDA performance for a local body"""
    
    # Toggle for independent attribution logic
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    
    conn = get_db_connection()
    
    # Fetch ALL results for this local body with Ward Names
    query = '''
        SELECT 
            r.ward_code,
            w.ward_name,
            CAST(SUBSTR(r.ward_code, 7) AS INTEGER) as ward_number,
            r.party_code,
            r.candidate_name_english as candidate_name,
            r.votes,
            r.is_winner
        FROM results r
        LEFT JOIN wards w ON r.ward_code = w.ward_code
        WHERE substr(r.ward_code, 1, 6) = ?
        ORDER BY ward_number
    '''
    rows = conn.execute(query, [lb_code]).fetchall()
    conn.close()

    # Process in Python to group by Ward and Apply Attribution
    wards_map = {}
    
    # First Pass: Group by Ward
    for row in rows:
        w_code = row['ward_code']
        if w_code not in wards_map:
            wards_map[w_code] = {
                'ward_code': w_code,
                'ward_number': row['ward_number'],
                'ward_name': row['ward_name'] or f"Ward {row['ward_number']}", # Fallback
                'total_votes': 0,
                'candidates': [],
                'winner': None,
                'nda': None
            }
        
        ward = wards_map[w_code]
        votes = row['votes'] or 0
        ward['total_votes'] += votes
        
        candidate = {
            'name': row['candidate_name'],
            'party': row['party_code'],
            'votes': votes,
            'is_winner': row['is_winner']
        }
        ward['candidates'].append(candidate)

    # Second Pass: Determine Winners, Attribution, and NDA Performance
    result = []
    
    for w_code, ward in wards_map.items():
        candidates = ward['candidates']
        total_votes = ward['total_votes']
        
        # Identify Winner and Alliances Present
        winner_cand = None
        alliances_present = set()
        
        for c in candidates:
            # Check Alliance
            alliance = get_party_alliance(c['party'])
            if alliance != 'OTH':
                alliances_present.add(alliance)
            
            if c['is_winner']:
                winner_cand = c
        
        # Attribution Logic
        effective_winner_alliance = 'OTH'
        is_attributed = False
        
        if winner_cand:
            raw_alliance = get_party_alliance(winner_cand['party'])
            effective_winner_alliance = raw_alliance
            
            if winner_cand['party'] == 'IND' and attribute_ind:
                # Check for attribution: Exactly one major alliance missing
                major_alliances = {'UDF', 'LDF', 'NDA'}
                missing = major_alliances - alliances_present
                
                if len(missing) == 1:
                    target_alliance = list(missing)[0]
                    # Validate significance (>10% vote share)
                    share = (winner_cand['votes'] / total_votes) if total_votes > 0 else 0
                    if share > 0.10:
                        effective_winner_alliance = target_alliance
                        is_attributed = True

            ward['winner'] = {
                'name': winner_cand['name'],
                'party': winner_cand['party'],
                'votes': winner_cand['votes'],
                'alliance': effective_winner_alliance,
                'is_attributed': is_attributed
            }
        
        # Identify NDA Candidate (or Attributed Winner)
        nda_cand = None
        
        # If winner is attributed to NDA, they ARE the NDA candidate for display purposes (conceptually)
        # But user wants "NDA Candidate" on right. 
        # If Attribution happened, the IND winner IS the NDA rep.
        
        if is_attributed and effective_winner_alliance == 'NDA':
            nda_cand = winner_cand
        else:
            # Find actual NDA candidate
            # If multiple, take max votes
            nda_candidates = [c for c in candidates if get_party_alliance(c['party']) == 'NDA']
            if nda_candidates:
                nda_cand = max(nda_candidates, key=lambda x: x['votes'])
        
        if nda_cand:
             ward['nda'] = {
                'name': nda_cand['name'],
                'party': nda_cand['party'],
                'votes': nda_cand['votes'],
                'is_attributed': (is_attributed and effective_winner_alliance == 'NDA' and nda_cand == winner_cand)
            }

        # Calculate Shares
        if ward['winner']:
             ward['winner']['vote_share'] = round((ward['winner']['votes'] / total_votes * 100), 1) if total_votes > 0 else 0
        if ward['nda']:
             ward['nda']['vote_share'] = round((ward['nda']['votes'] / total_votes * 100), 1) if total_votes > 0 else 0
             
        # Cleanup intermediate data
        del ward['candidates']
        result.append(ward)

    return jsonify(list(result))

@app.route('/api/analysis/alliance-stats', methods=['GET'])
def get_alliance_stats():
    """Get alliance-wise vote share (overall or by district)"""
    district_code = request.args.get('district_code', None)
    
    # Alliance party mappings
    ALLIANCES = {
        'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
        'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
        'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    }
    
    conn = get_db_connection()
    
    # Build query based on district filter
    if district_code:
        results = conn.execute('''
            SELECT r.party_code, SUM(r.votes) as total_votes, COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats_won
            FROM results r
            LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
            WHERE lb.district_code = ?
            GROUP BY r.party_code
        ''', [district_code]).fetchall()
    else:
        results = conn.execute('''
            SELECT party_code, SUM(votes) as total_votes, COUNT(CASE WHEN is_winner = 1 THEN 1 END) as seats_won
            FROM results
            GROUP BY party_code
        ''').fetchall()
    
    conn.close()
    
    # Aggregate by alliance
    alliance_data = {'UDF': {'seats': 0, 'votes': 0}, 'LDF': {'seats': 0, 'votes': 0}, 'NDA': {'seats': 0, 'votes': 0}, 'OTH': {'seats': 0, 'votes': 0}}
    total_votes = 0
    
    for row in results:
        party = row['party_code']
        votes = row['total_votes'] or 0
        seats = row['seats_won'] or 0
        total_votes += votes
        
        # Find alliance
        alliance = 'OTH'
        for a_name, a_parties in ALLIANCES.items():
            if party in a_parties:
                alliance = a_name
                break
        
        alliance_data[alliance]['seats'] += seats
        alliance_data[alliance]['votes'] += votes
    
    # Calculate vote shares
    result = []
    for alliance_name in ['LDF', 'UDF', 'NDA', 'OTH']:
        data = alliance_data[alliance_name]
        vote_share = round(data['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
        result.append({
            'alliance': alliance_name,
            'seats': data['seats'],
            'votes': data['votes'],
            'vote_share': vote_share
        })
    
    return jsonify(result)

@app.route('/api/analysis/party-performance', methods=['GET'])
def get_party_performance():
    """Get overall party performance across Kerala"""
    conn = get_db_connection()
    
    performance = conn.execute('''
        SELECT 
            r.party_code,
            COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats_won,
            SUM(r.votes) as total_votes,
            COUNT(DISTINCT r.ward_code) as wards_contested,
            d.district_name
        FROM results r
        LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
        LEFT JOIN districts d ON lb.district_code = d.district_code
        GROUP BY r.party_code, d.district_name
        ORDER BY d.district_name, seats_won DESC
    ''').fetchall()
    
    conn.close()
    return jsonify([dict(row) for row in performance])

@app.route('/api/analysis/district-summary/<district_code>', methods=['GET'])
def get_district_summary(district_code):
    """Get summary for a district"""
    conn = get_db_connection()
    
    summary = conn.execute('''
        SELECT 
            r.party_code,
            COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats_won,
            SUM(r.votes) as total_votes,
            lb.lb_type,
            COUNT(DISTINCT lb.lb_code) as local_bodies_won_in
        FROM results r
        LEFT JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
        WHERE lb.district_code = ?
        GROUP BY r.party_code, lb.lb_type
        ORDER BY seats_won DESC
    ''', [district_code]).fetchall()
    
    conn.close()
    return jsonify([dict(row) for row in summary])

@app.route('/api/search', methods=['GET'])
def search():
    """Search for local bodies or wards"""
    query = request.args.get('q', '').lower()
    
    if len(query) < 2:
        return jsonify([])
    
    conn = get_db_connection()
    
    # Search in local bodies
    results = conn.execute('''
        SELECT 
            lb.lb_code as id,
            lb.lb_name as name,
            'local_body' as type,
            d.district_name
        FROM local_bodies lb
        LEFT JOIN districts d ON lb.district_code = d.district_code
        WHERE LOWER(lb.lb_name) LIKE ?
        LIMIT 10
    ''', [f'%{query}%']).fetchall()
    
    conn.close()
    return jsonify([dict(row) for row in results])

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get overall statistics"""
    conn = get_db_connection()
    
    stats = {
        'total_districts': conn.execute('SELECT COUNT(*) FROM districts').fetchone()[0],
        'total_local_bodies': conn.execute('SELECT COUNT(*) FROM local_bodies').fetchone()[0],
        'total_wards': conn.execute('SELECT COUNT(DISTINCT ward_code) FROM results').fetchone()[0],
        'total_votes': conn.execute('SELECT SUM(votes) FROM results').fetchone()[0],
        'party_summary': []
    }
    
    # Get party-wise summary
    party_stats = conn.execute('''
        SELECT 
            party_code,
            COUNT(CASE WHEN is_winner = 1 THEN 1 END) as seats_won,
            SUM(votes) as total_votes
        FROM results
        GROUP BY party_code
        ORDER BY seats_won DESC
    ''').fetchall()
    
    stats['party_summary'] = [dict(row) for row in party_stats]
    
    conn.close()
    return jsonify(stats)

@app.route('/api/analysis/detailed-stats', methods=['GET'])
def get_detailed_stats():
    """
    Get detailed statistics for complex KPIs (Alliance Grid + NDA Deep Dive)
    Supports filtering by district and tier (Rural/Urban)
    """
    district_code = request.args.get('district_code', None)
    tier = request.args.get('tier', 'All')  # 'Rural', 'Urban', 'All'
    
    # Toggle for independent attribution logic
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    
    # Alliance party mappings
    ALLIANCES = {
        'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
        'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
        'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    }
    
    def get_party_alliance(party_code):
        for alliance_name, parties in ALLIANCES.items():
            if party_code in parties:
                return alliance_name
        return 'OTH'

    conn = get_db_connection()

    # Build filters
    lb_filter = ""
    params = []
    
    if district_code:
        lb_filter += " AND district_code = ?"
        params.append(district_code)
        
    if tier == 'Rural':
        lb_filter += " AND lb_type = 'P'"
    elif tier == 'Urban':
        lb_filter += " AND lb_type IN ('M', 'C')"
        
    # 1. Fetch Local Body Level Data (for Bodies metrics)
    # Optimized: Use lb.total_wards instead of correlated subquery
    lb_query = f'''
        SELECT 
            lb.lb_code,
            lb.total_wards,
            r.party_code,
            COUNT(CASE WHEN r.is_winner = 1 THEN 1 END) as seats
        FROM local_bodies lb
        JOIN results r ON substr(r.ward_code, 1, 6) = lb.lb_code
        WHERE 1=1 {lb_filter}
        GROUP BY lb.lb_code, r.party_code
    '''
    lb_results = conn.execute(lb_query, params).fetchall()
    
    # 2. Fetch Ward Level Data (for Seats metrics and Vote Share)
    # Optimized: Use Window Function for ward total votes
    ward_query = f'''
        SELECT 
            r.ward_code,
            r.party_code,
            r.votes,
            r.rank,
            r.is_winner,
            SUM(r.votes) OVER (PARTITION BY r.ward_code) as ward_total_votes
        FROM results r
        JOIN local_bodies lb ON substr(r.ward_code, 1, 6) = lb.lb_code
        WHERE 1=1 {lb_filter}
        ORDER BY r.ward_code
    '''
    ward_results = conn.execute(ward_query, params).fetchall()
    
    conn.close()
    
    # --- Processing with Attribution ---
    
    # Group results by Ward
    wards_map = {} 
    
    for row in ward_results:
        w_code = row['ward_code']
        if w_code not in wards_map:
            wards_map[w_code] = {'candidates': [], 'total_votes': row['ward_total_votes']}
        
        wards_map[w_code]['candidates'].append({
            'party': row['party_code'],
            'votes': row['votes'],
            'rank': row['rank'],
            'is_winner': row['is_winner']
        })

    # Initialize Structures
    alliance_stats = {
        'UDF': {'seats': 0, 'votes': 0, 'vote_share': 0},
        'LDF': {'seats': 0, 'votes': 0, 'vote_share': 0},
        'NDA': {'seats': 0, 'votes': 0, 'vote_share': 0},
        'OTH': {'seats': 0, 'votes': 0, 'vote_share': 0}
    }
    
    nda_dive = {
        'seats_won': 0,
        'seats_second': 0,
        'seats_third': 0,  # Close 3rd
        # Vote share tiers (exclusive ranges)
        'vote_share_50_plus': 0,   # 50%+
        'vote_share_30_49': 0,     # 30-49%
        'vote_share_20_29': 0,     # 20-29%
        'vote_share_10_19': 0,     # 10-19%
        # Local body metrics (6 exclusive categories)
        'bodies_number_one': 0,   # #1 Rank (most seats)
        'bodies_second': 0,       # #2 Rank
        'bodies_major': 0,        # 20%+ seat share OR >10 seats (not #1/#2)
        'bodies_minor': 0,        # 5-19% seat share AND >=2 seats (not #1/#2/Major)
        'bodies_rep': 0,          # At least 1 seat but doesn't qualify for Major/Minor
        'bodies_no_rep': 0,       # 0 seats
        # Competitor displacement (when NDA is top 2, who got pushed to distant 3rd)
        'pushed_ldf_out': 0,     # NDA in top 2, pushed LDF to distant 3rd
        'pushed_udf_out': 0,     # NDA in top 2, pushed UDF to distant 3rd
        'three_way_fight': 0,    # All 3 alliances were close (gap ≤10%)
        'total_wards': 0
    }
    
    total_votes_overall = 0
    lb_wards_map = {} # lb_code -> {total: 0, alliances: {}}

    # Aggregate Wards
    for w_code, ward in wards_map.items():
        candidates = ward['candidates']
        ward_total = ward['total_votes']
        lb_code = w_code[:6]
        
        # Track LB Aggregation
        if lb_code not in lb_wards_map:
             lb_wards_map[lb_code] = {'total':0, 'alliances': {'UDF':0, 'LDF':0, 'NDA':0, 'OTH':0}}
        lb_wards_map[lb_code]['total'] += 1

        # 1. Determine Attribution
        alliances_present = set()
        winner_cand = None
        
        for c in candidates:
            c['alliance'] = get_party_alliance(c['party'])
            if c['alliance'] != 'OTH':
                alliances_present.add(c['alliance'])
            if c['is_winner']:
                winner_cand = c
        
        # Apply Attribution (only if enabled)
        major_alliances = {'UDF', 'LDF', 'NDA'}
        missing = major_alliances - alliances_present
        if attribute_ind and len(missing) == 1 and winner_cand and winner_cand['party'] == 'IND':
             if ward_total > 0 and (winner_cand['votes'] / ward_total) > 0.10:
                 winner_cand['alliance'] = list(missing)[0] # Attribute Winner

        # Update LB Winner Stats
        if winner_cand:
            w_alliance = winner_cand['alliance']
            if w_alliance in lb_wards_map[lb_code]['alliances']:
                lb_wards_map[lb_code]['alliances'][w_alliance] += 1
            else:
                lb_wards_map[lb_code]['alliances']['OTH'] += 1

        # 2. Aggregate Overall Stats & Deep Dive
        # Sort for Deep Dive Rank and calculate alliance vote shares
        sorted_cands = sorted(candidates, key=lambda x: x['votes'], reverse=True)
        
        # Calculate alliance-level votes in this ward
        alliance_ward_votes = {'UDF': 0, 'LDF': 0, 'NDA': 0, 'OTH': 0}
        nda_rank_in_ward = 999
        
        for i, c in enumerate(sorted_cands):
            alliance = c['alliance']
            votes = c['votes']
            total_votes_overall += votes
            
            # Stats Aggregation
            if alliance in alliance_stats:
                alliance_stats[alliance]['votes'] += votes
                alliance_ward_votes[alliance] += votes
                if c['is_winner']:
                    alliance_stats[alliance]['seats'] += 1
            else:
                alliance_stats['OTH']['votes'] += votes
                alliance_ward_votes['OTH'] += votes
                if c['is_winner']:
                    alliance_stats['OTH']['seats'] += 1
            
            # NDA Deep Dive - track rank
            if alliance == 'NDA':
                if (i + 1) < nda_rank_in_ward:
                    nda_rank_in_ward = i + 1

        # NDA Deep Dive calculations
        nda_dive['total_wards'] += 1
        nda_ward_votes = alliance_ward_votes['NDA']
        nda_vote_share = (nda_ward_votes / ward_total * 100) if ward_total > 0 else 0
        
        # Calculate top 3 vote shares for competitive 3rd check
        sorted_ward_votes = sorted(alliance_ward_votes.values(), reverse=True)
        first_place_votes = sorted_ward_votes[0] if len(sorted_ward_votes) > 0 else 0
        third_place_votes = sorted_ward_votes[2] if len(sorted_ward_votes) > 2 else 0
        first_place_share = (first_place_votes / ward_total * 100) if ward_total > 0 else 0
        third_place_share = (third_place_votes / ward_total * 100) if ward_total > 0 else 0
        gap_1st_to_3rd = first_place_share - third_place_share
        
        # Rank metrics
        if nda_rank_in_ward == 1:
            nda_dive['seats_won'] += 1
        elif nda_rank_in_ward == 2:
            nda_dive['seats_second'] += 1
        elif nda_rank_in_ward == 3 and gap_1st_to_3rd <= 10:
            # Close 3rd: Only count if gap between 1st and 3rd is ≤10%
            nda_dive['seats_third'] += 1
        
        # Vote share tiers (exclusive ranges)
        if nda_vote_share >= 50:
            nda_dive['vote_share_50_plus'] += 1
        elif nda_vote_share >= 30:
            nda_dive['vote_share_30_49'] += 1
        elif nda_vote_share >= 20:
            nda_dive['vote_share_20_29'] += 1
        elif nda_vote_share >= 10:
            nda_dive['vote_share_10_19'] += 1
        
        # Competitor displacement analysis
        udf_votes = alliance_ward_votes['UDF']
        ldf_votes = alliance_ward_votes['LDF']
        udf_share = (udf_votes / ward_total * 100) if ward_total > 0 else 0
        ldf_share = (ldf_votes / ward_total * 100) if ward_total > 0 else 0
        
        # Check if it's a 3-way fight (all 3 alliances within 10% of each other)
        max_share = max(nda_vote_share, udf_share, ldf_share)
        min_share = min(nda_vote_share, udf_share, ldf_share)
        is_three_way = (max_share - min_share) <= 10
        
        if is_three_way:
            nda_dive['three_way_fight'] += 1
        elif nda_rank_in_ward <= 2:
            # NDA is in top 2, check who got pushed to distant 3rd
            if ldf_share < udf_share and (first_place_share - ldf_share) > 10:
                nda_dive['pushed_ldf_out'] += 1
            elif udf_share < ldf_share and (first_place_share - udf_share) > 10:
                nda_dive['pushed_udf_out'] += 1

    # Calculate Vote Shares
    if total_votes_overall > 0:
        for a in alliance_stats:
            alliance_stats[a]['vote_share'] = round((alliance_stats[a]['votes'] / total_votes_overall) * 100, 1)

    # Process LB Deep Dive from Aggregated Data
    for lb_code, data in lb_wards_map.items():
        total_wards = data['total']
        if total_wards == 0: continue
        
        sorted_alliances = sorted(data['alliances'].items(), key=lambda item: item[1], reverse=True)
        nda_seats = data['alliances']['NDA']
        max_seats = sorted_alliances[0][1]
        
        # Determine NDA rank in this local body
        nda_rank = 999
        for i, (alliance, seats) in enumerate(sorted_alliances):
            if alliance == 'NDA':
                nda_rank = i + 1
                break
        
        # Exclusive local body categorization (6 categories)
        nda_seat_share = (nda_seats / total_wards * 100) if total_wards > 0 else 0
        
        if nda_seats == 0:
            nda_dive['bodies_no_rep'] += 1
        elif nda_rank == 1:
            nda_dive['bodies_number_one'] += 1
        elif nda_rank == 2:
            nda_dive['bodies_second'] += 1
        elif nda_seat_share >= 20 or nda_seats > 10:
            # Major: 20%+ seat share OR more than 10 seats
            nda_dive['bodies_major'] += 1
        elif nda_seat_share >= 5 and nda_seats >= 2:
            # Minor: 5-19% seat share AND at least 2 seats
            nda_dive['bodies_minor'] += 1
        else:
            # Rep: Has at least 1 seat but doesn't qualify for Major/Minor
            nda_dive['bodies_rep'] += 1

    return jsonify({
        'alliances': alliance_stats,
        'nda_deep_dive': nda_dive,
        'meta': {'district': district_code, 'tier': tier}
    })


@app.route('/api/local-bodies/<lb_code>/nda-stats', methods=['GET'])
def get_lb_nda_stats(lb_code):
    """
    Get NDA Deep Dive statistics for a specific local body
    """
    attribute_ind = request.args.get('attribute_ind', 'true').lower() == 'true'
    
    # Alliance party mappings
    ALLIANCES = {
        'UDF': ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)'],
        'LDF': ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)'],
        'NDA': ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    }
    
    def get_party_alliance(party_code):
        for alliance_name, parties in ALLIANCES.items():
            if party_code in parties:
                return alliance_name
        return 'OTH'

    conn = get_db_connection()
    
    # Fetch ward results for this local body
    ward_query = '''
        SELECT 
            r.ward_code,
            r.party_code,
            r.votes,
            r.rank,
            r.is_winner,
            SUM(r.votes) OVER (PARTITION BY r.ward_code) as ward_total_votes
        FROM results r
        WHERE substr(r.ward_code, 1, 6) = ?
        ORDER BY r.ward_code
    '''
    ward_results = conn.execute(ward_query, [lb_code]).fetchall()
    conn.close()
    
    if not ward_results:
        return jsonify({'error': 'Local body not found or no results'}), 404
    
    # Group results by ward
    wards_map = {}
    for row in ward_results:
        w_code = row['ward_code']
        if w_code not in wards_map:
            wards_map[w_code] = {'candidates': [], 'total_votes': row['ward_total_votes']}
        wards_map[w_code]['candidates'].append({
            'party': row['party_code'],
            'votes': row['votes'],
            'rank': row['rank'],
            'is_winner': row['is_winner']
        })
    
    # Initialize NDA stats
    nda_stats = {
        'seats_won': 0,
        'seats_second': 0,
        'seats_third': 0,
        'vote_share_50_plus': 0,
        'vote_share_30_49': 0,
        'vote_share_20_29': 0,
        'vote_share_10_19': 0,
        'pushed_ldf_out': 0,
        'pushed_udf_out': 0,
        'three_way_fight': 0,
        'total_wards': 0,
        'total_nda_votes': 0,
        'total_votes': 0
    }
    
    # Process each ward
    for w_code, ward in wards_map.items():
        candidates = ward['candidates']
        ward_total = ward['total_votes']
        nda_stats['total_wards'] += 1
        nda_stats['total_votes'] += ward_total or 0
        
        # Assign alliances
        alliances_present = set()
        for c in candidates:
            c['alliance'] = get_party_alliance(c['party'])
            if c['alliance'] != 'OTH':
                alliances_present.add(c['alliance'])
        
        # Calculate alliance-level votes
        alliance_ward_votes = {'UDF': 0, 'LDF': 0, 'NDA': 0, 'OTH': 0}
        nda_rank_in_ward = 999
        sorted_cands = sorted(candidates, key=lambda x: x['votes'], reverse=True)
        
        for i, c in enumerate(sorted_cands):
            alliance = c['alliance']
            votes = c['votes']
            if alliance in alliance_ward_votes:
                alliance_ward_votes[alliance] += votes
            else:
                alliance_ward_votes['OTH'] += votes
            
            if alliance == 'NDA' and (i + 1) < nda_rank_in_ward:
                nda_rank_in_ward = i + 1
        
        nda_ward_votes = alliance_ward_votes['NDA']
        nda_stats['total_nda_votes'] += nda_ward_votes
        nda_vote_share = (nda_ward_votes / ward_total * 100) if ward_total > 0 else 0
        
        # Calculate vote shares for all alliances
        udf_votes = alliance_ward_votes['UDF']
        ldf_votes = alliance_ward_votes['LDF']
        udf_share = (udf_votes / ward_total * 100) if ward_total > 0 else 0
        ldf_share = (ldf_votes / ward_total * 100) if ward_total > 0 else 0
        
        # Top 3 for competitive check
        sorted_ward_votes = sorted(alliance_ward_votes.values(), reverse=True)
        first_place_votes = sorted_ward_votes[0] if len(sorted_ward_votes) > 0 else 0
        first_place_share = (first_place_votes / ward_total * 100) if ward_total > 0 else 0
        
        # Rank metrics
        if nda_rank_in_ward == 1:
            nda_stats['seats_won'] += 1
        elif nda_rank_in_ward == 2:
            nda_stats['seats_second'] += 1
        elif nda_rank_in_ward == 3:
            # Check if close 3rd (gap <= 10%)
            third_place_votes = sorted_ward_votes[2] if len(sorted_ward_votes) > 2 else 0
            third_place_share = (third_place_votes / ward_total * 100) if ward_total > 0 else 0
            gap = first_place_share - third_place_share
            if gap <= 10:
                nda_stats['seats_third'] += 1
        
        # Vote share tiers
        if nda_vote_share >= 50:
            nda_stats['vote_share_50_plus'] += 1
        elif nda_vote_share >= 30:
            nda_stats['vote_share_30_49'] += 1
        elif nda_vote_share >= 20:
            nda_stats['vote_share_20_29'] += 1
        elif nda_vote_share >= 10:
            nda_stats['vote_share_10_19'] += 1
        
        # Competitor displacement
        max_share = max(nda_vote_share, udf_share, ldf_share)
        min_share = min(nda_vote_share, udf_share, ldf_share)
        is_three_way = (max_share - min_share) <= 10
        
        if is_three_way:
            nda_stats['three_way_fight'] += 1
        elif nda_rank_in_ward <= 2:
            if ldf_share < udf_share and (first_place_share - ldf_share) > 10:
                nda_stats['pushed_ldf_out'] += 1
            elif udf_share < ldf_share and (first_place_share - udf_share) > 10:
                nda_stats['pushed_udf_out'] += 1
    
    # Calculate overall NDA vote share for this LB
    nda_stats['nda_vote_share'] = round((nda_stats['total_nda_votes'] / nda_stats['total_votes'] * 100), 1) if nda_stats['total_votes'] > 0 else 0
    
    return jsonify({
        'lb_code': lb_code,
        'nda_stats': nda_stats
    })

@app.route('/api/compare-elections', methods=['POST'])
def compare_elections():
    """
    Compare current results with historical data
    This endpoint is a placeholder - you'll need to load historical data
    """
    data = request.json
    ward_code = data.get('ward_code')
    
    # TODO: Implement comparison with 2020 elections
    # You'll need to load historical data into separate tables
    
    return jsonify({
        'message': 'Historical comparison not yet implemented',
        'ward_code': ward_code
    })

# ===================== AC MAPPING VIEWER ENDPOINTS =====================

@app.route('/api/acs', methods=['GET'])
def get_all_acs():
    """Get all Assembly Constituencies with their mapping status"""
    conn = get_db_connection()
    
    # Get all ACs with local body count and ward count
    acs = conn.execute('''
        SELECT 
            ac.ac_code,
            ac.ac_number,
            ac.ac_name,
            ac.district,
            COUNT(DISTINCT alb.lb_code) as local_body_count,
            COALESCE(SUM(
                CASE WHEN alb.is_complete = 1 THEN 
                    (SELECT total_wards FROM local_bodies WHERE lb_code = alb.lb_code)
                ELSE
                    (SELECT COUNT(*) FROM ward_ac_mapping WHERE ac_code = ac.ac_code AND lb_code = alb.lb_code)
                END
            ), 0) as mapped_wards
        FROM assembly_constituencies ac
        LEFT JOIN ac_local_body_mapping alb ON ac.ac_code = alb.ac_code
        GROUP BY ac.ac_code
        ORDER BY ac.ac_number
    ''').fetchall()
    
    conn.close()
    return jsonify([dict(row) for row in acs])


@app.route('/api/acs/<ac_code>/local-bodies', methods=['GET'])
def get_ac_local_bodies(ac_code):
    """Get local bodies mapped to an AC with their ward status"""
    conn = get_db_connection()
    
    # Get AC details
    ac = conn.execute('''
        SELECT * FROM assembly_constituencies WHERE ac_code = ?
    ''', [ac_code]).fetchone()
    
    if not ac:
        conn.close()
        return jsonify({'error': 'AC not found'}), 404
    
    # Get local bodies with ward mapping details
    local_bodies = conn.execute('''
        SELECT 
            alb.lb_code,
            alb.lb_name,
            alb.lb_type,
            alb.wards_included,
            alb.is_complete,
            lb.total_wards,
            (SELECT COUNT(*) FROM ward_ac_mapping wam 
             WHERE wam.ac_code = alb.ac_code AND wam.lb_code = alb.lb_code) as mapped_ward_count
        FROM ac_local_body_mapping alb
        LEFT JOIN local_bodies lb ON alb.lb_code = lb.lb_code
        WHERE alb.ac_code = ?
        ORDER BY alb.lb_type, alb.lb_name
    ''', [ac_code]).fetchall()
    
    conn.close()
    
    result = {
        'ac': dict(ac),
        'local_bodies': []
    }
    
    for lb in local_bodies:
        lb_dict = dict(lb)
        # Determine if partial (needs ward drill-down)
        lb_dict['is_partial'] = not lb_dict['is_complete'] and lb_dict['wards_included'] != 'all'
        result['local_bodies'].append(lb_dict)
    
    return jsonify(result)


@app.route('/api/acs/<ac_code>/local-bodies/<lb_code>/wards', methods=['GET'])
def get_ac_lb_wards(ac_code, lb_code):
    """Get specific wards mapped to an AC from a local body"""
    conn = get_db_connection()
    
    # Get ward mappings
    wards = conn.execute('''
        SELECT 
            wam.ward_code,
            wam.ward_number,
            w.ward_name
        FROM ward_ac_mapping wam
        LEFT JOIN wards w ON wam.ward_code = w.ward_code
        WHERE wam.ac_code = ? AND wam.lb_code = ?
        ORDER BY wam.ward_number
    ''', [ac_code, lb_code]).fetchall()
    
    # Get local body info
    lb_info = conn.execute('''
        SELECT lb_name, lb_type, wards_included 
        FROM ac_local_body_mapping 
        WHERE ac_code = ? AND lb_code = ?
    ''', [ac_code, lb_code]).fetchone()
    
    conn.close()
    
    return jsonify({
        'lb_info': dict(lb_info) if lb_info else None,
        'wards': [dict(w) for w in wards]
    })


@app.route('/api/acs/<ac_code>/results', methods=['GET'])
def get_ac_results(ac_code):
    """Get aggregated election results for all local bodies mapped to an AC"""
    conn = get_db_connection()
    
    # Get AC info
    ac = conn.execute('''
        SELECT ac_code, ac_number, ac_name, district 
        FROM assembly_constituencies 
        WHERE ac_code = ?
    ''', [ac_code]).fetchone()
    
    if not ac:
        conn.close()
        return jsonify({'error': 'AC not found'}), 404
    
    # Get all wards mapped to this AC with their results
    results_query = '''
        SELECT 
            wam.lb_code,
            lb.lb_name,
            lb.lb_type,
            wam.ward_code,
            r.party_code,
            r.votes,
            r.is_winner
        FROM ward_ac_mapping wam
        JOIN local_bodies lb ON wam.lb_code = lb.lb_code
        LEFT JOIN results r ON wam.ward_code = r.ward_code
        WHERE wam.ac_code = ?
    '''
    rows = conn.execute(results_query, [ac_code]).fetchall()
    conn.close()
    
    # Aggregate results
    lb_data = {}
    total_votes = 0
    alliance_totals = {'LDF': {'votes': 0, 'seats': 0}, 'UDF': {'votes': 0, 'seats': 0}, 
                       'NDA': {'votes': 0, 'seats': 0}, 'OTH': {'votes': 0, 'seats': 0}}
    
    for row in rows:
        lb_code = row['lb_code']
        party = row['party_code'] or 'OTH'
        votes = row['votes'] or 0
        is_winner = row['is_winner'] or 0
        
        # Determine alliance
        alliance = get_party_alliance(party)
        
        # Initialize LB if not exists
        if lb_code not in lb_data:
            lb_data[lb_code] = {
                'lb_code': lb_code,
                'lb_name': row['lb_name'],
                'lb_type': row['lb_type'],
                'wards': set(),
                'alliances': {'LDF': {'votes': 0, 'seats': 0}, 'UDF': {'votes': 0, 'seats': 0},
                              'NDA': {'votes': 0, 'seats': 0}, 'OTH': {'votes': 0, 'seats': 0}}
            }
        
        # Track ward
        if row['ward_code']:
            lb_data[lb_code]['wards'].add(row['ward_code'])
        
        # Aggregate votes and seats
        if votes:
            lb_data[lb_code]['alliances'][alliance]['votes'] += votes
            alliance_totals[alliance]['votes'] += votes
            total_votes += votes
        
        if is_winner:
            lb_data[lb_code]['alliances'][alliance]['seats'] += 1
            alliance_totals[alliance]['seats'] += 1
    
    # Calculate vote shares and format response
    total_wards = sum(len(lb['wards']) for lb in lb_data.values())
    total_seats = sum(a['seats'] for a in alliance_totals.values())
    
    summary_alliances = []
    for name in ['LDF', 'UDF', 'NDA', 'OTH']:
        data = alliance_totals[name]
        summary_alliances.append({
            'name': name,
            'seats': data['seats'],
            'votes': data['votes'],
            'vote_share': round(data['votes'] / total_votes * 100, 1) if total_votes > 0 else 0
        })
    
    # Format local bodies
    local_bodies = []
    for lb in lb_data.values():
        lb_total_votes = sum(a['votes'] for a in lb['alliances'].values())
        lb_total_seats = sum(a['seats'] for a in lb['alliances'].values())
        
        # Determine winner alliance
        winner_alliance = max(lb['alliances'].items(), key=lambda x: x[1]['seats'])[0] if lb_total_seats > 0 else None
        
        local_bodies.append({
            'lb_code': lb['lb_code'],
            'lb_name': lb['lb_name'],
            'lb_type': lb['lb_type'],
            'total_wards': len(lb['wards']),
            'winner_alliance': winner_alliance,
            'alliances': [
                {'name': name, 'seats': lb['alliances'][name]['seats'], 
                 'votes': lb['alliances'][name]['votes'],
                 'vote_share': round(lb['alliances'][name]['votes'] / lb_total_votes * 100, 1) if lb_total_votes > 0 else 0}
                for name in ['LDF', 'UDF', 'NDA', 'OTH']
            ]
        })
    
    # Sort by total wards desc
    local_bodies.sort(key=lambda x: x['total_wards'], reverse=True)
    
    return jsonify({
        'ac': dict(ac),
        'summary': {
            'total_wards': total_wards,
            'total_votes': total_votes,
            'alliances': summary_alliances
        },
        'local_bodies': local_bodies
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
