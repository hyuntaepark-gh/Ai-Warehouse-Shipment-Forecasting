import { Suspense } from "react";
import Workspace from "../components/workspace";
export default function Home(){return <Suspense fallback={<div className="boot-screen">Opening Warehouse IQ…</div>}><Workspace/></Suspense>;}
