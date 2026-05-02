import { useEffect,useState } from 'react'
import Navbar from './components/Navbar'
import Footer from './components/Footer'
import SearchOverlay from './components/SearchOverlay'
import CartDrawer from './components/CartDrawer'
import Home from './pages/Home'
import ListingPage from './pages/ListingPage'
import ProductPage from './pages/ProductPage'
import StandardPage from './pages/StandardPage'
import BusinessSubPage from './pages/BusinessSubPage'
import NotFound from './pages/NotFound'
import { getPath } from './utils/router'
function Router({path,onAdd}){if(path==='/')return <Home onAdd={onAdd}/>;if(path==='/category/all-products')return <ListingPage slug='all-products' onAdd={onAdd}/>;if(path.startsWith('/category/'))return <ListingPage slug={path.split('/').pop()} onAdd={onAdd}/>;if(path.startsWith('/product/'))return <ProductPage slug={path.split('/').pop()} onAdd={onAdd}/>;if(path.startsWith('/business/'))return <BusinessSubPage path={path}/>;const known=['/shop','/home-gym','/luxury-home-gym','/lifestyle-home-gym','/business','/business-equipment','/room-planner','/technogym-app','/technogym-care','/support','/technical-support','/contacts','/design','/stories','/sustainability','/wellness','/account','/checkout'];if(known.includes(path)||path.startsWith('/stories/'))return <StandardPage path={path.startsWith('/stories/')?'/stories':path}/>;return <NotFound/>}
export default function App(){const[path,setPath]=useState(getPath());const[search,setSearch]=useState(false);const[cartOpen,setCartOpen]=useState(false);const[cart,setCart]=useState([]);useEffect(()=>{const fn=()=>setPath(getPath());window.addEventListener('hashchange',fn);return()=>window.removeEventListener('hashchange',fn)},[]);const add=p=>{setCart(c=>[...c,p]);setCartOpen(true)};const remove=idx=>setCart(c=>c.filter((_,i)=>i!==idx));return <><Navbar cartCount={cart.length} onSearch={()=>setSearch(true)} onCart={()=>setCartOpen(true)}/><Router path={path} onAdd={add}/><Footer/><SearchOverlay open={search} onClose={()=>setSearch(false)}/><CartDrawer open={cartOpen} onClose={()=>setCartOpen(false)} cart={cart} remove={remove}/></>}
