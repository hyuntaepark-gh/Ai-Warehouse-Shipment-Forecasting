"use client";
import type {Batch2Data} from "../lib/contracts";
import {formatNumber} from "../lib/contracts";
import {GroupedEvidence} from "./analytical";
import {EvidenceBars} from "./ui";
type ReliabilityData=Batch2Data["reliability"];
export function EmpiricalCoverageChart({data:ci,selected,onSelect,onInspect}:{data:ReliabilityData["interval"],selected:string|null,onSelect:(id:string)=>void,onInspect?:(id:string)=>void}){
 return <GroupedEvidence groups={ci.warehouses.map(w=>({id:"coverage-"+w.id,title:"Warehouse "+w.id,subtitle:w.observations+" warehouse-weeks · "+(w.coverage<ci.target?"below target":"at or above target"),items:[{id:w.id,label:"Empirical coverage",value:w.coverage,display:formatNumber(w.coverage)+"%",color:w.coverage<ci.target?"#9a6b2f":"#168a84"}]}))} target={ci.target} max={100} unit="Empirical coverage (%)" selected={selected} onSelect={onSelect} onInspect={onInspect}/>;
}
export function AlertOutcomeChart({data:a,selected,onSelect}:{data:ReliabilityData["alerts"],selected:string|null,onSelect:(id:string)=>void}){
 return <EvidenceBars rows={a.outcomes.map(o=>({id:"alerts-"+o.id,label:o.label,value:o.count,display:formatNumber(o.count,0),color:o.id==="false-alerts"?"#9a6b2f":"#168a84"}))} selected={selected} onSelect={onSelect} max={200} unit="Warehouse-weeks"/>;
}
