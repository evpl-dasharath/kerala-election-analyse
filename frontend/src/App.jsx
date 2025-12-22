import { useState } from 'react'
import ElectionDashboard from './ElectionDashboard'
import ACMappingViewer from './ACMappingViewer'
import './App.css'

function App() {
  const [view, setView] = useState('dashboard') // 'dashboard' or 'ac-mapping'

  return (
    <div className="min-h-screen bg-gray-900">
      {/* View Toggle */}
      <div className="fixed top-4 right-4 z-50 flex gap-2">
        <button
          onClick={() => setView('dashboard')}
          className={`px-3 py-1 rounded text-sm font-medium transition-colors ${view === 'dashboard'
              ? 'bg-blue-600 text-white'
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
            }`}
        >
          Dashboard
        </button>
        <button
          onClick={() => setView('ac-mapping')}
          className={`px-3 py-1 rounded text-sm font-medium transition-colors ${view === 'ac-mapping'
              ? 'bg-blue-600 text-white'
              : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
            }`}
        >
          AC Mapping
        </button>
      </div>

      {/* View Content */}
      {view === 'dashboard' ? <ElectionDashboard /> : <ACMappingViewer />}
    </div>
  )
}

export default App
