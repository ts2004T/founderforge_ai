import { useState } from 'react'

export default function IdeaForm({onGenerate, loading}) {
  const [form, setForm] = useState({ startup_idea:'', industry:'SaaS', target_audience:'Early-stage founders', business_goal:'Validate and launch quickly' })
  const update = (k,v)=> setForm(prev=>({...prev,[k]:v}))
  return <div className='glass rounded-2xl p-6 space-y-4'>
    <textarea className='w-full bg-slate-900 rounded-lg p-3 min-h-32' placeholder='Describe your startup idea...' value={form.startup_idea} onChange={e=>update('startup_idea', e.target.value)} />
    <div className='grid md:grid-cols-3 gap-3'>
      {['industry','target_audience','business_goal'].map(k=><input key={k} className='bg-slate-900 rounded-lg p-3' value={form[k]} onChange={e=>update(k,e.target.value)} />)}
    </div>
    <button disabled={loading || form.startup_idea.length < 10} onClick={()=>onGenerate(form)} className='bg-violet-500 px-5 py-2 rounded-lg font-semibold disabled:opacity-50'>{loading?'Generating...':'Generate Blueprint'}</button>
  </div>
}
