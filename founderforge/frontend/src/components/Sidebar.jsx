export default function Sidebar() {
  return <aside className='glass rounded-2xl p-4 space-y-3 text-sm'>
    {['New Blueprint','Blueprint History','Agents','Settings'].map(item => <button key={item} className='w-full text-left rounded-lg px-3 py-2 hover:bg-slate-800'>{item}</button>)}
  </aside>
}
