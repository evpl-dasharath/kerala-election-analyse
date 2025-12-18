import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, PieChart, Pie, Cell } from 'recharts';

const PARTY_COLORS = {
  'LDF': '#E31E24',
  'UDF': '#0066CC',
  'NDA': '#FF9933',
  'CPI(M)': '#E31E24',
  'INC': '#0066CC',
  'BJP': '#FF9933',
  'AAP': '#0066CC',
  'KC': '#006400',
  'IND': '#808080',
  'OTH': '#999999'
};

const ElectionDashboard = () => {
  const [selectedDistrict, setSelectedDistrict] = useState(null);
  const [selectedLB, setSelectedLB] = useState(null);
  const [statistics, setStatistics] = useState(null);
  const [districtSummary, setDistrictSummary] = useState(null);
  const [lbResults, setLBResults] = useState(null);

  // Sample data - replace with actual API calls
  const districts = [
    { code: 'D01001', name: 'THIRUVANANTHAPURAM' },
    { code: 'D02001', name: 'KOLLAM' },
    { code: 'D03001', name: 'PATHANAMTHITTA' },
    { code: 'D04001', name: 'ALAPPUZHA' },
    { code: 'D05001', name: 'KOTTAYAM' },
    { code: 'D06001', name: 'IDUKKI' },
    { code: 'D07001', name: 'ERNAKULAM' },
    { code: 'D08001', name: 'THRISSUR' },
    { code: 'D09001', name: 'PALAKKAD' },
    { code: 'D10001', name: 'MALAPPURAM' },
    { code: 'D11001', name: 'KOZHIKODE' },
    { code: 'D12001', name: 'WAYANAD' },
    { code: 'D13001', name: 'KANNUR' },
    { code: 'D14001', name: 'KASARGOD' }
  ];

  const sampleStats = {
    total_districts: 14,
    total_local_bodies: 941,
    total_wards: 16709,
    total_votes: 15234567,
    party_summary: [
      { party_code: 'UDF', seats_won: 8020, total_votes: 6543210 },
      { party_code: 'LDF', seats_won: 6569, total_votes: 5432109 },
      { party_code: 'NDA', seats_won: 1447, total_votes: 1234567 },
      { party_code: 'OTH', seats_won: 1299, total_votes: 876543 }
    ]
  };

  useEffect(() => {
    setStatistics(sampleStats);
  }, []);

  const handleDistrictClick = (district) => {
    setSelectedDistrict(district);
    setSelectedLB(null);
    
    // Simulate district summary data
    setDistrictSummary({
      district_name: district.name,
      party_results: [
        { party_code: 'UDF', seats_won: 512, lb_type: 'P' },
        { party_code: 'LDF', seats_won: 589, lb_type: 'P' },
        { party_code: 'NDA', seats_won: 230, lb_type: 'P' }
      ]
    });
  };

  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            Kerala Local Body Elections 2025
          </h1>
          <p className="text-gray-600">
            Ward-wise Results Analysis for Assembly Planning 2026
          </p>
        </div>

        {/* Statistics Overview */}
        {statistics && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-sm text-gray-600 mb-1">Districts</div>
              <div className="text-3xl font-bold text-gray-900">
                {statistics.total_districts}
              </div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-sm text-gray-600 mb-1">Local Bodies</div>
              <div className="text-3xl font-bold text-gray-900">
                {statistics.total_local_bodies}
              </div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-sm text-gray-600 mb-1">Wards</div>
              <div className="text-3xl font-bold text-gray-900">
                {statistics.total_wards.toLocaleString()}
              </div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-sm text-gray-600 mb-1">Total Votes</div>
              <div className="text-3xl font-bold text-gray-900">
                {(statistics.total_votes / 1000000).toFixed(2)}M
              </div>
            </div>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* District Selector */}
          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-xl font-bold text-gray-900 mb-4">
              Select District
            </h2>
            <div className="space-y-2 max-h-96 overflow-y-auto">
              {districts.map((district) => (
                <button
                  key={district.code}
                  onClick={() => handleDistrictClick(district)}
                  className={`w-full text-left px-4 py-3 rounded-lg transition-colors ${
                    selectedDistrict?.code === district.code
                      ? 'bg-blue-500 text-white'
                      : 'bg-gray-100 hover:bg-gray-200 text-gray-900'
                  }`}
                >
                  {district.name}
                </button>
              ))}
            </div>
          </div>

          {/* Main Content Area */}
          <div className="lg:col-span-2 space-y-6">
            {/* Overall Party Performance */}
            {statistics && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-xl font-bold text-gray-900 mb-4">
                  Statewide Results
                </h2>
                <div className="space-y-3">
                  {statistics.party_summary.map((party) => (
                    <div key={party.party_code} className="flex items-center">
                      <div className="w-24 font-semibold">{party.party_code}</div>
                      <div className="flex-1">
                        <div className="bg-gray-200 rounded-full h-8 relative">
                          <div
                            className="h-8 rounded-full flex items-center px-3 text-white font-semibold text-sm transition-all"
                            style={{
                              width: `${(party.seats_won / 17337) * 100}%`,
                              backgroundColor: PARTY_COLORS[party.party_code] || '#808080'
                            }}
                          >
                            {party.seats_won.toLocaleString()}
                          </div>
                        </div>
                      </div>
                      <div className="w-32 text-right text-sm text-gray-600">
                        {((party.seats_won / 17337) * 100).toFixed(1)}%
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* District Summary */}
            {districtSummary && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h2 className="text-xl font-bold text-gray-900 mb-4">
                  {districtSummary.district_name} - Results
                </h2>
                <div className="grid grid-cols-2 gap-4">
                  {districtSummary.party_results.map((result) => (
                    <div
                      key={result.party_code}
                      className="p-4 rounded-lg"
                      style={{
                        backgroundColor: PARTY_COLORS[result.party_code] + '20'
                      }}
                    >
                      <div className="text-2xl font-bold text-gray-900">
                        {result.seats_won}
                      </div>
                      <div className="text-sm font-semibold" style={{
                        color: PARTY_COLORS[result.party_code]
                      }}>
                        {result.party_code}
                      </div>
                      <div className="text-xs text-gray-600">
                        {result.lb_type === 'P' ? 'Panchayats' : 
                         result.lb_type === 'M' ? 'Municipalities' : 'Corporations'}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Instructions */}
            {!selectedDistrict && (
              <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
                <h3 className="text-lg font-semibold text-blue-900 mb-2">
                  Getting Started
                </h3>
                <ul className="text-sm text-blue-800 space-y-2">
                  <li>• Select a district from the left to view detailed results</li>
                  <li>• View party-wise performance across local bodies</li>
                  <li>• Compare results with historical elections (coming soon)</li>
                  <li>• Export data for assembly constituency mapping</li>
                </ul>
              </div>
            )}
          </div>
        </div>

        {/* Assembly Constituency Mapping Section */}
        <div className="mt-6 bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">
            Assembly Constituency Mapping
          </h2>
          <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
            <p className="text-sm text-yellow-800">
              <strong>Next Step:</strong> Map local body wards to assembly constituencies
              to aggregate voting patterns for 2026 legislative assembly planning.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ElectionDashboard;
