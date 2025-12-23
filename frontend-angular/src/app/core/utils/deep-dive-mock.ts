import { DeepDiveAnalysis } from '../models/election.models';

export function generateMockDeepDive(alliance: string, totalWards: number): DeepDiveAnalysis {
    // Mock logic: LDF/UDF are dominant, so better stats than NDA usually
    const isLDF = alliance === 'LDF';
    const won = isLDF ? Math.round(totalWards * 0.4) : Math.round(totalWards * 0.35);
    const closeSecond = Math.round(totalWards * 0.08);
    const second = Math.round(totalWards * 0.20);
    const closeThird = Math.round(totalWards * 0.08);
    const third = Math.round(totalWards * 0.10);
    const others = totalWards - (won + closeSecond + second + closeThird + third);

    return {
        title: `${alliance} Deep Dive Analysis`, // Standardized title
        alliance: alliance,
        metrics: {
            wardPerformance: { won, closeSecond, secondPlace: second, closeThird, third },
            voteShareDistribution: [
                { range: '50%+', count: Math.round(won * 0.3) },
                { range: '30 - 49%', count: Math.round(won * 0.7 + second * 0.4) },
                { range: '20 - 29%', count: Math.round(second * 0.6 + closeThird) },
                { range: '10 - 19%', count: Math.round(others * 0.5) },
                { range: '< 10%', count: Math.max(0, Math.round(others * 0.5)) }
            ],
            localBodyPresence: {
                leading: Math.round(won / 20),
                runnerUp: Math.round(second / 20),
                major: Math.round(closeThird / 20),
                minor: Math.round(others / 50),
                hadRepresentation: Math.round((won + second + closeThird) / 10),
                noRepresentation: Math.round(others / 50)
            },
            replacementAnalysis: [
                { category: isLDF ? 'UDF' : 'LDF', count: Math.round(won * 0.15), percentage: 11.1 },
                { category: 'NDA', count: Math.round(won * 0.05), percentage: 2.2 },
                { category: '3-way Fight', count: Math.round(won * 0.1), percentage: 8.8 }
            ]
        }
    };
}
