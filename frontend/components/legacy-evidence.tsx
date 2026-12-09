"use client";
import {useState} from "react";
import type {Phase8Data} from "../lib/contracts";
import {colorForModel,formatNumber} from "../lib/contracts";
import {Panel,SectionHeading} from "./ui";
import {ResearchTable} from "./research-evidence";

const series=["TimesFM 3.0","ETS","Seasonal Naive"] as const;
export function LegacyAnnualEvidence({data}:{data:Phase8Data["annual"]}){
 const [selected,setSelected]=useState("all");
 const [order,setOrder]=useState("source");
 const yearly=order==="source"?data.yearly:[...data.yearly].sort((a,b)=>order==="year"?a.year-b.year||a.model.localeCompare(b.model):a.model.localeCompare(b.model)||a.year-b.year);
 return <details className="evidence-disclosure legacy-annual">
  <summary>Earlier annual origins · development evidence</summary>
  <Panel>
   <SectionHeading title="Earlier annual origins" description="Fixed-origin annual WAPE · 2014 and 2015 · 52 network target weeks per year/model"/>
   <div className="annual-controls">
    <label className="field"><span>Highlight model</span><select aria-label="Highlight earlier annual model" value={selected} onChange={e=>setSelected(e.target.value)}><option value="all">All original models</option>{series.map(m=><option key={m}>{m}</option>)}</select></label>
    <label className="field"><span>Evidence row order</span><select aria-label="Earlier annual evidence row order" value={order} onChange={e=>setOrder(e.target.value)}><option value="source">Original source order</option><option value="year">Year, then model</option><option value="model">Model, then year</option></select></label>
    <button className="secondary-button" onClick={()=>{setSelected("all");setOrder("source");}}>Reset annual evidence</button>
   </div>
   <p role="status" className="annual-selection">Highlight: {selected==="all"?"all three original models":selected}. All six observations remain in the chart and table.</p>
   <div className="annual-chart-scroll" tabIndex={0} role="region" aria-label="Earlier annual origins chart">
    <svg viewBox="0 0 600 300" role="img" aria-labelledby="annual-chart-title annual-chart-desc">
     <title id="annual-chart-title">Earlier annual fixed-origin WAPE by evaluation year</title>
     <desc id="annual-chart-desc">Three original model series, two annual observations each. Exact values, MAE, RMSE and training weeks follow in the table. Pooled WAPE is separate.</desc>
     {[0,5,10,15,20].map(v=><g key={v}><line x1="75" x2="520" y1={240-v*10} y2={240-v*10} stroke="#d7e0e9"/><text x="62" y={244-v*10} textAnchor="end">{v}%</text></g>)}
     <text x="75" y="275" textAnchor="middle">2014</text><text x="520" y="275" textAnchor="middle">2015</text>
     {series.map((model,index)=>{
      const points=data.yearly.filter(r=>r.model===model).sort((a,b)=>a.year-b.year);
      return <g key={model} opacity={selected==="all"||selected===model?1:0.25}>
       <polyline points={points.map((r,i)=>(i===0?75:520)+","+(240-r.wape*10)).join(" ")} fill="none" stroke={colorForModel(model)} strokeWidth="3" strokeDasharray={index===1?"7 4":index===2?"2 4":undefined}/>
       {points.map((r,i)=><g key={r.year}><circle cx={i===0?75:520} cy={240-r.wape*10} r="5" fill={colorForModel(model)}><title>{model+" · "+r.year+" · "+formatNumber(r.wape)+"%"}</title></circle><text x={i===0?90:505} y={240-r.wape*10+(index===0?22:index===1?0:-15)} textAnchor={i===0?"start":"end"}>{formatNumber(r.wape)}%</text></g>)}
      </g>;
     })}
    </svg>
   </div>
   <p className="chart-instruction">On narrow screens, scroll the chart and exact-value tables horizontally to inspect both years and all columns.</p>
   <div className="annual-legend" role="group" aria-label="Earlier annual model series">{series.map(m=><button className="quiet-button" key={m} aria-pressed={selected===m} onClick={()=>setSelected(selected===m?"all":m)}><span aria-hidden="true" style={{background:colorForModel(m)}}/>{m}</button>)}</div>
   <p className="source-reference">{data.yearlySource}</p>
   <p className="method-limitation">ETS configuration selection reused these folds. Favorable retrospective error is not independent post-selection validation. These earlier origins are separate from the 2016 annual exhibit, rolling evaluation and warehouse recursive diagnostic.</p>
  </Panel>
  <ResearchTable id="legacy-annual-yearly" title="Earlier annual origins · exact yearly evidence" source={data.yearlySource} description="All six original rows and seven columns. WAPE in percent; MAE/RMSE in order-demand units." columns={["Model","WAPE (%)","MAE","RMSE","Year","Train_Weeks","Forecast_Weeks"]} rows={yearly.map(r=>[r.model,formatNumber(r.wape),formatNumber(r.mae),formatNumber(r.rmse),r.year,r.trainWeeks,r.forecastWeeks])} region="Earlier annual yearly values"/>
  <ResearchTable id="legacy-annual-pooled" title="Pooled earlier-year results · different aggregation" source={data.pooledSource} description="2014–2015 pooled retrospective WAPE, 104 network weeks per model; not the arithmetic mean of annual WAPE." columns={["Model","WAPE (%)","MAE","RMSE"]} rows={data.pooled.map(r=>[r.model,formatNumber(r.wape),formatNumber(r.mae),formatNumber(r.rmse)])} region="Earlier annual pooled values"/>
 </details>;
}
