/**
 * Alliance Types
 */
export type AllianceCode = 'UDF' | 'LDF' | 'NDA' | 'OTH';

export interface Alliance {
    code: AllianceCode;
    name: string;
    color: string;
}

export const ALLIANCES: Record<AllianceCode, Alliance> = {
    UDF: { code: 'UDF', name: 'United Democratic Front', color: '#1188EE' },
    LDF: { code: 'LDF', name: 'Left Democratic Front', color: '#CC2222' },
    NDA: { code: 'NDA', name: 'National Democratic Alliance', color: '#FF7722' },
    OTH: { code: 'OTH', name: 'Others', color: '#888888' }
};

/**
 * Party
 */
export interface Party {
    code: string;
    name: string;
    allianceCode: AllianceCode;
}

/**
 * District with stats
 */
export interface District {
    code: string;
    name: string;
    number: number;
    stats: {
        [key in AllianceCode]: {
            seats: number;
            votes: number;
            seat_share: number;
        };
    };
}

/**
 * Local Body
 */
export interface LocalBody {
    code: string;
    name: string;
    lb_type: 'P' | 'M' | 'C';
    lb_type_display: string;
    district_code: string;
    total_wards: number;
    alliance_summary: {
        [key in AllianceCode]: {
            seats: number;
            vote_share: number;
        };
    };
    winning_alliance: AllianceCode | null;
    total_votes: number;
}

/**
 * Ward Result
 */
export interface WardResult {
    ward_code: string;
    ward_name: string;
    ward_number: number;
    total_votes: number;
    winner: CandidateResult | null;
    nda: CandidateResult | null;
}

export interface CandidateResult {
    name: string;
    party: string;
    votes: number;
    vote_share: number;
    alliance: AllianceCode;
    is_attributed?: boolean;
}

/**
 * Alliance Statistics
 */
export interface AllianceStats {
    alliance: AllianceCode;
    seats: number;
    votes: number;
    vote_share: number;
}

/**
 * NDA Deep Dive
 */
export interface NDADeepDive {
    seats_won: number;
    seats_second: number;
    seats_third: number;
    vote_share_50_plus: number;
    vote_share_30_49: number;
    vote_share_20_29: number;
    vote_share_10_19: number;
    bodies_number_one: number;
    bodies_second: number;
    bodies_major: number;
    bodies_minor: number;
    bodies_rep: number;
    bodies_no_rep: number;
    pushed_ldf_out: number;
    pushed_udf_out: number;
    three_way_fight: number;
    total_wards: number;
    nda_vote_share?: number;  // Optional: only present for LB-level stats
}

/**
 * Detailed Stats Response
 */
export interface DetailedStats {
    alliance_stats: AllianceStats[];
    nda_deep_dive: NDADeepDive;
}

/**
 * Statistics Response
 */
export interface Statistics {
    total_districts: number;
    total_local_bodies: number;
    total_wards: number;
    total_votes: number;
    party_summary: PartyResult[];
}

export interface PartyResult {
    party_code: string;
    seats_won: number;
    total_votes: number;
}

/**
 * Stats Filter
 */
export interface StatsFilter {
    district_code?: string;
    tier?: 'All' | 'Rural' | 'Urban';
    attribute_ind?: boolean;
}
