function Results({ results, onReset }) {
  const { measurements, size_recommendation } = results

  const measurementItems = [
    { label: 'Height', value: measurements.height, unit: 'cm', icon: '📏' },
    { label: 'Shoulder Width', value: measurements.shoulder_width, unit: 'cm', icon: '↔️' },
    { label: 'Chest', value: measurements.chest, unit: 'cm', icon: '👕' },
    { label: 'Waist', value: measurements.waist, unit: 'cm', icon: '⭕' },
    { label: 'Hip', value: measurements.hip, unit: 'cm', icon: '📐' },
    { label: 'Torso Length', value: measurements.torso_length, unit: 'cm', icon: '📊' }
  ]

  return (
    <div className="space-y-6">
      <div className="bg-white rounded-2xl shadow-xl p-8">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-2xl font-bold text-gray-800">Your Measurements (Estimated)</h2>
          <button
            onClick={onReset}
            className="px-4 py-2 bg-gray-200 hover:bg-gray-300 text-gray-700 rounded-lg transition-colors"
          >
            Upload New Photo
          </button>
        </div>
        <p className="text-sm text-gray-600 mb-4">Measurements are calculated using AI pose detection and proportional body analysis</p>
        
        {measurements.calibration_method === 'full_body_fallback' && (
          <div className="bg-amber-50 border border-amber-200 text-amber-800 px-4 py-3 rounded-lg mb-6 text-sm">
            <strong>Note:</strong> Measurements are estimates using standard proportions. For better accuracy, ensure your head and upper body are clearly visible.
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
          {measurementItems.map((item, index) => (
            <div
              key={index}
              className="bg-gradient-to-br from-indigo-50 to-blue-50 border border-indigo-100 rounded-xl p-6 hover:shadow-md transition-shadow"
            >
              <div className="flex items-center justify-between mb-2">
                <span className="text-2xl">{item.icon}</span>
                <span className="text-sm text-gray-600 font-medium">{item.label}</span>
              </div>
              <div className="text-3xl font-bold text-indigo-600">
                {item.value}
                <span className="text-lg text-gray-500 ml-1">{item.unit}</span>
              </div>
            </div>
          ))}
        </div>

        <div className="bg-gradient-to-r from-indigo-500 to-purple-600 rounded-xl p-8 text-white">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-2xl font-bold">Recommended Size</h3>
            <div className="bg-white text-indigo-600 px-6 py-3 rounded-lg text-3xl font-bold">
              {size_recommendation.recommended_size}
            </div>
          </div>
          <p className="text-indigo-100 text-sm">
            {size_recommendation.fit_notes}
          </p>
        </div>
      </div>

      <div className="bg-white rounded-2xl shadow-xl p-8">
        <h3 className="text-xl font-bold text-gray-800 mb-6">Size Chart Reference</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b-2 border-gray-200">
                <th className="text-left py-3 px-4 font-semibold text-gray-700">Size</th>
                <th className="text-left py-3 px-4 font-semibold text-gray-700">Chest (cm)</th>
                <th className="text-left py-3 px-4 font-semibold text-gray-700">Waist (cm)</th>
                <th className="text-left py-3 px-4 font-semibold text-gray-700">Hip (cm)</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(size_recommendation.size_chart).map(([size, ranges]) => (
                <tr
                  key={size}
                  className={`border-b border-gray-100 hover:bg-gray-50 ${
                    size === size_recommendation.recommended_size
                      ? 'bg-indigo-50 font-semibold'
                      : ''
                  }`}
                >
                  <td className="py-3 px-4">
                    {size === size_recommendation.recommended_size && (
                      <span className="inline-block w-2 h-2 bg-indigo-600 rounded-full mr-2"></span>
                    )}
                    {size}
                  </td>
                  <td className="py-3 px-4">{ranges.chest[0]} - {ranges.chest[1]}</td>
                  <td className="py-3 px-4">{ranges.waist[0]} - {ranges.waist[1]}</td>
                  <td className="py-3 px-4">{ranges.hip[0]} - {ranges.hip[1]}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-6">
        <h4 className="font-semibold text-yellow-900 mb-2">Important Notes:</h4>
        <ul className="space-y-1 text-sm text-yellow-800">
          <li>• Measurements are estimates based on AI pose detection</li>
          <li>• Size recommendations may vary between brands</li>
          <li>• For best accuracy, ensure your photo shows your full body clearly</li>
          <li>• Consider trying multiple sizes if you're between measurements</li>
        </ul>
      </div>
    </div>
  )
}

export default Results
