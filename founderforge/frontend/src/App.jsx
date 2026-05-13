import { useState } from 'react'
import './index.css'
import Landing from './components/Landing'
import Sidebar from './components/Sidebar'
import IdeaForm from './components/IdeaForm'
import ResultsTabs from './components/ResultsTabs'
import { generateBlueprint, saveBlueprint } from './services/api'

export default function App(){
  const [started,setStarted]=useState(false)
  const [loading,setLoading]=useState(false)
  const [result,setResult]=useState(null)
  const [error,setError]=useState('')

  const onGenerate = async (payload) => {
    setLoading(true); setError('')
    try {
      const {data} = await generateBlueprint(payload)
      setResult(data)
      await saveBlueprint({ ...payload, blueprint: data })
    } catch {
      setError('Failed to generate blueprint. Check backend or API key.')
    } finally { setLoading(false) }
  }

  return <main className='min-h-screen bg-gradient-to-b from-slate-950 to-slate-900 p-6'>
    <div className='max-w-7xl mx-auto space-y-6'>
      {!started ? <Landing onStart={()=>setStarted(true)} /> : <div className='grid md:grid-cols-[240px_1fr] gap-6'>
        <Sidebar />
        <section className='space-y-4'>
          <IdeaForm onGenerate={onGenerate} loading={loading} />
          <div className='flex gap-2 text-xs'>{['Validation Complete','Build Complete','Brand Complete','Launch Ready'].map(step=><span key={step} className='glass rounded-full px-3 py-1'>{step}</span>)}</div>
          {error && <p className='text-red-400'>{error}</p>}
          <ResultsTabs data={result} />
        </section>
      </div>}
    </div>
  </main>
}
