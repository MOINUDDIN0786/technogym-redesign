import { navigate } from '../utils/router'
export default function Link({to,children,className='',onClick}){return <button className={className} onClick={()=>{navigate(to);onClick?.()}}>{children}</button>}
