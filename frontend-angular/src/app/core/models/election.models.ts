export interface AlliancePerformance {
    name: 'LDF' | 'UDF' | 'NDA' | 'OTH';
    seatsWon: number;
    votes: number;
    voteShare: number;
    seatsChange?: number;
    voteShareChange?: number;
}

export interface StateOverview {
    alliances: AlliancePerformance[];
    totalWards: number;
    declaredWards: number;
}

export interface MetricItem {
    label: string;
    value: number | string;
    subLabel?: string;
    colorClass?: string;
    icon?: string;
}

export interface DeepDiveAnalysis {
    title: string;
    alliance: string;
    metrics: {
        wardPerformance: {
            won: number;
            closeSecond: number;
            secondPlace: number;
            closeThird: number;
            third: number;
        };
        voteShareDistribution: {
            range: string; // '50%+', '30-49%', etc.
            count: number;
        }[];
        replacementAnalysis: {
            category: string; // 'LDF', 'UDF', '3-Way'
            count: number;
            percentage: number;
        }[];
        localBodyPresence: {
            leading: number;
            runnerUp: number;
            major: number;
            minor: number;
            hadRepresentation: number;
            noRepresentation: number;
        };

    };
}

// ==========================================
// BACKEND DTOs (Data Transfer Objects)
// Matching snake_case JSON from Django API
// ==========================================

export interface AllianceStatsDTO {
    LDF: { seats: number; votes: number; seat_share?: number; vote_share?: number };
    UDF: { seats: number; votes: number; seat_share?: number; vote_share?: number };
    NDA: { seats: number; votes: number; seat_share?: number; vote_share?: number };
    OTH: { seats: number; votes: number; seat_share?: number; vote_share?: number };
    total_votes?: number;
}

export interface DeepDiveDTO {
    alliance_stats: AllianceStatsDTO;
    nda_deep_dive: any; // We will map this to existing DeepDiveAnalysis
}

export interface DistrictStatsDTO {
    code: string;
    name: string;
    number: number;
    stats: AllianceStatsDTO;
}

