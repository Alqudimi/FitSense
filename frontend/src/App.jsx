import { useState } from 'react'
import ImageUpload from './components/ImageUpload'
import Results from './components/Results'

function App() {
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleAnalysis = (analysisResults) => {
    setResults(analysisResults)
    setError(null)
  }

  const handleError = (errorMessage) => {
    setError(errorMessage)
    setResults(null)
  }

  const handleReset = () => {
    setResults(null)
    setError(null)
    setLoading(false)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        <header className="text-center mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-gray-800 mb-4">
            Virtual Fitting Room
          </h1>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">
            Upload a full-body photo to get AI-powered body measurements and personalized size recommendations
          </p>
        </header>

        <div className="max-w-6xl mx-auto">
          {error && (
            <div className="bg-red-50 border border-red-200 text-red-800 px-6 py-4 rounded-lg mb-6">
              <p className="font-semibold">Error:</p>
              <p>{error}</p>
            </div>
          )}

          {!results ? (
            <ImageUpload 
              onAnalysis={handleAnalysis} 
              onError={handleError}
              loading={loading}
              setLoading={setLoading}
            />
          ) : (
            <Results results={results} onReset={handleReset} />
          )}
        </div>

        <footer className="mt-16 text-center text-gray-500 text-sm">
          <p>Your photos are processed securely and never stored on our servers</p>
        </footer>
      </div>
    </div>
  )
}

export default App
