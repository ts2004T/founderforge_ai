export default function Landing({onStart}) {
  return <section className='text-center space-y-6 py-16'>
    <p className='text-cyan-400 tracking-widest'>FOUNDERFORGE AI</p>
    <h1 className='text-5xl font-bold'>From Idea to Identity</h1>
    <p className='text-slate-300 max-w-2xl mx-auto'>Premium founder operating system that validates, builds, brands, and launches your startup blueprint with specialized AI agents.</p>
    <button onClick={onStart} className='bg-cyan-500 text-slate-950 px-6 py-3 rounded-xl font-semibold'>Start Building</button>
    <div className='grid md:grid-cols-3 gap-4 pt-8'>{['Validate','Build','Brand & Launch'].map(f=><div key={f} className='glass rounded-xl p-4'>{f}</div>)}</div>
  </section>
}
