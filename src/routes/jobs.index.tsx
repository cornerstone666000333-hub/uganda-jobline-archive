import { ClientOnly, createFileRoute } from '@tanstack/react-router';
import { Suspense } from 'react';
import { z } from 'zod';
import { JobBoard } from '@/components/job-board';
import { LoadingJobs } from '@/components/site-shell';
export const Route=createFileRoute('/jobs/')({validateSearch:z.object({q:z.string().optional(),category:z.string().optional(),location:z.string().optional(),year:z.string().optional(),page:z.number().optional(),sort:z.string().optional()}),head:()=>({meta:[{title:'Find Jobs in Uganda — Fresh Jobs'},{name:'description',content:'Search the Fresh Jobs archive by keyword, category, location and year.'},{property:'og:title',content:'Find Jobs in Uganda — Fresh Jobs'},{property:'og:description',content:'Explore 88,434 original job listings across Uganda.'},{property:'og:type',content:'website'},{name:'twitter:card',content:'summary_large_image'}]}),component:()=> <ClientOnly fallback={<LoadingJobs/>}><Suspense fallback={<LoadingJobs/>}><JobBoard/></Suspense></ClientOnly>});
