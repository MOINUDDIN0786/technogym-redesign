export function getPath(){const raw=window.location.hash.replace('#','');return raw||'/'}
export function navigate(path){window.location.hash=path;window.scrollTo({top:0,behavior:'smooth'})}
