import { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';
import { motion, AnimatePresence } from 'framer-motion';
import {
    Vote,
    Map,
    Layers,
    Users,
    ChevronRight,
    ChevronDown,
    ChevronUp,
    Search,
    AlertTriangle,
    Info,
    Trophy,
    Medal,
    Target,
    Swords,
    Award
} from 'lucide-react';
import './ElectionDashboard.css';

// Alliance definitions - Warm News Design System (ui.md)
const ALLIANCES = {
    UDF: {
        name: 'UDF',
        fullName: 'United Democratic Front',
        color: '#4A90E2',
        parties: ['INC', 'IUML', 'KC', 'RSP', 'KC(Jacob)', 'CMPCC(CPJ)', 'KDP', 'KPA', 'AIFB', 'KC(J)']
    },
    LDF: {
        name: 'LDF',
        fullName: 'Left Democratic Front',
        color: '#EE4B4B',
        parties: ['CPI(M)', 'CPI', 'KC(M)', 'RJD', 'JD(S)', 'KC(B)', 'INL', 'CON(S)', 'JKC', 'NCP', 'KC(ST)', 'AIFB']
    },
    NDA: {
        name: 'NDA',
        fullName: 'National Democratic Alliance',
        color: '#E86A33',
        parties: ['BJP', 'BDJS', 'LJP', 'SS', 'NPP']
    },
    OTH: {
        name: 'OTH',
        fullName: 'Others / Ind.',
        color: '#6b7280',
        parties: ['IND', 'SDPI', 'BSP', 'AAP']
    }
};

// Map party to alliance
const getPartyAlliance = (partyCode) => {
    for (const [allianceName, alliance] of Object.entries(ALLIANCES)) {
        if (alliance.parties.includes(partyCode)) {
            return allianceName;
        }
    }
    return 'OTH'; // Others/Independent
};

// Party colors - now includes alliance-based colors
const PARTY_COLORS = {
    // Alliances
    'UDF': '#2563eb',
    'LDF': '#dc2626',
    'NDA': '#f97316',
    'OTH': '#6b7280',
    // UDF parties
    'INC': '#2563eb',
    'IUML': '#16a34a',
    'KC': '#059669',
    'RSP': '#0284c7',
    'KC(Jacob)': '#0d9488',
    'KC(J)': '#0d9488',
    'CMPCC(CPJ)': '#0891b2',
    'KDP': '#06b6d4',
    'KPA': '#14b8a6',
    // LDF parties
    'CPI(M)': '#dc2626',
    'CPI': '#b91c1c',
    'KC(M)': '#10b981',
    'RJD': '#22c55e',
    'JD(S)': '#0891b2',
    'KC(B)': '#15803d',
    'INL': '#166534',
    'CON(S)': '#14532d',
    'JKC': '#047857',
    'NCP': '#4ade80',
    'KC(ST)': '#34d399',
    // NDA parties  
    'BJP': '#FF9933',
    'BDJS': '#FFAD5C',
    'LJP': '#FFC285',
    'SS': '#E68A2E',
    'NPP': '#CC7A29',
    // Others
    'SDPI': '#7c3aed',
    'BSP': '#3b82f6',
    'AAP': '#22d3ee',
    'IND': '#6b7280',
    'AIFB': '#4f46e5'
};

// Get alliance color for a party
const getPartyColor = (partyCode) => {
    return PARTY_COLORS[partyCode] || PARTY_COLORS[getPartyAlliance(partyCode)] || '#6b7280';
};

const API_BASE = 'http://localhost:5000/api';

function ElectionDashboard() {
    const [districts, setDistricts] = useState([]);
    const [selectedDistrict, setSelectedDistrict] = useState(null);
    const [localBodies, setLocalBodies] = useState([]);
    const [selectedLB, setSelectedLB] = useState(null);
    const [lbResults, setLbResults] = useState([]);
    const [wardResults, setWardResults] = useState([]);
    const [detailedStats, setDetailedStats] = useState(null);
    const [expandedWard, setExpandedWard] = useState(null);
    const [wardCandidates, setWardCandidates] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    // Tier: 'All', 'Rural' (P), 'Urban' (M, C)
    const [tier, setTier] = useState('All');
    const [viewMode, setViewMode] = useState('summary');
    // Toggle for independent attribution logic
    const [attributeInd, setAttributeInd] = useState(true);
    // LB-specific NDA stats
    const [lbNdaStats, setLbNdaStats] = useState(null);
    // AC Data for district
    const [districtACs, setDistrictACs] = useState([]);
    const [selectedAC, setSelectedAC] = useState(null);
    // Statewide AC stats
    const [acStats, setAcStats] = useState(null);

    // Initial Load
    useEffect(() => {
        fetch(`${API_BASE}/districts`)
            .then(res => res.json())
            .then(data => {
                setDistricts(data);
                setLoading(false);
            })
            .catch(err => {
                setError('Failed to connect to API.');
                setLoading(false);
            });
    }, []);

    // Fetch Detailed Stats when District, Tier, or Attribution Toggle changes
    useEffect(() => {
        const districtParam = selectedDistrict ? `&district_code=${selectedDistrict.district_code}` : '';
        fetch(`${API_BASE}/analysis/detailed-stats?tier=${tier}${districtParam}&attribute_ind=${attributeInd}`)
            .then(res => res.json())
            .then(data => setDetailedStats(data))
            .catch(err => console.error(err));
    }, [selectedDistrict, tier, attributeInd]);

    // Fetch Local Bodies when District or Tier changes
    useEffect(() => {
        if (selectedDistrict) {
            fetch(`${API_BASE}/districts/${selectedDistrict.district_code}/local-bodies`)
                .then(res => res.json())
                .then(data => {
                    let filtered = data;
                    if (tier === 'Rural') filtered = data.filter(lb => lb.lb_type === 'P');
                    if (tier === 'Urban') filtered = data.filter(lb => ['M', 'C'].includes(lb.lb_type));
                    setLocalBodies(filtered);
                })
                .catch(err => console.error(err));

            // Fetch ACs for this district
            if (tier === 'AC') {
                fetch(`${API_BASE}/districts/${selectedDistrict.district_code}/acs?attribute_ind=${attributeInd}`)
                    .then(res => res.json())
                    .then(data => setDistrictACs(data))
                    .catch(err => console.error(err));

                // Fetch statewide AC stats
                fetch(`${API_BASE}/ac-stats?attribute_ind=${attributeInd}`)
                    .then(res => res.json())
                    .then(data => setAcStats(data))
                    .catch(err => console.error(err));
            }
        }
    }, [selectedDistrict, tier, attributeInd]);

    useEffect(() => {
        if (selectedLB) {
            // Fetch party summary
            fetch(`${API_BASE}/local-bodies/${selectedLB.lb_code}/results?attribute_ind=${attributeInd}`)
                .then(res => res.json())
                .then(data => setLbResults(data))
                .catch(err => console.error(err));

            // Fetch ward-wise results
            fetch(`${API_BASE}/local-bodies/${selectedLB.lb_code}/wards?attribute_ind=${attributeInd}`)
                .then(res => res.json())
                .then(data => setWardResults(data))
                .catch(err => console.error(err));
        }
    }, [selectedLB, attributeInd]);

    // Fetch LB-specific NDA stats when NDA tab is selected
    useEffect(() => {
        if (selectedLB && viewMode === 'nda') {
            fetch(`${API_BASE}/local-bodies/${selectedLB.lb_code}/nda-stats?attribute_ind=${attributeInd}`)
                .then(res => res.json())
                .then(data => setLbNdaStats(data.nda_stats))
                .catch(err => console.error(err));
        }
    }, [selectedLB, viewMode, attributeInd]);

    const handleDistrictClick = (district) => {
        setSelectedDistrict(district);
        setSelectedLB(null);
        setLbResults([]);
        setWardResults([]);
        setViewMode('summary');
        setExpandedWard(null);
        setWardCandidates([]);
    };

    const handleWardClick = async (ward) => {
        if (expandedWard === ward.ward_code) {
            setExpandedWard(null);
            setWardCandidates([]);
        } else {
            setExpandedWard(ward.ward_code);
            try {
                const res = await fetch(`${API_BASE}/wards/${ward.ward_code}/results`);
                const data = await res.json();
                setWardCandidates(data);
            } catch (err) {
                console.error('Failed to fetch ward details:', err);
                setWardCandidates([]);
            }
        }
    };

    if (loading) {
        return (
            <div className="loading-screen">
                <div className="loader">
                    <div className="loader-ring"></div>
                    <span>Loading Election Data</span>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="error-screen">
                <div className="error-content">
                    <div className="error-icon"><AlertTriangle size={48} /></div>
                    <h2>Connection Error</h2>
                    <p>{error}</p>
                    <code>python flask_api_backend.py</code>
                </div>
            </div>
        );
    }

    return (
        <div className="flex min-h-screen bg-cream font-sans text-slate-800">
            {/* Sidebar */}
            <aside className="w-72 bg-white/50 backdrop-blur-sm border-r border-rust/10 flex flex-col fixed h-full overflow-hidden z-20">
                <div className="p-6">
                    <div className="flex items-center gap-3 cursor-pointer group" onClick={() => { setSelectedDistrict(null); setSelectedLB(null); setLbResults([]); setWardResults([]); }} title="Back to Home">
                        <span className="p-2.5 bg-rust rounded-xl shadow-lg shadow-rust/20 group-hover:scale-105 transition-transform"><Vote size={24} className="text-white" /></span>
                        <div className="flex flex-col">
                            <span className="text-xl font-black tracking-tight text-slate-900">Kerala<br />Elections</span>
                        </div>
                    </div>
                </div>

                <div className="px-6 mb-4">
                    <div className="flex bg-white border border-rust/10 rounded-xl p-1 shadow-sm">
                        {['All', 'Rural', 'Urban', 'AC'].map(t => (
                            <button
                                key={t}
                                onClick={() => setTier(t)}
                                className={`flex-1 py-1.5 text-xs font-bold rounded-lg transition-all ${tier === t ? 'bg-rust text-white shadow' : 'text-slate-400 hover:text-rust'}`}
                            >
                                {t}
                            </button>
                        ))}
                    </div>
                </div>

                {/* Attribution Toggle */}
                <div className="px-6 mb-4">
                    <div className="flex items-center justify-between bg-white border border-rust/10 rounded-xl p-3 shadow-sm">
                        <div className="flex flex-col">
                            <span className="text-[10px] uppercase tracking-widest text-rust font-bold">Ind → Alliance</span>
                            <span className="text-[9px] text-slate-400">Attribute INDs to missing alliance</span>
                        </div>
                        <button
                            onClick={() => setAttributeInd(!attributeInd)}
                            className={`relative w-11 h-6 rounded-full transition-colors duration-200 ${attributeInd ? 'bg-rust' : 'bg-slate-300'}`}
                            title={attributeInd ? 'Click to disable: Independents will be counted as OTH' : 'Click to enable: Independents attributed to missing alliance'}
                        >
                            <span className={`absolute top-0.5 left-0.5 w-5 h-5 bg-white rounded-full shadow transition-transform duration-200 ${attributeInd ? 'translate-x-5' : 'translate-x-0'}`} />
                        </button>
                    </div>
                </div>


                <div className="flex-1 flex flex-col overflow-hidden px-4 pb-4">
                    <h3 className="text-[10px] uppercase tracking-widest text-rust font-bold mb-3 px-2">Districts</h3>
                    <div className="flex-1 overflow-y-auto space-y-1 pr-1 custom-scrollbar">
                        {districts.map(district => (
                            <button
                                key={district.district_code}
                                className={`w-full flex items-center justify-between p-3 rounded-xl text-sm font-bold transition-all ${selectedDistrict?.district_code === district.district_code
                                    ? 'bg-rust text-white shadow-md shadow-rust/20'
                                    : 'text-slate-500 hover:bg-white hover:text-rust hover:shadow-sm'
                                    }`}
                                onClick={() => handleDistrictClick(district)}
                            >
                                <span>{district.district_name}</span>
                                <span className={`transition-transform duration-200 ${selectedDistrict?.district_code === district.district_code ? 'opacity-100 translate-x-0' : 'opacity-0 -translate-x-2 group-hover:opacity-100'}`}>
                                    <ChevronRight size={14} />
                                </span>
                            </button>
                        ))}
                    </div>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 ml-72 flex flex-col relative w-full overflow-x-hidden">
                {/* Advanced KPI Panel */}
                <motion.div
                    className="p-6 sticky top-0 z-30 bg-cream/95 backdrop-blur-md border-b border-rust/5 space-y-4"
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                >
                    {/* Row 1: Alliance Grid */}
                    <div className="grid grid-cols-4 gap-4">
                        {['LDF', 'UDF', 'NDA', 'OTH'].map(alliance => {
                            const data = detailedStats?.alliances?.[alliance] || { seats: 0, votes: 0, vote_share: 0 };
                            return (
                                <div key={alliance} className="bg-white rounded-2xl p-4 shadow-sm border-t-4 relative overflow-hidden group hover:-translate-y-1 transition-transform" style={{ borderColor: ALLIANCES[alliance].color }}>
                                    <div className="absolute top-0 right-0 p-3 opacity-10 group-hover:opacity-20 transition-opacity">
                                        <Users size={64} color={ALLIANCES[alliance].color} />
                                    </div>
                                    <div className="flex justify-between items-start mb-2">
                                        <h3 className="text-lg font-black tracking-tight" style={{ color: ALLIANCES[alliance].color }}>{alliance}</h3>
                                        <span className="text-xs font-bold bg-slate-100 px-2 py-1 rounded-lg text-slate-500">{data.vote_share}% Votes</span>
                                    </div>
                                    <div className="flex items-baseline gap-2">
                                        <span className="text-4xl font-black text-slate-800">{data.seats}</span>
                                        <span className="text-xs font-bold text-slate-400 uppercase tracking-wider">Seats Won</span>
                                    </div>
                                    <div className="mt-2 text-xs font-medium text-slate-400">
                                        {(data.votes / 100000).toFixed(2)} Lakh Votes
                                    </div>
                                </div>
                            );
                        })}
                    </div>

                    {/* Row 2: NDA Deep Dive - Enhanced Visual Design */}
                    <div className="bg-gradient-to-r from-orange-50 via-amber-50 to-orange-50 rounded-2xl p-5 shadow-sm border border-orange-200/50 flex flex-col md:flex-row gap-6 items-stretch mobile-scroll">
                        {/* Header Section */}
                        <div className="flex items-center gap-3 pr-6 border-r border-orange-200/50 min-w-max">
                            <div className="relative">
                                <span className="p-3 bg-gradient-to-br from-orange-500 to-amber-500 rounded-xl text-white shadow-lg shadow-orange-500/25 block">
                                    <Layers size={22} />
                                </span>
                                <span className="absolute -top-1 -right-1 w-3 h-3 bg-green-400 rounded-full border-2 border-white animate-pulse"></span>
                            </div>
                            <div>
                                <h4 className="text-sm font-black text-orange-700 uppercase tracking-wide">NDA Deep Dive</h4>
                                <p className="text-[10px] text-orange-600/70 font-medium">Multi-dimensional Performance Analysis</p>
                            </div>
                        </div>

                        {/* Local Bodies Performance Section */}
                        <div className="flex flex-col gap-2 min-w-max">
                            <div className="flex items-center gap-1.5 mb-1">
                                <Map size={12} className="text-orange-500" />
                                <span className="text-[9px] uppercase font-bold text-orange-600 tracking-wider">Local Bodies</span>
                            </div>
                            <div className="flex gap-3">
                                {/* #1 Rank */}
                                <div className="bg-white/80 backdrop-blur rounded-xl px-4 py-2 border border-orange-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies where NDA is the #1 party by seats">
                                    <div className="flex items-center gap-2">
                                        <div className="w-2 h-2 rounded-full bg-gradient-to-br from-orange-500 to-amber-400"></div>
                                        <div className="text-xl font-black text-orange-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_number_one || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-slate-500 mt-0.5">Leading</div>
                                </div>
                                {/* #2 Rank */}
                                <div className="bg-white/80 backdrop-blur rounded-xl px-4 py-2 border border-slate-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies where NDA is 2nd by seats">
                                    <div className="flex items-center gap-2">
                                        <div className="w-2 h-2 rounded-full bg-gradient-to-br from-slate-400 to-slate-500"></div>
                                        <div className="text-xl font-black text-slate-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_second || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-slate-400 mt-0.5">Runner-up</div>
                                </div>
                                {/* Major Presence */}
                                <div className="bg-white/80 backdrop-blur rounded-xl px-4 py-2 border border-yellow-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Major presence: 20%+ vote share">
                                    <div className="flex items-center gap-2">
                                        <div className="w-2 h-2 rounded-full bg-gradient-to-br from-yellow-400 to-yellow-500"></div>
                                        <div className="text-xl font-black text-yellow-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_major || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-yellow-600 mt-0.5">Major (20%+)</div>
                                </div>
                                {/* Minor Presence */}
                                <div className="bg-white/60 backdrop-blur rounded-xl px-3 py-2 border border-amber-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Minor presence: 10-19% vote share">
                                    <div className="text-lg font-black text-amber-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_minor || 0}</div>
                                    <div className="text-[8px] uppercase font-bold text-amber-400 mt-0.5">Minor</div>
                                </div>
                                {/* With Rep */}
                                <div className="bg-white/60 backdrop-blur rounded-xl px-3 py-2 border border-green-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="At least 1 seat won">
                                    <div className="text-lg font-black text-green-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_rep || 0}</div>
                                    <div className="text-[8px] uppercase font-bold text-green-400 mt-0.5">Represented</div>
                                </div>
                                {/* No Rep */}
                                <div className="bg-white/60 backdrop-blur rounded-xl px-3 py-2 border border-red-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Zero seats won">
                                    <div className="text-lg font-black text-red-400 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_no_rep || 0}</div>
                                    <div className="text-[8px] uppercase font-bold text-red-400 mt-0.5">No Seats</div>
                                </div>
                            </div>
                        </div>

                        <div className="w-px bg-gradient-to-b from-transparent via-orange-300/50 to-transparent self-stretch"></div>

                        {/* Ward Performance Section */}
                        <div className="flex flex-col gap-2 min-w-max">
                            <div className="flex items-center gap-1.5 mb-1">
                                <Vote size={12} className="text-orange-500" />
                                <span className="text-[9px] uppercase font-bold text-orange-600 tracking-wider">Ward Results</span>
                            </div>
                            <div className="flex gap-3">
                                {/* Won */}
                                <div className="relative bg-gradient-to-br from-orange-100 to-amber-100 rounded-xl px-4 py-2 border border-orange-300 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group overflow-hidden" title="Wards where NDA candidate won">
                                    <div className="absolute top-0 right-0 w-8 h-8 bg-orange-400/20 rounded-bl-2xl"></div>
                                    <div className="flex items-center gap-2">
                                        <Trophy size={14} className="text-orange-500" />
                                        <div className="text-xl font-black text-orange-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_won || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-orange-500 mt-0.5">Victories</div>
                                </div>
                                {/* 2nd Place */}
                                <div className="bg-white/80 backdrop-blur rounded-xl px-4 py-2 border border-slate-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA came 2nd">
                                    <div className="flex items-center gap-2">
                                        <Medal size={14} className="text-slate-400" />
                                        <div className="text-xl font-black text-slate-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_second || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-slate-400 mt-0.5">2nd Place</div>
                                </div>
                                {/* Close 3rd */}
                                <div className="bg-white/80 backdrop-blur rounded-xl px-4 py-2 border border-amber-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA came 3rd within 5% of winner">
                                    <div className="flex items-center gap-2">
                                        <Target size={14} className="text-amber-400" />
                                        <div className="text-xl font-black text-amber-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_third || 0}</div>
                                    </div>
                                    <div className="text-[9px] uppercase font-bold text-amber-400 mt-0.5">Close 3rd</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </motion.div>

                {/* Content Area */}
                <AnimatePresence mode="wait">
                    <motion.div
                        className="p-6 grid grid-cols-1 lg:grid-cols-2 gap-6"
                        key={selectedDistrict ? 'district' : 'home'}
                        initial={{ opacity: 0, y: 10 }}
                        animate={{ opacity: 1, y: 0 }}
                        exit={{ opacity: 0, y: -10 }}
                        transition={{ duration: 0.3 }}
                    >
                        {/* Local Bodies Panel / District Insights */}
                        {selectedDistrict ? (
                            <div className={`bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden flex flex-col h-[calc(100vh-180px)] ${tier === 'All' ? 'lg:col-span-2' : ''}`}>
                                <div className="flex items-center justify-between p-5 border-b border-slate-100">
                                    <h2 className="text-lg font-black text-rust uppercase tracking-tight">{selectedDistrict.district_name}</h2>
                                    <div className="flex bg-rust/5 p-1 rounded-xl">
                                        {['All', 'Rural', 'Urban', 'AC'].map(t => (
                                            <button
                                                key={t}
                                                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${tier === t ? 'bg-rust text-white shadow-md shadow-rust/20' : 'text-slate-500 hover:text-rust'}`}
                                                onClick={() => setTier(t)}
                                            >
                                                {t === 'All' ? 'Overview' : t}
                                            </button>
                                        ))}
                                    </div>
                                </div>

                                {/* District Insights View (when tier === 'All') - FULL WIDTH TWO COLUMNS */}
                                {tier === 'All' ? (
                                    <div className="flex-1 overflow-y-auto p-5 custom-scrollbar">
                                        <div className="grid grid-cols-1 lg:grid-cols-2 gap-5 h-full">
                                            {/* LEFT COLUMN - NDA Deep Dive */}
                                            <div className="bg-gradient-to-br from-orange-50 to-amber-50 rounded-2xl border border-orange-200 p-5 space-y-4">
                                                {/* NDA Header */}
                                                <div className="flex items-center gap-2 mb-1">
                                                    <div className="w-8 h-8 rounded-lg bg-orange-500 flex items-center justify-center shadow-md">
                                                        <span className="text-white text-xs font-black">NDA</span>
                                                    </div>
                                                    <div>
                                                        <h3 className="text-sm font-black text-orange-700">NDA Deep Dive</h3>
                                                        <p className="text-[10px] text-orange-600/70">Ward-Level Performance Analysis</p>
                                                    </div>
                                                </div>

                                                {/* Won, 2nd Place & Close 3rd */}
                                                <div className="grid grid-cols-3 gap-2">
                                                    <div className="bg-white/80 rounded-xl p-3 text-center border border-orange-100 shadow-sm">
                                                        <div className="text-2xl font-black text-orange-600">{detailedStats?.nda_deep_dive?.seats_won || 0}</div>
                                                        <div className="text-[9px] uppercase font-bold text-orange-500 mt-1">Won</div>
                                                    </div>
                                                    <div className="bg-white/80 rounded-xl p-3 text-center border border-orange-100 shadow-sm">
                                                        <div className="text-2xl font-black text-slate-500">{detailedStats?.nda_deep_dive?.seats_second || 0}</div>
                                                        <div className="text-[9px] uppercase font-bold text-slate-400 mt-1">2nd Place</div>
                                                    </div>
                                                    <div className="bg-white/80 rounded-xl p-3 text-center border border-orange-100 shadow-sm">
                                                        <div className="text-2xl font-black text-amber-500">{detailedStats?.nda_deep_dive?.seats_third || 0}</div>
                                                        <div className="text-[9px] uppercase font-bold text-amber-400 mt-1">Close 3rd</div>
                                                    </div>
                                                </div>

                                                {/* Vote Share Tiers */}
                                                <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                    <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Vote Share Tiers (All Wards)</div>
                                                    <div className="grid grid-cols-4 gap-2 text-center">
                                                        <div className="bg-orange-500 rounded-lg p-2">
                                                            <div className="text-lg font-black text-white">{detailedStats?.nda_deep_dive?.vote_share_50_plus || 0}</div>
                                                            <div className="text-[9px] font-bold text-orange-100">50%+</div>
                                                        </div>
                                                        <div className="bg-orange-400 rounded-lg p-2">
                                                            <div className="text-lg font-black text-white">{detailedStats?.nda_deep_dive?.vote_share_30_49 || 0}</div>
                                                            <div className="text-[9px] font-bold text-orange-100">30-49%</div>
                                                        </div>
                                                        <div className="bg-orange-300 rounded-lg p-2">
                                                            <div className="text-lg font-black text-orange-800">{detailedStats?.nda_deep_dive?.vote_share_20_29 || 0}</div>
                                                            <div className="text-[9px] font-bold text-orange-600">20-29%</div>
                                                        </div>
                                                        <div className="bg-orange-200 rounded-lg p-2">
                                                            <div className="text-lg font-black text-orange-700">{detailedStats?.nda_deep_dive?.vote_share_10_19 || 0}</div>
                                                            <div className="text-[9px] font-bold text-orange-500">10-19%</div>
                                                        </div>
                                                    </div>
                                                    <div className="text-[9px] text-slate-400 mt-2 text-center">
                                                        Out of {detailedStats?.nda_deep_dive?.total_wards || 0} total wards
                                                    </div>
                                                </div>

                                                {/* Local Body Representation */}
                                                <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                    <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Local Body Presence</div>
                                                    <div className="grid grid-cols-3 gap-2 text-center mb-2">
                                                        <div className="bg-orange-100 rounded-lg p-2">
                                                            <div className="text-lg font-black text-orange-600">{detailedStats?.nda_deep_dive?.bodies_number_one || 0}</div>
                                                            <div className="text-[9px] font-bold text-orange-500">#1 Rank</div>
                                                        </div>
                                                        <div className="bg-slate-100 rounded-lg p-2">
                                                            <div className="text-lg font-black text-slate-600">{detailedStats?.nda_deep_dive?.bodies_second || 0}</div>
                                                            <div className="text-[9px] font-bold text-slate-500">#2 Rank</div>
                                                        </div>
                                                        <div className="bg-yellow-100 rounded-lg p-2">
                                                            <div className="text-lg font-black text-yellow-600">{detailedStats?.nda_deep_dive?.bodies_major || 0}</div>
                                                            <div className="text-[9px] font-bold text-yellow-500">Major</div>
                                                        </div>
                                                    </div>
                                                    <div className="grid grid-cols-3 gap-2 text-center">
                                                        <div className="bg-amber-50 rounded-lg p-2">
                                                            <div className="text-lg font-black text-amber-600">{detailedStats?.nda_deep_dive?.bodies_minor || 0}</div>
                                                            <div className="text-[9px] font-bold text-amber-500">Minor</div>
                                                        </div>
                                                        <div className="bg-green-50 rounded-lg p-2">
                                                            <div className="text-lg font-black text-green-600">{detailedStats?.nda_deep_dive?.bodies_rep || 0}</div>
                                                            <div className="text-[9px] font-bold text-green-500">Rep</div>
                                                        </div>
                                                        <div className="bg-red-50 rounded-lg p-2">
                                                            <div className="text-lg font-black text-red-400">{detailedStats?.nda_deep_dive?.bodies_no_rep || 0}</div>
                                                            <div className="text-[9px] font-bold text-red-400">No Rep</div>
                                                        </div>
                                                    </div>
                                                </div>

                                                {/* Competitor Displacement */}
                                                <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                    <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Competitor Displacement</div>
                                                    <div className="grid grid-cols-3 gap-2 text-center">
                                                        <div className="bg-red-50 rounded-lg p-2 border border-red-100">
                                                            <div className="text-lg font-black" style={{ color: ALLIANCES.LDF.color }}>{detailedStats?.nda_deep_dive?.pushed_ldf_out || 0}</div>
                                                            <div className="text-[9px] font-bold text-slate-500">Pushed LDF</div>
                                                        </div>
                                                        <div className="bg-blue-50 rounded-lg p-2 border border-blue-100">
                                                            <div className="text-lg font-black" style={{ color: ALLIANCES.UDF.color }}>{detailedStats?.nda_deep_dive?.pushed_udf_out || 0}</div>
                                                            <div className="text-[9px] font-bold text-slate-500">Pushed UDF</div>
                                                        </div>
                                                        <div className="bg-purple-50 rounded-lg p-2 border border-purple-100">
                                                            <div className="text-lg font-black text-purple-600">{detailedStats?.nda_deep_dive?.three_way_fight || 0}</div>
                                                            <div className="text-[9px] font-bold text-slate-500">3-Way Fight</div>
                                                        </div>
                                                    </div>
                                                    <div className="text-[9px] text-slate-400 mt-2 text-center">
                                                        NDA in top 2 pushing rival to distant 3rd | 3-Way = all within 10%
                                                    </div>
                                                </div>

                                            </div>

                                            {/* RIGHT COLUMN - General Overview */}
                                            <div className="space-y-4">
                                                {/* Vote Share Cards */}
                                                <div>
                                                    <h3 className="text-[10px] uppercase tracking-widest text-rust font-bold mb-3">Vote Share</h3>
                                                    <div className="grid grid-cols-2 gap-2">
                                                        {(() => {
                                                            const totalVotes = Object.values(selectedDistrict.stats || {}).reduce((sum, s) => sum + (s.votes || 0), 0);
                                                            return ['LDF', 'UDF', 'NDA', 'OTH'].map(alliance => {
                                                                const stats = selectedDistrict.stats?.[alliance] || { seats: 0, votes: 0 };
                                                                const voteShare = totalVotes > 0 ? ((stats.votes / totalVotes) * 100).toFixed(1) : 0;
                                                                return (
                                                                    <div key={alliance} className="bg-slate-50 rounded-xl p-3 border border-slate-100">
                                                                        <div className="flex items-center justify-between mb-1">
                                                                            <span className="text-sm font-black" style={{ color: ALLIANCES[alliance]?.color }}>{alliance}</span>
                                                                            <span className="text-sm font-black" style={{ color: ALLIANCES[alliance]?.color }}>{voteShare}%</span>
                                                                        </div>
                                                                        <div className="h-2 bg-slate-200 rounded-full overflow-hidden">
                                                                            <div className="h-full rounded-full" style={{ width: `${voteShare}%`, backgroundColor: ALLIANCES[alliance]?.color }} />
                                                                        </div>
                                                                        <div className="mt-1 text-[10px] text-slate-500">{((stats.votes || 0) / 100000).toFixed(2)}L votes</div>
                                                                    </div>
                                                                );
                                                            });
                                                        })()}
                                                    </div>
                                                </div>

                                                {/* Seat Distribution */}
                                                <div>
                                                    <h3 className="text-[10px] uppercase tracking-widest text-rust font-bold mb-3">Seat Distribution</h3>
                                                    <div className="space-y-2">
                                                        {['LDF', 'UDF', 'NDA', 'OTH'].map(alliance => {
                                                            const stats = selectedDistrict.stats?.[alliance] || { seats: 0 };
                                                            const totalSeats = Object.values(selectedDistrict.stats || {}).reduce((sum, s) => sum + (s.seats || 0), 0);
                                                            const pct = totalSeats > 0 ? ((stats.seats / totalSeats) * 100).toFixed(1) : 0;
                                                            return (
                                                                <div key={alliance} className="flex items-center gap-2">
                                                                    <div className="w-10 text-xs font-black" style={{ color: ALLIANCES[alliance]?.color }}>{alliance}</div>
                                                                    <div className="flex-1 h-5 bg-slate-100 rounded-full overflow-hidden">
                                                                        <div className="h-full rounded-full flex items-center justify-end pr-2" style={{ width: `${pct}%`, backgroundColor: ALLIANCES[alliance]?.color, minWidth: stats.seats > 0 ? '35px' : '0' }}>
                                                                            {stats.seats > 0 && <span className="text-[9px] font-bold text-white">{stats.seats}</span>}
                                                                        </div>
                                                                    </div>
                                                                    <div className="w-10 text-right text-[10px] font-bold text-slate-500">{pct}%</div>
                                                                </div>
                                                            );
                                                        })}
                                                    </div>
                                                </div>

                                                {/* Quick Stats */}
                                                <div className="bg-slate-50 rounded-xl p-4 border border-slate-100">
                                                    <div className="grid grid-cols-3 gap-3 text-center">
                                                        <div>
                                                            <div className="text-lg font-black text-slate-700">{localBodies.length || '—'}</div>
                                                            <div className="text-[9px] uppercase font-bold text-slate-400">Local Bodies</div>
                                                        </div>
                                                        <div>
                                                            <div className="text-lg font-black text-slate-700">{Object.values(selectedDistrict.stats || {}).reduce((sum, s) => sum + (s.seats || 0), 0).toLocaleString()}</div>
                                                            <div className="text-[9px] uppercase font-bold text-slate-400">Total Wards</div>
                                                        </div>
                                                        <div>
                                                            <div className="text-lg font-black text-slate-700">{((Object.values(selectedDistrict.stats || {}).reduce((sum, s) => sum + (s.votes || 0), 0)) / 100000).toFixed(1)}L</div>
                                                            <div className="text-[9px] uppercase font-bold text-slate-400">Total Votes</div>
                                                        </div>
                                                    </div>
                                                </div>

                                                {/* Drill Down Prompt */}
                                                <div className="text-center text-xs text-slate-400">
                                                    Select <span className="font-bold text-rust">Rural</span> or <span className="font-bold text-rust">Urban</span> to view Local Bodies
                                                </div>
                                            </div>
                                        </div>
                                    </div>

                                ) : tier === 'AC' ? (
                                    /* AC Tab - Two Column Layout */
                                    <div className="flex-1 flex gap-4 p-4 overflow-hidden">
                                        {/* Left Column - AC List */}
                                        <div className="flex-1 overflow-y-auto space-y-2 custom-scrollbar">
                                            {districtACs.length === 0 ? (
                                                <div className="text-center text-slate-400 py-8 text-sm">No Assembly Constituencies found</div>
                                            ) : districtACs.map(ac => {
                                                const winColor = ALLIANCES[ac.winning_alliance]?.color || '#6b7280';
                                                const hasData = ac.total_wards > 0;
                                                return (
                                                    <button
                                                        key={ac.ac_code}
                                                        className={`w-full flex flex-col p-4 border rounded-xl transition-all text-left group ${selectedAC?.ac_code === ac.ac_code
                                                            ? 'bg-rust/5 border-rust ring-1 ring-rust/20'
                                                            : 'bg-white border-rust/10 hover:border-rust/30 hover:shadow-md'
                                                            }`}
                                                        onClick={() => setSelectedAC(ac)}
                                                        style={hasData ? { borderLeft: `4px solid ${winColor}` } : {}}
                                                    >
                                                        <div className="flex justify-between items-center mb-2 w-full">
                                                            <div className="flex items-center gap-2">
                                                                <span className="text-xs font-black text-rust bg-rust/10 px-2 py-0.5 rounded">{ac.ac_number}</span>
                                                                <span className="font-semibold text-slate-800 text-sm">{ac.ac_name}</span>
                                                            </div>
                                                            <span className="px-2 py-0.5 bg-slate-100 text-slate-500 rounded-full text-[10px] font-bold">{ac.total_wards} wards</span>
                                                        </div>
                                                        {/* Vote Share Bars */}
                                                        {hasData && (
                                                            <div className="space-y-1.5 w-full">
                                                                {['LDF', 'UDF', 'NDA', 'OTH'].map(a => {
                                                                    const data = ac.alliances?.[a];
                                                                    if (!data || data.vote_share === 0) return null;
                                                                    return (
                                                                        <div key={a} className="flex items-center gap-2">
                                                                            <span className="text-[10px] font-bold w-8" style={{ color: ALLIANCES[a].color }}>{a}</span>
                                                                            <div className="flex-1 h-2 bg-slate-100 rounded-full overflow-hidden">
                                                                                <div className="h-full rounded-full" style={{ width: `${data.vote_share}%`, backgroundColor: ALLIANCES[a].color }} />
                                                                            </div>
                                                                            <span className="text-[10px] font-bold text-slate-600 w-10 text-right">{data.vote_share}%</span>
                                                                            <span className="text-[9px] text-slate-400 w-8">{data.seats}</span>
                                                                        </div>
                                                                    );
                                                                })}
                                                            </div>
                                                        )}
                                                        <div className="mt-2 text-[10px] text-slate-400">{ac.local_body_count} Local Bodies</div>
                                                    </button>
                                                );
                                            })}
                                        </div>

                                        {/* Right Column - AC Overview Card */}
                                        <div className="w-80 flex-shrink-0 overflow-y-auto custom-scrollbar space-y-4">
                                            {/* ACs Won by Alliance */}
                                            <div className="bg-white rounded-xl border border-slate-100 p-4 shadow-sm">
                                                <h3 className="text-[10px] uppercase tracking-widest text-rust font-bold mb-3">ACs Won by Alliance</h3>
                                                <div className="grid grid-cols-2 gap-2">
                                                    {['LDF', 'UDF', 'NDA', 'OTH'].map(a => (
                                                        <div key={a} className="bg-slate-50 rounded-lg p-3 text-center border-l-4" style={{ borderColor: ALLIANCES[a].color }}>
                                                            <div className="text-2xl font-black" style={{ color: ALLIANCES[a].color }}>{acStats?.alliance_wins?.[a] || 0}</div>
                                                            <div className="text-[10px] font-bold text-slate-500 uppercase">{a}</div>
                                                        </div>
                                                    ))}
                                                </div>
                                                <div className="mt-2 text-center text-[10px] text-slate-400">
                                                    Total: {acStats?.total_acs || 0} Assembly Constituencies
                                                </div>
                                            </div>

                                            {/* NDA Performance */}
                                            <div className="bg-gradient-to-br from-orange-50 to-amber-50 rounded-xl border border-orange-200 p-4 shadow-sm">
                                                <div className="flex items-center gap-2 mb-3">
                                                    <div className="w-6 h-6 rounded-lg bg-orange-500 flex items-center justify-center">
                                                        <span className="text-white text-[9px] font-black">NDA</span>
                                                    </div>
                                                    <h3 className="text-xs font-black text-orange-700">AC Performance</h3>
                                                </div>
                                                <div className="space-y-2">
                                                    {/* Won */}
                                                    <div className="bg-white/80 rounded-lg p-3 border border-orange-100 flex justify-between items-center">
                                                        <span className="text-[10px] font-bold text-slate-600 uppercase">NDA Won</span>
                                                        <span className="text-xl font-black text-orange-600">{acStats?.nda_performance?.won || 0}</span>
                                                    </div>
                                                    {/* 2nd Place */}
                                                    <div className="bg-white/80 rounded-lg p-3 border border-slate-200 flex justify-between items-center">
                                                        <span className="text-[10px] font-bold text-slate-600 uppercase">2nd Place</span>
                                                        <span className="text-xl font-black text-slate-500">{acStats?.nda_performance?.second_place || 0}</span>
                                                    </div>
                                                    {/* Close 3rd */}
                                                    <div className="bg-white/80 rounded-lg p-3 border border-amber-200 flex justify-between items-center">
                                                        <span className="text-[10px] font-bold text-slate-600 uppercase">Close 3rd</span>
                                                        <span className="text-xl font-black text-amber-500">{acStats?.nda_performance?.close_third || 0}</span>
                                                    </div>
                                                    {/* 30%+ */}
                                                    <div className="bg-white/80 rounded-lg p-3 border border-orange-100 flex justify-between items-center">
                                                        <span className="text-[10px] font-bold text-slate-600 uppercase">30%+ Vote Share</span>
                                                        <span className="text-xl font-black text-orange-500">{acStats?.nda_performance?.vote_share_30_plus || 0}</span>
                                                    </div>
                                                    {/* 25%+ */}
                                                    <div className="bg-white/80 rounded-lg p-3 border border-yellow-200 flex justify-between items-center">
                                                        <span className="text-[10px] font-bold text-slate-600 uppercase">25%+ Vote Share</span>
                                                        <span className="text-xl font-black text-yellow-600">{acStats?.nda_performance?.vote_share_25_plus || 0}</span>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                ) : (
                                    /* Local Bodies List (when tier is Rural or Urban) */
                                    <div className="flex-1 overflow-y-auto p-4 space-y-2 custom-scrollbar">

                                        {localBodies.length === 0 ? (
                                            <div className="text-center text-slate-400 py-8 text-sm">No {tier.toLowerCase()} local bodies found</div>
                                        ) : localBodies.map(lb => {
                                            const winColor = ALLIANCES[lb.winning_alliance]?.color || '#6b7280';
                                            const hasData = lb.alliance_summary && (lb.alliance_summary.UDF?.seats > 0 || lb.alliance_summary.LDF?.seats > 0 || lb.alliance_summary.NDA?.seats > 0);
                                            return (
                                                <button
                                                    key={lb.lb_code}
                                                    className={`w-full flex flex-col p-4 border rounded-xl transition-all text-left group ${selectedLB?.lb_code === lb.lb_code
                                                        ? 'bg-rust/5 border-rust ring-1 ring-rust/20'
                                                        : 'bg-white border-rust/10 hover:border-rust/30 hover:shadow-md'
                                                        }`}
                                                    onClick={() => setSelectedLB(lb)}
                                                    style={hasData ? { borderLeft: `4px solid ${winColor}` } : {}}
                                                >
                                                    <div className="flex justify-between items-center mb-2 w-full">
                                                        <span className="font-semibold text-slate-800 text-sm">{lb.lb_name}</span>
                                                        <span className="px-2 py-0.5 bg-slate-100 text-slate-500 rounded-full text-[10px] font-bold">{lb.total_wards} wards</span>
                                                    </div>
                                                    {hasData && (
                                                        <div className="flex flex-wrap gap-2 mt-1">
                                                            {['LDF', 'UDF', 'NDA'].map(a => {
                                                                const data = lb.alliance_summary[a];
                                                                if (!data || data.seats === 0) return null;
                                                                return (
                                                                    <div key={a} className="flex items-center gap-1.5 px-2 py-1 rounded bg-slate-50 border border-slate-100">
                                                                        <div className="w-1.5 h-1.5 rounded-full" style={{ backgroundColor: ALLIANCES[a].color }}></div>
                                                                        <span className="text-[10px] font-bold text-slate-700">{a}</span>
                                                                        <span className="text-[10px] font-semibold text-slate-900">{data.seats}</span>
                                                                        <span className="text-[9px] text-slate-400">{data.vote_share}%</span>
                                                                    </div>
                                                                );
                                                            })}
                                                        </div>
                                                    )}
                                                </button>
                                            );
                                        })}
                                    </div>
                                )}
                            </div>

                        ) : (
                            <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-8 h-full overflow-y-auto col-span-1 lg:col-span-2 custom-scrollbar">
                                {/* Hero Section */}
                                <div className="flex items-center gap-6 p-8 bg-white rounded-2xl border-2 border-rust/10 shadow-sm mb-8">
                                    <div className="p-4 bg-rust/10 rounded-2xl"><Vote size={48} className="text-rust" /></div>
                                    <div>
                                        <h1 className="text-3xl font-black text-slate-900 mb-2 tracking-tight">Kerala Local Body Elections <span className="text-rust">2025</span></h1>
                                        <p className="text-slate-500 leading-relaxed">Comprehensive ward-level analysis of Panchayat, Municipality & Corporation results</p>
                                    </div>
                                </div>

                                {/* Alliance Overview - Dynamic OTH included */}
                                <div className="mb-8">
                                    <h3 className="text-xs font-black text-rust uppercase tracking-widest mb-4">Alliance Performance</h3>
                                    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                                        {['LDF', 'UDF', 'NDA', 'OTH'].map((allianceName, idx) => {
                                            const a = detailedStats?.alliances?.[allianceName] || { seats: 0, votes: 0, vote_share: 0 };
                                            return (
                                                <div key={idx} className="bg-white rounded-xl p-6 shadow-sm border border-t-4 hover:-translate-y-1 transition-transform duration-300" style={{ borderTopColor: ALLIANCES[allianceName]?.color || '#6b7280' }}>
                                                    <div className="text-lg font-bold mb-2" style={{ color: ALLIANCES[allianceName]?.color || '#6b7280' }}>
                                                        {allianceName}
                                                    </div>
                                                    <div className="text-4xl font-black text-slate-900 mb-1 leading-none">{a.seats.toLocaleString()}</div>
                                                    <div className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-4">Seats Won</div>
                                                    <div className="h-2 w-full bg-slate-100 rounded-full overflow-hidden mb-2">
                                                        <div className="h-full rounded-full transition-all duration-1000" style={{ width: `${a.vote_share}%`, backgroundColor: ALLIANCES[allianceName]?.color || '#6b7280' }}></div>
                                                    </div>
                                                    <div className="text-sm font-bold text-slate-600">{a.vote_share}% Vote Share</div>
                                                </div>
                                            );
                                        })}
                                    </div>
                                </div>

                                {/* State-Level NDA Deep Dive - Enhanced Design */}
                                <div className="bg-gradient-to-br from-orange-50 via-amber-50 to-orange-100/50 rounded-2xl p-6 border border-orange-200 shadow-lg shadow-orange-100/50">
                                    {/* Header with enhanced styling */}
                                    <div className="flex items-center gap-4 mb-6">
                                        <div className="relative">
                                            <span className="p-4 bg-gradient-to-br from-orange-500 to-amber-500 rounded-2xl shadow-lg shadow-orange-500/30 block">
                                                <Layers size={28} className="text-white" />
                                            </span>
                                            <span className="absolute -top-1 -right-1 w-4 h-4 bg-green-400 rounded-full border-2 border-white animate-pulse"></span>
                                        </div>
                                        <div>
                                            <h3 className="text-xl font-black text-orange-700 tracking-tight">NDA Deep Dive</h3>
                                            <p className="text-sm text-orange-600/70 font-medium">State-Level Performance Analysis</p>
                                        </div>
                                        <div className="ml-auto bg-white/80 backdrop-blur px-5 py-3 rounded-2xl border border-orange-200 shadow-sm">
                                            <div className="flex items-baseline gap-1">
                                                <span className="text-2xl font-black text-orange-600">{detailedStats?.alliances?.NDA?.vote_share || 0}%</span>
                                                <span className="text-xs text-orange-500 font-bold">Vote Share</span>
                                            </div>
                                            <div className="text-[10px] text-slate-500 font-medium">Statewide Performance</div>
                                        </div>
                                    </div>

                                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                                        {/* Left Column - Ward Performance & Vote Share */}
                                        <div className="space-y-4">
                                            {/* Ward Performance - Enhanced */}
                                            <div className="bg-white/90 backdrop-blur rounded-xl p-5 border border-orange-100 shadow-sm hover:shadow-md transition-shadow">
                                                <div className="flex items-center gap-2 mb-4">
                                                    <Vote size={14} className="text-orange-500" />
                                                    <span className="text-xs uppercase font-bold text-slate-600 tracking-wider">Ward Performance</span>
                                                </div>
                                                <div className="grid grid-cols-3 gap-3">
                                                    {/* Won */}
                                                    <div className="bg-gradient-to-br from-orange-100 to-amber-100 rounded-xl p-4 border border-orange-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group relative overflow-hidden" title="Wards where NDA candidate won">
                                                        <div className="absolute top-0 right-0 w-10 h-10 bg-orange-400/20 rounded-bl-3xl"></div>
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <Trophy size={16} className="text-orange-500" />
                                                            <span className="text-2xl font-black text-orange-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_won || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-orange-500">Victories</div>
                                                        <div className="text-[9px] text-slate-400 mt-1">Wards won</div>
                                                    </div>
                                                    {/* 2nd Place */}
                                                    <div className="bg-slate-50 rounded-xl p-4 border border-slate-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA came 2nd">
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <Medal size={16} className="text-slate-400" />
                                                            <span className="text-2xl font-black text-slate-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_second || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-slate-400">Runner-up</div>
                                                        <div className="text-[9px] text-slate-400 mt-1">2nd position</div>
                                                    </div>
                                                    {/* Close 3rd */}
                                                    <div className="bg-amber-50 rounded-xl p-4 border border-amber-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA came 3rd within 5% of winner">
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <Target size={16} className="text-amber-400" />
                                                            <span className="text-2xl font-black text-amber-500 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.seats_third || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-amber-400">Close 3rd</div>
                                                        <div className="text-[9px] text-slate-400 mt-1">Within striking</div>
                                                    </div>
                                                </div>
                                            </div>

                                            {/* Vote Share Tiers - Bar Chart */}
                                            <div className="bg-white/90 backdrop-blur rounded-xl p-5 border border-orange-100 shadow-sm hover:shadow-md transition-shadow">
                                                <div className="flex items-center gap-2 mb-4">
                                                    <ChevronUp size={14} className="text-orange-500" />
                                                    <span className="text-xs uppercase font-bold text-slate-600 tracking-wider">Vote Share Distribution</span>
                                                    <span className="text-[9px] text-slate-400 ml-auto">Wards by NDA vote %</span>
                                                </div>
                                                <div className="space-y-3">
                                                    {/* 50%+ Dominant */}
                                                    {(() => {
                                                        const totalWards = detailedStats?.nda_deep_dive?.total_wards || 1;
                                                        const val = detailedStats?.nda_deep_dive?.vote_share_50_plus || 0;
                                                        const pct = ((val / totalWards) * 100).toFixed(1);
                                                        return (
                                                            <div className="group cursor-default" title={`${val} wards with 50%+ NDA vote share`}>
                                                                <div className="flex items-center justify-between mb-1">
                                                                    <div className="flex items-center gap-2">
                                                                        <span className="text-[10px] font-bold text-orange-600 w-12">50%+</span>
                                                                        <span className="text-[9px] text-slate-400">Dominant</span>
                                                                    </div>
                                                                    <span className="text-sm font-black text-orange-600">{val}</span>
                                                                </div>
                                                                <div className="h-4 bg-slate-100 rounded-full overflow-hidden">
                                                                    <div className="h-full bg-gradient-to-r from-orange-500 to-orange-600 rounded-full transition-all duration-500 group-hover:shadow-md" style={{ width: `${Math.max(pct, val > 0 ? 3 : 0)}%` }}></div>
                                                                </div>
                                                            </div>
                                                        );
                                                    })()}
                                                    {/* 30-49% Strong */}
                                                    {(() => {
                                                        const totalWards = detailedStats?.nda_deep_dive?.total_wards || 1;
                                                        const val = detailedStats?.nda_deep_dive?.vote_share_30_49 || 0;
                                                        const pct = ((val / totalWards) * 100).toFixed(1);
                                                        return (
                                                            <div className="group cursor-default" title={`${val} wards with 30-49% NDA vote share`}>
                                                                <div className="flex items-center justify-between mb-1">
                                                                    <div className="flex items-center gap-2">
                                                                        <span className="text-[10px] font-bold text-orange-500 w-12">30-49%</span>
                                                                        <span className="text-[9px] text-slate-400">Strong</span>
                                                                    </div>
                                                                    <span className="text-sm font-black text-orange-500">{val}</span>
                                                                </div>
                                                                <div className="h-4 bg-slate-100 rounded-full overflow-hidden">
                                                                    <div className="h-full bg-gradient-to-r from-orange-400 to-orange-500 rounded-full transition-all duration-500 group-hover:shadow-md" style={{ width: `${Math.max(pct, val > 0 ? 3 : 0)}%` }}></div>
                                                                </div>
                                                            </div>
                                                        );
                                                    })()}
                                                    {/* 20-29% Competitive */}
                                                    {(() => {
                                                        const totalWards = detailedStats?.nda_deep_dive?.total_wards || 1;
                                                        const val = detailedStats?.nda_deep_dive?.vote_share_20_29 || 0;
                                                        const pct = ((val / totalWards) * 100).toFixed(1);
                                                        return (
                                                            <div className="group cursor-default" title={`${val} wards with 20-29% NDA vote share`}>
                                                                <div className="flex items-center justify-between mb-1">
                                                                    <div className="flex items-center gap-2">
                                                                        <span className="text-[10px] font-bold text-amber-500 w-12">20-29%</span>
                                                                        <span className="text-[9px] text-slate-400">Competitive</span>
                                                                    </div>
                                                                    <span className="text-sm font-black text-amber-500">{val}</span>
                                                                </div>
                                                                <div className="h-4 bg-slate-100 rounded-full overflow-hidden">
                                                                    <div className="h-full bg-gradient-to-r from-amber-300 to-amber-400 rounded-full transition-all duration-500 group-hover:shadow-md" style={{ width: `${Math.max(pct, val > 0 ? 3 : 0)}%` }}></div>
                                                                </div>
                                                            </div>
                                                        );
                                                    })()}
                                                    {/* 10-19% Building */}
                                                    {(() => {
                                                        const totalWards = detailedStats?.nda_deep_dive?.total_wards || 1;
                                                        const val = detailedStats?.nda_deep_dive?.vote_share_10_19 || 0;
                                                        const pct = ((val / totalWards) * 100).toFixed(1);
                                                        return (
                                                            <div className="group cursor-default" title={`${val} wards with 10-19% NDA vote share`}>
                                                                <div className="flex items-center justify-between mb-1">
                                                                    <div className="flex items-center gap-2">
                                                                        <span className="text-[10px] font-bold text-amber-400 w-12">10-19%</span>
                                                                        <span className="text-[9px] text-slate-400">Building</span>
                                                                    </div>
                                                                    <span className="text-sm font-black text-amber-400">{val}</span>
                                                                </div>
                                                                <div className="h-4 bg-slate-100 rounded-full overflow-hidden">
                                                                    <div className="h-full bg-gradient-to-r from-amber-200 to-amber-300 rounded-full transition-all duration-500 group-hover:shadow-md" style={{ width: `${Math.max(pct, val > 0 ? 3 : 0)}%` }}></div>
                                                                </div>
                                                            </div>
                                                        );
                                                    })()}
                                                </div>
                                                <div className="mt-3 pt-3 border-t border-slate-100 text-center">
                                                    <span className="text-[9px] text-slate-400">Total: <span className="font-bold text-slate-600">{detailedStats?.nda_deep_dive?.total_wards || 0}</span> wards analyzed</span>
                                                </div>
                                            </div>

                                            {/* Competitor Displacement - Enhanced */}
                                            <div className="bg-white/90 backdrop-blur rounded-xl p-5 border border-orange-100 shadow-sm hover:shadow-md transition-shadow">
                                                <div className="flex items-center gap-2 mb-4">
                                                    <Users size={14} className="text-orange-500" />
                                                    <span className="text-xs uppercase font-bold text-slate-600 tracking-wider">Competitive Impact</span>
                                                </div>
                                                <div className="grid grid-cols-3 gap-3">
                                                    <div className="bg-gradient-to-br from-red-50 to-red-100/50 rounded-xl p-3 border border-red-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA pushed LDF to 3rd place">
                                                        <div className="flex items-center gap-1.5 mb-1">
                                                            <div className="w-2 h-2 rounded-full" style={{ backgroundColor: ALLIANCES.LDF.color }}></div>
                                                            <span className="text-lg font-black" style={{ color: ALLIANCES.LDF.color }}>{detailedStats?.nda_deep_dive?.pushed_ldf_out || 0}</span>
                                                        </div>
                                                        <div className="text-[9px] font-bold text-slate-500">Displaced LDF</div>
                                                        <div className="text-[8px] text-slate-400">to 3rd place</div>
                                                    </div>
                                                    <div className="bg-gradient-to-br from-blue-50 to-blue-100/50 rounded-xl p-3 border border-blue-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where NDA pushed UDF to 3rd place">
                                                        <div className="flex items-center gap-1.5 mb-1">
                                                            <div className="w-2 h-2 rounded-full" style={{ backgroundColor: ALLIANCES.UDF.color }}></div>
                                                            <span className="text-lg font-black" style={{ color: ALLIANCES.UDF.color }}>{detailedStats?.nda_deep_dive?.pushed_udf_out || 0}</span>
                                                        </div>
                                                        <div className="text-[9px] font-bold text-slate-500">Displaced UDF</div>
                                                        <div className="text-[8px] text-slate-400">to 3rd place</div>
                                                    </div>
                                                    <div className="bg-gradient-to-br from-purple-50 to-purple-100/50 rounded-xl p-3 border border-purple-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Wards where all 3 alliances within 10% of each other">
                                                        <div className="flex items-center gap-1.5 mb-1">
                                                            <Swords size={14} className="text-purple-500" />
                                                            <span className="text-lg font-black text-purple-600">{detailedStats?.nda_deep_dive?.three_way_fight || 0}</span>
                                                        </div>
                                                        <div className="text-[9px] font-bold text-slate-500">3-Way Fight</div>
                                                        <div className="text-[8px] text-slate-400">All close</div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>

                                        {/* Right Column - Local Body Presence */}
                                        <div className="space-y-4">
                                            {/* Local Body Presence - Enhanced */}
                                            <div className="bg-white/90 backdrop-blur rounded-xl p-5 border border-orange-100 shadow-sm hover:shadow-md transition-shadow">
                                                <div className="flex items-center gap-2 mb-4">
                                                    <Map size={14} className="text-orange-500" />
                                                    <span className="text-xs uppercase font-bold text-slate-600 tracking-wider">Local Body Presence</span>
                                                </div>
                                                {/* Top tier - Leading positions */}
                                                <div className="grid grid-cols-3 gap-3 mb-3">
                                                    <div className="bg-gradient-to-br from-orange-100 to-amber-100 rounded-xl p-4 border border-orange-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group relative overflow-hidden" title="Local bodies where NDA is #1 by seats">
                                                        <Award size={32} className="absolute top-1 right-1 text-orange-300 opacity-20" />
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <div className="w-2.5 h-2.5 rounded-full bg-gradient-to-br from-orange-500 to-amber-400"></div>
                                                            <span className="text-2xl font-black text-orange-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_number_one || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-orange-500">Leading</div>
                                                        <div className="text-[9px] text-slate-400">#1 by seats</div>
                                                    </div>
                                                    <div className="bg-slate-50 rounded-xl p-4 border border-slate-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies where NDA is #2 by seats">
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <div className="w-2.5 h-2.5 rounded-full bg-gradient-to-br from-slate-400 to-slate-500"></div>
                                                            <span className="text-2xl font-black text-slate-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_second || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-slate-500">Runner-up</div>
                                                        <div className="text-[9px] text-slate-400">#2 by seats</div>
                                                    </div>
                                                    <div className="bg-yellow-50 rounded-xl p-4 border border-yellow-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies with 20%+ vote share">
                                                        <div className="flex items-center gap-2 mb-1">
                                                            <div className="w-2.5 h-2.5 rounded-full bg-gradient-to-br from-yellow-400 to-yellow-500"></div>
                                                            <span className="text-2xl font-black text-yellow-600 group-hover:scale-105 transition-transform">{detailedStats?.nda_deep_dive?.bodies_major || 0}</span>
                                                        </div>
                                                        <div className="text-[10px] uppercase font-bold text-yellow-500">Major</div>
                                                        <div className="text-[9px] text-slate-400">20%+ votes</div>
                                                    </div>
                                                </div>
                                                {/* Lower tier - Other positions */}
                                                <div className="grid grid-cols-3 gap-3">
                                                    <div className="bg-amber-50/50 rounded-xl p-3 border border-amber-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies with 10-19% vote share">
                                                        <span className="text-xl font-black text-amber-600 group-hover:scale-105 transition-transform block">{detailedStats?.nda_deep_dive?.bodies_minor || 0}</span>
                                                        <div className="text-[9px] uppercase font-bold text-amber-500">Minor</div>
                                                        <div className="text-[8px] text-slate-400">10-19%</div>
                                                    </div>
                                                    <div className="bg-green-50/50 rounded-xl p-3 border border-green-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies with at least 1 seat won">
                                                        <span className="text-xl font-black text-green-600 group-hover:scale-105 transition-transform block">{detailedStats?.nda_deep_dive?.bodies_rep || 0}</span>
                                                        <div className="text-[9px] uppercase font-bold text-green-500">Represented</div>
                                                        <div className="text-[8px] text-slate-400">1+ seat</div>
                                                    </div>
                                                    <div className="bg-red-50/50 rounded-xl p-3 border border-red-100 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all cursor-default group" title="Local bodies with zero seats won">
                                                        <span className="text-xl font-black text-red-400 group-hover:scale-105 transition-transform block">{detailedStats?.nda_deep_dive?.bodies_no_rep || 0}</span>
                                                        <div className="text-[9px] uppercase font-bold text-red-400">No Seats</div>
                                                        <div className="text-[8px] text-slate-400">0 won</div>
                                                    </div>
                                                </div>
                                            </div>

                                            {/* Summary Stats - Enhanced */}
                                            <div className="bg-gradient-to-br from-white/90 to-orange-50/50 backdrop-blur rounded-xl p-5 border border-orange-100 shadow-sm hover:shadow-md transition-shadow">
                                                <div className="flex items-center gap-2 mb-4">
                                                    <Layers size={14} className="text-orange-500" />
                                                    <span className="text-xs uppercase font-bold text-slate-600 tracking-wider">Summary</span>
                                                </div>
                                                <div className="grid grid-cols-2 gap-4">
                                                    <div className="bg-white/80 rounded-xl p-4 border border-orange-100 text-center hover:shadow-md hover:-translate-y-0.5 transition-all">
                                                        <div className="text-3xl font-black text-orange-600">{detailedStats?.nda_deep_dive?.total_wards || 0}</div>
                                                        <div className="text-[10px] font-bold text-slate-500 uppercase mt-1">Total Wards</div>
                                                        <div className="text-[9px] text-slate-400">Analyzed</div>
                                                    </div>
                                                    <div className="bg-white/80 rounded-xl p-4 border border-orange-100 text-center hover:shadow-md hover:-translate-y-0.5 transition-all">
                                                        <div className="text-3xl font-black text-orange-600">{detailedStats?.alliances?.NDA?.seats || 0}</div>
                                                        <div className="text-[10px] font-bold text-slate-500 uppercase mt-1">Seats Won</div>
                                                        <div className="text-[9px] text-slate-400">Statewide</div>
                                                    </div>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        )
                        }


                        {/* Results Panel - Only show when not in Overview mode */}
                        {
                            tier !== 'All' && selectedLB && lbResults.length > 0 && (() => {
                                // Compute alliance summary with new attributed_to structure
                                const allianceSummary = {};

                                // First pass - process all regular parties
                                lbResults.forEach(result => {
                                    // Skip IND for now, handle separately
                                    if (result.party_code === 'IND') return;

                                    const alliance = getPartyAlliance(result.party_code);
                                    const partyLabel = result.party_code;

                                    if (!allianceSummary[alliance]) {
                                        allianceSummary[alliance] = { seats: 0, votes: 0, parties: {} };
                                    }
                                    allianceSummary[alliance].seats += result.seats_won || 0;
                                    allianceSummary[alliance].votes += result.total_votes || 0;

                                    if (!allianceSummary[alliance].parties[partyLabel]) {
                                        allianceSummary[alliance].parties[partyLabel] = { seats: 0, votes: 0 };
                                    }
                                    allianceSummary[alliance].parties[partyLabel].seats += result.seats_won || 0;
                                    allianceSummary[alliance].parties[partyLabel].votes += result.total_votes || 0;
                                });

                                // Second pass - handle IND with attributed_to
                                const indResult = lbResults.find(r => r.party_code === 'IND');
                                if (indResult) {
                                    // Add non-attributed IND seats/votes to OTH
                                    const attributedSeats = indResult.attributed_to
                                        ? Object.values(indResult.attributed_to).reduce((sum, a) => sum + (a.seats || 0), 0)
                                        : 0;
                                    const attributedVotes = indResult.attributed_to
                                        ? Object.values(indResult.attributed_to).reduce((sum, a) => sum + (a.votes || 0), 0)
                                        : 0;

                                    const unattributedSeats = (indResult.seats_won || 0) - attributedSeats;
                                    const unattributedVotes = (indResult.total_votes || 0) - attributedVotes;

                                    // Add unattributed INDs to OTH
                                    if (unattributedSeats > 0 || unattributedVotes > 0) {
                                        if (!allianceSummary['OTH']) {
                                            allianceSummary['OTH'] = { seats: 0, votes: 0, parties: {} };
                                        }
                                        allianceSummary['OTH'].seats += unattributedSeats;
                                        allianceSummary['OTH'].votes += unattributedVotes;
                                        if (!allianceSummary['OTH'].parties['IND']) {
                                            allianceSummary['OTH'].parties['IND'] = { seats: 0, votes: 0 };
                                        }
                                        allianceSummary['OTH'].parties['IND'].seats += unattributedSeats;
                                        allianceSummary['OTH'].parties['IND'].votes += unattributedVotes;
                                    }

                                    // Add attributed INDs to their respective alliances
                                    if (indResult.attributed_to) {
                                        Object.entries(indResult.attributed_to).forEach(([alliance, data]) => {
                                            if (!allianceSummary[alliance]) {
                                                allianceSummary[alliance] = { seats: 0, votes: 0, parties: {} };
                                            }
                                            allianceSummary[alliance].seats += data.seats || 0;
                                            allianceSummary[alliance].votes += data.votes || 0;

                                            // Add as IND* to show it's attributed
                                            if (!allianceSummary[alliance].parties['IND*']) {
                                                allianceSummary[alliance].parties['IND*'] = { seats: 0, votes: 0 };
                                            }
                                            allianceSummary[alliance].parties['IND*'].seats += data.seats || 0;
                                            allianceSummary[alliance].parties['IND*'].votes += data.votes || 0;
                                        });
                                    }
                                }

                                const allianceOrder = ['LDF', 'UDF', 'NDA', 'OTH'];
                                const allianceData = allianceOrder
                                    .filter(a => allianceSummary[a])
                                    .map(name => ({ name, ...allianceSummary[name] }));

                                const totalSeats = allianceData.reduce((sum, a) => sum + a.seats, 0);
                                const totalVotes = allianceData.reduce((sum, a) => sum + a.votes, 0);

                                return (
                                    <div className="panel results-panel">
                                        <div className="flex items-center justify-between p-5 border-b border-rust/10">
                                            <h2 className="text-lg font-black text-rust uppercase tracking-tight">{selectedLB.lb_name} Results</h2>
                                            <div className="flex bg-rust/5 p-1 rounded-xl">
                                                <button className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${viewMode === 'summary' ? 'bg-rust text-white shadow-md shadow-rust/20' : 'text-slate-500 hover:text-rust'}`} onClick={() => setViewMode('summary')}>Summary</button>
                                                <button className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${viewMode === 'wards' ? 'bg-rust text-white shadow-md shadow-rust/20' : 'text-slate-500 hover:text-rust'}`} onClick={() => setViewMode('wards')}>Wards</button>
                                                <button className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all ${viewMode === 'nda' ? 'bg-orange-500 text-white shadow-md shadow-orange-500/20' : 'text-orange-500 hover:text-orange-600'}`} onClick={() => setViewMode('nda')}>NDA</button>
                                            </div>
                                        </div>

                                        {viewMode === 'summary' && (() => {
                                            // Prepare chart data - each alliance is a category, parties are stacked
                                            const allParties = new Set();
                                            allianceData.forEach(a => Object.keys(a.parties).forEach(p => allParties.add(p)));

                                            const chartData = allianceData.map(alliance => {
                                                const data = { name: alliance.name === 'OTH' ? 'Others' : alliance.name };
                                                Object.entries(alliance.parties).forEach(([party, pData]) => {
                                                    data[party] = pData.seats;
                                                });
                                                return data;
                                            });

                                            // Get all party codes for stacked bars
                                            const partyList = [...allParties];

                                            return (
                                                <div className="flex-1 overflow-y-auto p-6 space-y-6 custom-scrollbar">
                                                    {/* Stacked Bar Chart */}
                                                    <div className="bg-white rounded-2xl p-6 border-2 border-rust/10 shadow-sm">
                                                        <h3 className="text-xs font-black text-rust uppercase tracking-widest mb-4">Vote Share Analysis</h3>
                                                        <ResponsiveContainer width="100%" height={280}>
                                                            <BarChart data={chartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                                                                {/* No Grid as per "Infographic" style */}
                                                                <XAxis
                                                                    dataKey="name"
                                                                    stroke="#9ca3af"
                                                                    fontSize={11}
                                                                    tickLine={false}
                                                                    axisLine={false}
                                                                    dy={10}
                                                                    fontWeight={600}
                                                                />
                                                                <YAxis
                                                                    stroke="#9ca3af"
                                                                    fontSize={11}
                                                                    tickLine={false}
                                                                    axisLine={false}
                                                                    dx={-10}
                                                                />
                                                                <Tooltip
                                                                    cursor={{ fill: '#FAF7F2' }}
                                                                    contentStyle={{
                                                                        backgroundColor: '#fff',
                                                                        border: '1px solid #e2e8f0',
                                                                        borderRadius: '12px',
                                                                        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)'
                                                                    }}
                                                                />
                                                                {partyList.map((party, idx) => (
                                                                    <Bar
                                                                        key={party}
                                                                        dataKey={party}
                                                                        stackId="a"
                                                                        fill={getPartyColor(party)}
                                                                        name={party}
                                                                        radius={idx === partyList.length - 1 ? [6, 6, 0, 0] : [0, 0, 0, 0]}
                                                                        barSize={40}
                                                                    />
                                                                ))}
                                                            </BarChart>
                                                        </ResponsiveContainer>
                                                    </div>

                                                    {/* Alliance Summary Cards */}
                                                    <div className="grid grid-cols-1 gap-4">
                                                        {allianceData.map((alliance, idx) => {
                                                            const voteShare = totalVotes > 0 ? (alliance.votes / totalVotes * 100).toFixed(1) : 0;
                                                            return (
                                                                <div key={idx} className="flex flex-col sm:flex-row items-start sm:items-center justify-between p-5 bg-white rounded-2xl border border-rust/10 shadow-sm hover:border-rust hover:shadow-md transition-all group" style={{ borderLeft: `6px solid ${ALLIANCES[alliance.name]?.color || '#6b7280'}` }}>
                                                                    <div className="flex-1 mb-3 sm:mb-0">
                                                                        <span className="text-xl font-black block mb-2" style={{ color: ALLIANCES[alliance.name]?.color || '#6b7280' }}>
                                                                            {alliance.name === 'OTH' ? 'Others' : alliance.name}
                                                                        </span>
                                                                        <div className="flex flex-wrap gap-2">
                                                                            {Object.entries(alliance.parties)
                                                                                .sort((a, b) => b[1].seats - a[1].seats)
                                                                                .slice(0, 4)
                                                                                .map(([code, data], pidx) => (
                                                                                    <span key={pidx} className="px-2 py-0.5 rounded-lg text-[10px] font-bold flex items-center gap-1" style={{ backgroundColor: `${getPartyColor(code)}15`, color: getPartyColor(code) }}>
                                                                                        {code} <span className="opacity-60 text-slate-900 border-l border-current pl-1 ml-0.5">{data.seats}</span>
                                                                                    </span>
                                                                                ))}
                                                                        </div>
                                                                    </div>
                                                                    <div className="flex gap-8 w-full sm:w-auto">
                                                                        <div className="flex flex-col items-center">
                                                                            <span className="text-2xl font-black text-slate-800 leading-none group-hover:scale-110 transition-transform">{alliance.seats}</span>
                                                                            <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">Seats</span>
                                                                        </div>
                                                                        <div className="flex flex-col items-center">
                                                                            <span className="text-xl font-black text-slate-800 leading-none">{(alliance.votes / 1000).toFixed(1)}K</span>
                                                                            <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">Votes</span>
                                                                        </div>
                                                                        <div className="flex flex-col items-center">
                                                                            <span className="text-xl font-black text-slate-800 leading-none">{voteShare}%</span>
                                                                            <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">Share</span>
                                                                        </div>
                                                                    </div>
                                                                </div>
                                                            );
                                                        })}
                                                    </div>
                                                </div>
                                            );
                                        })()}

                                        {viewMode === 'wards' && (
                                            <div className="flex-1 overflow-y-auto p-4 custom-scrollbar">
                                                <div className="space-y-2">
                                                    {wardResults.map((ward, idx) => {
                                                        const winner = ward.winner || { name: 'Unknown', party: 'UNK', vote_share: 0, is_attributed: false };
                                                        const nda = ward.nda;
                                                        const isExpanded = expandedWard === ward.ward_code;
                                                        const winnerAlliance = getPartyAlliance(winner.party);

                                                        // Determine Display Color: Attributed alliance overrides party color
                                                        let borderLeftColor = ALLIANCES[winnerAlliance]?.color || PARTY_COLORS[winner.party] || '#6b7280';
                                                        if (winner.is_attributed && winner.alliance) {
                                                            borderLeftColor = ALLIANCES[winner.alliance]?.color || borderLeftColor;
                                                        }

                                                        return (
                                                            <div key={idx} className={`border rounded-xl transition-all duration-200 overflow-hidden ${isExpanded ? 'bg-rust/5 shadow-md border-rust ring-1 ring-rust/20' : 'bg-white border-rust/10'}`}>
                                                                <button
                                                                    className="w-full flex items-center justify-between p-3"
                                                                    onClick={() => handleWardClick(ward)}
                                                                    style={{ borderLeft: `4px solid ${borderLeftColor}` }}
                                                                >
                                                                    {/* Left: Winner Info */}
                                                                    <div className="flex flex-col items-start gap-1">
                                                                        <div className="flex items-center gap-2">
                                                                            {/* Ward Name & Number */}
                                                                            <span className="font-bold text-slate-800 text-sm">{ward.ward_name}</span>
                                                                            {ward.ward_name !== `Ward ${ward.ward_number}` &&
                                                                                <span className="text-[10px] text-slate-400 font-medium">#{ward.ward_number}</span>
                                                                            }
                                                                        </div>

                                                                        <div className="flex items-center gap-2">
                                                                            <span className="px-1.5 py-0.5 rounded text-[10px] font-bold bg-slate-100 text-slate-600 border border-slate-200">
                                                                                {winner.party}
                                                                            </span>
                                                                            {winner.is_attributed && (
                                                                                <span className="text-[9px] font-bold text-white px-1.5 py-0.5 rounded-full" style={{ backgroundColor: borderLeftColor }}>
                                                                                    Support: {winner.alliance}
                                                                                </span>
                                                                            )}
                                                                        </div>
                                                                        <span className="text-xs text-slate-500 font-medium truncate max-w-[140px]" title={winner.name}>{winner.name}</span>
                                                                    </div>

                                                                    {/* Right: NDA Performance */}
                                                                    <div className="flex items-center gap-4">
                                                                        <div className="flex flex-col items-end">
                                                                            {nda ? (
                                                                                <>
                                                                                    <span className={`text-xs font-black ${nda.is_attributed ? 'text-orange-600' : 'text-slate-700'}`}>
                                                                                        {nda.party}
                                                                                        {nda.is_attributed && " (Ind)"}
                                                                                    </span>
                                                                                    <div className="flex items-center gap-1">
                                                                                        <span className="text-[10px] font-bold text-slate-400">Share</span>
                                                                                        <span className="text-sm font-bold text-slate-700">{nda.vote_share}%</span>
                                                                                    </div>
                                                                                    {!ward.winner && <span className="text-[9px] text-slate-400">Winner</span>}
                                                                                </>
                                                                            ) : (
                                                                                <span className="text-[10px] font-medium text-slate-300 italic">No NDA</span>
                                                                            )}
                                                                        </div>

                                                                        <span className="text-rust">{isExpanded ? <ChevronUp size={16} /> : <ChevronDown size={16} />}</span>
                                                                    </div>
                                                                </button>

                                                                {isExpanded && (
                                                                    <div className="px-4 pb-4 bg-white/50 border-t border-rust/10">
                                                                        {wardCandidates.length > 0 ? (
                                                                            <div className="overflow-x-auto mt-3">
                                                                                <table className="w-full text-sm">
                                                                                    <thead>
                                                                                        <tr className="text-left text-xs font-black text-rust uppercase tracking-wider border-b border-rust/10">
                                                                                            <th className="pb-2 pl-2">#</th>
                                                                                            <th className="pb-2">Candidate</th>
                                                                                            <th className="pb-2">Party</th>
                                                                                            <th className="pb-2 text-right">Votes</th>
                                                                                            <th className="pb-2 text-right">%</th>
                                                                                        </tr>
                                                                                    </thead>
                                                                                    <tbody className="divide-y divide-rust/5">
                                                                                        {wardCandidates.map((candidate, cidx) => {
                                                                                            const candPct = ward.total_votes > 0 ? ((candidate.votes / ward.total_votes) * 100).toFixed(1) : 0;
                                                                                            return (
                                                                                                <tr key={cidx} className={`${candidate.is_winner ? 'bg-rust/5 font-bold' : ''}`}>
                                                                                                    <td className="py-2 pl-2 text-slate-500 font-medium">{candidate.rank || cidx + 1}</td>
                                                                                                    <td className="py-2 text-slate-800">{candidate.candidate_name_english}</td>
                                                                                                    <td className="py-2">
                                                                                                        <span className="px-1.5 py-0.5 rounded text-[10px] font-bold text-white opacity-90" style={{ backgroundColor: PARTY_COLORS[candidate.party_code] || '#666' }}>
                                                                                                            {candidate.party_code}
                                                                                                        </span>
                                                                                                    </td>
                                                                                                    <td className="py-2 text-right font-mono text-slate-600">{candidate.votes?.toLocaleString()}</td>
                                                                                                    <td className="py-2 text-right text-slate-500 font-medium">{candPct}%</td>
                                                                                                </tr>
                                                                                            );
                                                                                        })}
                                                                                    </tbody>
                                                                                </table>
                                                                            </div>
                                                                        ) : (
                                                                            <div className="py-6 text-center text-slate-400 text-sm italic">Loading candidates...</div>
                                                                        )}
                                                                    </div>
                                                                )}
                                                            </div>
                                                        );
                                                    })}
                                                </div>
                                            </div>
                                        )}

                                        {/* NDA Deep Dive View */}
                                        {viewMode === 'nda' && (
                                            <div className="flex-1 overflow-y-auto p-6 space-y-4 custom-scrollbar bg-gradient-to-br from-orange-50 to-amber-50">
                                                {/* Header */}
                                                <div className="flex items-center gap-3 mb-4">
                                                    <span className="p-2 bg-orange-500 rounded-lg"><span className="text-white text-xs font-black">NDA</span></span>
                                                    <div>
                                                        <h3 className="text-sm font-black text-orange-700">NDA Deep Dive</h3>
                                                        <p className="text-[10px] text-orange-600/70">Ward-Level Performance in {selectedLB?.lb_name}</p>
                                                    </div>
                                                    {lbNdaStats && (
                                                        <div className="ml-auto bg-orange-100 px-3 py-1 rounded-full">
                                                            <span className="text-sm font-black text-orange-600">{lbNdaStats.nda_vote_share}%</span>
                                                            <span className="text-[9px] text-orange-500 ml-1">Vote Share</span>
                                                        </div>
                                                    )}
                                                </div>

                                                {!lbNdaStats ? (
                                                    <div className="text-center py-8 text-slate-400">Loading NDA stats...</div>
                                                ) : (
                                                    <>
                                                        {/* Won, 2nd, Close 3rd */}
                                                        <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                            <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Ward Performance</div>
                                                            <div className="grid grid-cols-3 gap-3 text-center">
                                                                <div className="bg-orange-100 rounded-lg p-3">
                                                                    <div className="text-2xl font-black text-orange-600">{lbNdaStats.seats_won || 0}</div>
                                                                    <div className="text-[9px] uppercase font-bold text-orange-500">Won</div>
                                                                </div>
                                                                <div className="bg-slate-100 rounded-lg p-3">
                                                                    <div className="text-2xl font-black text-slate-500">{lbNdaStats.seats_second || 0}</div>
                                                                    <div className="text-[9px] uppercase font-bold text-slate-400">2nd Place</div>
                                                                </div>
                                                                <div className="bg-amber-100 rounded-lg p-3">
                                                                    <div className="text-2xl font-black text-amber-500">{lbNdaStats.seats_third || 0}</div>
                                                                    <div className="text-[9px] uppercase font-bold text-amber-400">Close 3rd</div>
                                                                </div>
                                                            </div>
                                                        </div>

                                                        {/* Vote Share Tiers */}
                                                        <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                            <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Vote Share Tiers</div>
                                                            <div className="grid grid-cols-4 gap-2 text-center">
                                                                <div className="bg-orange-500 rounded-lg p-2">
                                                                    <div className="text-lg font-black text-white">{lbNdaStats.vote_share_50_plus || 0}</div>
                                                                    <div className="text-[9px] font-bold text-orange-100">50%+</div>
                                                                </div>
                                                                <div className="bg-orange-400 rounded-lg p-2">
                                                                    <div className="text-lg font-black text-white">{lbNdaStats.vote_share_30_49 || 0}</div>
                                                                    <div className="text-[9px] font-bold text-orange-100">30-49%</div>
                                                                </div>
                                                                <div className="bg-orange-300 rounded-lg p-2">
                                                                    <div className="text-lg font-black text-orange-800">{lbNdaStats.vote_share_20_29 || 0}</div>
                                                                    <div className="text-[9px] font-bold text-orange-600">20-29%</div>
                                                                </div>
                                                                <div className="bg-orange-200 rounded-lg p-2">
                                                                    <div className="text-lg font-black text-orange-700">{lbNdaStats.vote_share_10_19 || 0}</div>
                                                                    <div className="text-[9px] font-bold text-orange-500">10-19%</div>
                                                                </div>
                                                            </div>
                                                        </div>

                                                        {/* Competitor Displacement */}
                                                        <div className="bg-white/80 rounded-xl p-4 border border-orange-100 shadow-sm">
                                                            <div className="text-[10px] uppercase font-bold text-slate-600 mb-3">Competitor Displacement</div>
                                                            <div className="grid grid-cols-3 gap-2 text-center">
                                                                <div className="bg-red-50 rounded-lg p-2 border border-red-100">
                                                                    <div className="text-lg font-black" style={{ color: ALLIANCES.LDF.color }}>{lbNdaStats.pushed_ldf_out || 0}</div>
                                                                    <div className="text-[9px] font-bold text-slate-500">Pushed LDF</div>
                                                                </div>
                                                                <div className="bg-blue-50 rounded-lg p-2 border border-blue-100">
                                                                    <div className="text-lg font-black" style={{ color: ALLIANCES.UDF.color }}>{lbNdaStats.pushed_udf_out || 0}</div>
                                                                    <div className="text-[9px] font-bold text-slate-500">Pushed UDF</div>
                                                                </div>
                                                                <div className="bg-purple-50 rounded-lg p-2 border border-purple-100">
                                                                    <div className="text-lg font-black text-purple-600">{lbNdaStats.three_way_fight || 0}</div>
                                                                    <div className="text-[9px] font-bold text-slate-500">3-Way Fight</div>
                                                                </div>
                                                            </div>
                                                        </div>

                                                        {/* Total Wards Info */}
                                                        <div className="text-center text-[10px] text-slate-400 mt-4">
                                                            Analysis based on {lbNdaStats.total_wards || 0} total wards
                                                        </div>
                                                    </>
                                                )}
                                            </div>
                                        )}
                                    </div>
                                );
                            })()
                        }
                    </motion.div >
                </AnimatePresence >
            </main >
        </div >
    );
}

export default ElectionDashboard;
