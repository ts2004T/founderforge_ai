import { useState } from 'react'
const tabs = ['validation','product','branding','marketing']
export default function ResultsTabs({data}) {
  const [active, setActive] = useState('validation')
  if(!data) return null
  return <div className='glass rounded-2xl p-6'>
    <div className='flex gap-2 mb-4'>{tabs.map(t=><button key={t} onClick={()=>setActive(t)} className={`px-3 py-2 rounded ${active===t?'bg-cyan-500 text-slate-900':'bg-slate-800'}`}>{t}</button>)}</div>
    <pre className='whitespace-pre-wrap text-sm'>{JSON.stringify(data[active], null, 2)}</pre>
    <div className='mt-4 flex gap-3'><button className='bg-slate-700 px-3 py-2 rounded'>Export Blueprint</button><button className='bg-slate-700 px-3 py-2 rounded'>Pitch Deck</button></div>
  </div>
}
