import { Link } from '@tanstack/react-router';
import { ArrowUpRight, BriefcaseBusiness, MapPin, MoveUpRight } from 'lucide-react';
export function SiteHeader() {
  return <header className="site-header"><div className="container header-inner">
    <Link to="/" className="brand" aria-label="Fresh Jobs home"><span className="brand-mark"><BriefcaseBusiness size={21}/></span><span>fresh<span className="brand-light">jobs</span><span className="brand-dot">.</span></span></Link>
    <nav aria-label="Main navigation"><Link to="/" activeOptions={{exact:true}} activeProps={{className:'nav-active'}}>Find jobs</Link><Link to="/" search={{year:'2026'}}>2026 jobs</Link><Link to="/" search={{sort:'oldest'}}>The archive <ArrowUpRight size={13}/></Link></nav>
    <span className="header-location"><MapPin size={14}/> Made for Uganda</span>
  </div></header>;
}
export function SiteFooter() {
 return <footer className="site-footer"><div className="container"><div className="footer-top"><Link to="/" className="brand">fresh<span className="brand-light">jobs</span><span className="brand-dot">.</span></Link><p>Great opportunities. A fresh start.</p><Link to="/" search={{sort:'oldest'}}>Explore the archive <MoveUpRight size={15}/></Link></div><div className="footer-bottom"><span>© {new Date().getUTCFullYear()} Fresh Jobs</span><span>Original listings sourced from <a href="https://theugandanjobline.com" target="_blank" rel="noreferrer">The Ugandan Jobline</a>. Posting dates are preserved.</span></div></div></footer>;
}
export function LoadingJobs() { return <div className="container loading-state" role="status"><span className="loading-dot"/> Loading the job archive…</div>; }
