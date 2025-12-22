import { useState, useEffect } from 'react'

const API_BASE = 'http://localhost:5000/api'

const ALLIANCE_COLORS = {
    LDF: { bg: 'bg-red-600', text: 'text-red-400', border: 'border-red-600', light: 'bg-red-900/30' },
    UDF: { bg: 'bg-blue-600', text: 'text-blue-400', border: 'border-blue-600', light: 'bg-blue-900/30' },
    NDA: { bg: 'bg-orange-500', text: 'text-orange-400', border: 'border-orange-500', light: 'bg-orange-900/30' },
    OTH: { bg: 'bg-gray-500', text: 'text-gray-400', border: 'border-gray-500', light: 'bg-gray-800' }
}

// Alliance Summary Bar Component
function AllianceSummary({ alliances, totalWards }) {
    if (!alliances || alliances.length === 0) return null

    const totalSeats = alliances.reduce((sum, a) => sum + a.seats, 0)

    return (
        <div className="p-4 bg-gray-800 border-b border-gray-700">
            {/* Seat Bar */}
            <div className="flex h-8 rounded-lg overflow-hidden mb-3">
                {alliances.filter(a => a.seats > 0).map(a => (
                    <div
                        key={a.name}
                        className={`${ALLIANCE_COLORS[a.name]?.bg || 'bg-gray-500'} flex items-center justify-center text-white text-xs font-bold`}
                        style={{ width: `${(a.seats / totalSeats) * 100}%` }}
                    >
                        {a.seats > 2 && `${a.name} ${a.seats}`}
                    </div>
                ))}
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-4 gap-2">
                {alliances.map(a => (
                    <div key={a.name} className={`p-2 rounded border-l-4 ${ALLIANCE_COLORS[a.name]?.border} bg-gray-900`}>
                        <div className="text-xs text-gray-400">{a.name}</div>
                        <div className="text-lg font-bold text-white">{a.seats}</div>
                        <div className="text-xs text-gray-500">{a.vote_share}%</div>
                    </div>
                ))}
            </div>
        </div>
    )
}

// Local Body Card with Results
function LocalBodyCard({ lb, onClick, isSelected }) {
    const winner = lb.winner_alliance
    const winnerColors = ALLIANCE_COLORS[winner] || ALLIANCE_COLORS.OTH

    return (
        <div
            onClick={onClick}
            className={`p-3 rounded-lg border transition-all cursor-pointer hover:bg-gray-750 
                ${isSelected ? 'ring-2 ring-blue-500' : ''} 
                ${winner ? `border-l-4 ${winnerColors.border}` : 'border-gray-700'} bg-gray-800`}
        >
            <div className="flex justify-between items-start mb-2">
                <div>
                    <span className="font-medium text-white">{lb.lb_name}</span>
                    <span className={`ml-2 text-xs px-2 py-0.5 rounded ${lb.lb_type === 'P' ? 'bg-green-900 text-green-300' : lb.lb_type === 'M' ? 'bg-blue-900 text-blue-300' : 'bg-purple-900 text-purple-300'}`}>
                        {lb.lb_type === 'P' ? 'Panchayat' : lb.lb_type === 'M' ? 'Municipality' : 'Corporation'}
                    </span>
                </div>
                <span className="text-sm text-gray-400">{lb.total_wards} wards</span>
            </div>

            {/* Mini Alliance Bar */}
            <div className="flex h-2 rounded overflow-hidden mb-2">
                {lb.alliances?.filter(a => a.seats > 0).map(a => (
                    <div
                        key={a.name}
                        className={`${ALLIANCE_COLORS[a.name]?.bg || 'bg-gray-500'}`}
                        style={{ width: `${(a.seats / lb.total_wards) * 100}%` }}
                    />
                ))}
            </div>

            {/* Results Summary */}
            <div className="flex gap-3 text-xs">
                {lb.alliances?.map(a => (
                    <span key={a.name} className={`${ALLIANCE_COLORS[a.name]?.text}`}>
                        {a.name}: {a.seats}
                    </span>
                ))}
            </div>
        </div>
    )
}

export default function ACMappingViewer() {
    const [acs, setAcs] = useState([])
    const [selectedAc, setSelectedAc] = useState(null)
    const [acResults, setAcResults] = useState(null)
    const [selectedLb, setSelectedLb] = useState(null)
    const [lbWards, setLbWards] = useState(null)
    const [loading, setLoading] = useState(true)
    const [filter, setFilter] = useState('')

    // Load all ACs on mount
    useEffect(() => {
        fetch(`${API_BASE}/acs`)
            .then(res => res.json())
            .then(data => {
                setAcs(data)
                setLoading(false)
            })
            .catch(err => {
                console.error('Failed to load ACs:', err)
                setLoading(false)
            })
    }, [])

    // Load AC results when selected
    useEffect(() => {
        if (!selectedAc) {
            setAcResults(null)
            return
        }

        fetch(`${API_BASE}/acs/${selectedAc.ac_code}/results`)
            .then(res => res.json())
            .then(data => setAcResults(data))
            .catch(err => console.error('Failed to load AC results:', err))
    }, [selectedAc])

    // Load ward details when LB selected
    useEffect(() => {
        if (!selectedLb || !selectedAc) {
            setLbWards(null)
            return
        }

        fetch(`${API_BASE}/acs/${selectedAc.ac_code}/local-bodies/${selectedLb.lb_code}/wards`)
            .then(res => res.json())
            .then(data => setLbWards(data))
            .catch(err => console.error('Failed to load wards:', err))
    }, [selectedLb, selectedAc])

    // Filter ACs
    const filteredAcs = acs.filter(ac =>
        ac.ac_name.toLowerCase().includes(filter.toLowerCase()) ||
        ac.ac_number.toString().includes(filter) ||
        ac.district.toLowerCase().includes(filter.toLowerCase())
    )

    // Group by district
    const acsByDistrict = filteredAcs.reduce((acc, ac) => {
        if (!acc[ac.district]) acc[ac.district] = []
        acc[ac.district].push(ac)
        return acc
    }, {})

    if (loading) {
        return (
            <div className="flex items-center justify-center h-screen bg-gray-900">
                <div className="text-white text-xl">Loading AC Mappings...</div>
            </div>
        )
    }

    return (
        <div className="flex h-screen bg-gray-900 text-white">
            {/* Left Panel - AC List */}
            <div className="w-1/3 border-r border-gray-700 flex flex-col">
                <div className="p-4 border-b border-gray-700">
                    <h1 className="text-xl font-bold mb-3">AC Results Viewer</h1>
                    <input
                        type="text"
                        placeholder="Search AC / District..."
                        value={filter}
                        onChange={(e) => setFilter(e.target.value)}
                        className="w-full px-3 py-2 bg-gray-800 border border-gray-600 rounded text-white placeholder-gray-400"
                    />
                    <div className="text-xs text-gray-400 mt-2">
                        {filteredAcs.length} of {acs.length} ACs
                    </div>
                </div>

                <div className="flex-1 overflow-y-auto">
                    {Object.entries(acsByDistrict).map(([district, districtAcs]) => (
                        <div key={district} className="border-b border-gray-800">
                            <div className="px-4 py-2 bg-gray-800 text-sm font-semibold text-gray-300 sticky top-0">
                                {district} ({districtAcs.length})
                            </div>
                            {districtAcs.map(ac => (
                                <div
                                    key={ac.ac_code}
                                    onClick={() => {
                                        setSelectedAc(ac)
                                        setSelectedLb(null)
                                        setLbWards(null)
                                    }}
                                    className={`px-4 py-3 cursor-pointer border-b border-gray-800 hover:bg-gray-800 transition-colors ${selectedAc?.ac_code === ac.ac_code ? 'bg-blue-900 border-l-4 border-l-blue-500' : ''}`}
                                >
                                    <div className="flex justify-between items-start">
                                        <div>
                                            <span className="text-gray-400 text-sm mr-2">{ac.ac_number}.</span>
                                            <span className="font-medium">{ac.ac_name}</span>
                                        </div>
                                        <span className="text-xs text-gray-500">{ac.local_body_count} LBs</span>
                                    </div>
                                </div>
                            ))}
                        </div>
                    ))}
                </div>
            </div>

            {/* Right Panel - AC Details with Results */}
            <div className="w-2/3 flex flex-col">
                {!selectedAc ? (
                    <div className="flex items-center justify-center h-full text-gray-500">
                        <div className="text-center">
                            <div className="text-6xl mb-4">📊</div>
                            <div>Select an AC to view election results</div>
                        </div>
                    </div>
                ) : !acResults ? (
                    <div className="flex items-center justify-center h-full">
                        <div className="text-gray-400">Loading results...</div>
                    </div>
                ) : (
                    <>
                        {/* AC Header */}
                        <div className="p-4 border-b border-gray-700 bg-gray-800">
                            <div className="flex items-center gap-3">
                                <span className="text-3xl font-bold text-blue-400">{acResults.ac.ac_number}</span>
                                <div>
                                    <h2 className="text-xl font-semibold">{acResults.ac.ac_name}</h2>
                                    <div className="text-sm text-gray-400">{acResults.ac.district} District</div>
                                </div>
                            </div>
                            <div className="mt-2 flex gap-4 text-sm text-gray-400">
                                <span>{acResults.summary.total_wards} Wards</span>
                                <span>{acResults.local_bodies.length} Local Bodies</span>
                                <span>{acResults.summary.total_votes.toLocaleString()} Votes</span>
                            </div>
                        </div>

                        {/* Alliance Summary */}
                        <AllianceSummary
                            alliances={acResults.summary.alliances}
                            totalWards={acResults.summary.total_wards}
                        />

                        {/* Local Bodies with Results */}
                        <div className="flex-1 overflow-y-auto p-4">
                            <div className="space-y-2">
                                {acResults.local_bodies.map(lb => (
                                    <LocalBodyCard
                                        key={lb.lb_code}
                                        lb={lb}
                                        isSelected={selectedLb?.lb_code === lb.lb_code}
                                        onClick={() => setSelectedLb(lb)}
                                    />
                                ))}
                            </div>

                            {/* Ward Details Panel */}
                            {selectedLb && lbWards && (
                                <div className="mt-4 p-4 bg-gray-800 rounded-lg border border-gray-700">
                                    <div className="flex justify-between items-center mb-3">
                                        <h3 className="font-semibold">
                                            Wards in {selectedLb.lb_name}
                                        </h3>
                                        <button
                                            onClick={() => {
                                                setSelectedLb(null)
                                                setLbWards(null)
                                            }}
                                            className="text-gray-400 hover:text-white"
                                        >
                                            ✕
                                        </button>
                                    </div>

                                    {lbWards.wards.length === 0 ? (
                                        <div className="text-gray-500 text-sm">No ward mappings found</div>
                                    ) : (
                                        <div className="grid grid-cols-4 gap-2 max-h-48 overflow-y-auto">
                                            {lbWards.wards.map(ward => (
                                                <div
                                                    key={ward.ward_code}
                                                    className="px-2 py-1 bg-gray-700 rounded text-sm"
                                                >
                                                    <span className="text-blue-400">#{ward.ward_number}</span>
                                                    {ward.ward_name && (
                                                        <span className="text-gray-400 ml-1 text-xs">{ward.ward_name}</span>
                                                    )}
                                                </div>
                                            ))}
                                        </div>
                                    )}
                                </div>
                            )}
                        </div>
                    </>
                )}
            </div>
        </div>
    )
}
