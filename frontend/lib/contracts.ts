import { z } from "zod";
// Keep strict validation compatible with CSPs that prohibit runtime eval.
z.config({jitless:true});
const number = z.number().finite().nonnegative();
const text = z.string().min(1).max(6000);
export const MetricSchema = z.enum(["wape", "mae", "rmse"]);
export type Metric = z.infer<typeof MetricSchema>;
const Scores = z.object({ wape: number, mae: number.optional(), rmse: number.optional() }).strict();
const Summary = z.object({ bestModelId: text, best: number, baseline: number, relativeReduction: z.number().finite().nullable(), absoluteReductionPP: z.number().finite().nullable() }).strict();
const ModelSchema = z.object({ id: text, label: text, scores: Scores }).strict();
const ExperimentSchema = z.object({ id: z.enum(["rolling", "annual", "m5", "recursive"]), label: text, cohort: text, informationRule: text, source: text, metrics: z.array(MetricSchema).min(1), baselineId: text, models: z.array(ModelSchema).min(2), summaries: z.object({ wape: Summary, mae: Summary.optional(), rmse: Summary.optional() }).strict() }).strict().superRefine((e,ctx) => {
  if (!e.models.some(m=>m.id===e.baselineId)) ctx.addIssue({code:"custom",message:"Baseline missing"});
  if (new Set(e.models.map(m=>m.id)).size!==e.models.length) ctx.addIssue({code:"custom",message:"Duplicate model"});
  for (const metric of e.metrics) if (!e.summaries[metric] || e.models.some(m=>m.scores[metric]===undefined)) ctx.addIssue({code:"custom",message:"Unsupported metric"});
});
const WorkstreamSchema = z.object({ id:z.enum(["forecast-horizons","numerical-stability","model-strategies","research-validation"]), title:text, question:text, interpretation:text, limitations:text, design:z.array(z.object({title:text,body:text}).strict()).min(1), references:z.array(text), evidence:z.literal("methodology-only") }).strict();
const StageId=z.enum(["original","dated","modeling","weekly","features","reporting"]);
const Batch1Schema=z.object({
 foundation:z.object({population:z.array(z.object({id:z.enum(["original","dated","modeling"]),label:text,count:number.int(),definition:text}).strict()).length(3),populationSource:text,stages:z.array(z.object({id:StageId,title:text,category:text,body:text,source:text}).strict()).length(6),quality:z.array(z.object({id:text,check:text,counts:z.array(z.object({value:number.int(),population:text}).strict()),decision:text,source:text}).strict()).length(6),definitions:z.array(z.object({field:text,definition:text,preparedRole:text}).strict()).length(5),datasets:z.array(z.object({name:text,role:text,scope:text}).strict()).length(5),datasetSource:text,features:z.array(z.object({name:text,role:text}).strict()).length(5),featureSource:text,cfs:z.object({status:z.literal("approved_package_not_found"),metric:text,restriction:text}).strict()}).strict(),
 trends:z.object({warehouses:z.array(z.object({id:z.enum(["A","C","J","S"]),cv:number}).strict()).length(4),population:text,source:text,seasonality:z.object({stlStrength:number,lag52Correlation:z.number().finite().min(-1).max(1),trainingWeeks:number.int(),testWeeks:number.int(),population:text,source:text}).strict()}).strict()
}).strict().superRefine((d,ctx)=>{for(const rows of [d.foundation.population,d.foundation.stages,d.foundation.quality,d.trends.warehouses])if(new Set(rows.map(r=>r.id)).size!==rows.length)ctx.addIssue({code:"custom",message:"Duplicate batch registry"});if([0,1,2,3].some(i=>!d.foundation.quality[i].counts.length))ctx.addIssue({code:"custom",message:"Missing published quality count"});});
const WarehouseId=z.enum(["A","C","J","S"]);
const Coverage=number.max(100);
const LocalScores=z.object({Naive:number,"Random Forest":number,XGBoost:number}).strict();
const Batch2Schema=z.object({
 explorer:z.object({scope:text,source:text,models:z.array(z.enum(["Naive","Random Forest","XGBoost"])).length(3),warehouses:z.array(z.object({id:WarehouseId,observations:number.int().positive(),scores:LocalScores,bestModel:z.enum(["Naive","Random Forest","XGBoost"])}).strict()).length(4)}).strict(),
 reliability:z.object({
  interval:z.object({target:Coverage,observed:Coverage,covered:number.int(),observations:number.int().positive(),scope:text,source:text,warehouses:z.array(z.object({id:WarehouseId,coverage:Coverage,observations:number.int().positive()}).strict()).length(4),quantileObserved:Coverage}).strict(),
  category:z.object({scope:text,protocol:text,source:text,years:z.array(z.object({id:z.enum(["2014","2015","2016"]),scores:z.object({"Seasonal Naive":number,XGBoost:number}).strict()}).strict()).length(3),means:z.object({"Seasonal Naive":number,XGBoost:number}).strict()}).strict(),
  ablation:z.object({scope:text,source:text,variants:z.array(z.object({id:text,label:text,wape:number}).strict()).length(5)}).strict(),
  alerts:z.object({scope:text,source:text,observations:number.int().positive(),actualHigh:number.int(),triggered:number.int(),captured:number.int(),recall:Coverage,precision:Coverage,outcomes:z.array(z.object({id:z.enum(["captured","false-alerts","missed","correct-non-alerts"]),label:text,count:number.int()}).strict()).length(4)}).strict(),
  validation:z.array(z.object({evidence:text,interpretation:text}).strict()).length(5)
 }).strict()
}).strict().superRefine((b,ctx)=>{
 const r=b.reliability,ci=r.interval,a=r.alerts;
 for(const rows of [b.explorer.warehouses,ci.warehouses,r.category.years,r.ablation.variants,a.outcomes])if(new Set(rows.map(x=>x.id)).size!==rows.length)ctx.addIssue({code:"custom",message:"Duplicate Batch 2 identifier"});
 if(new Set(b.explorer.models).size!==3||b.explorer.warehouses.some(w=>w.scores[w.bestModel]!==Math.min(...Object.values(w.scores))))ctx.addIssue({code:"custom",message:"Invalid local comparison"});
 if(b.explorer.warehouses.some(w=>w.observations!==ci.warehouses.find(c=>c.id===w.id)?.observations))ctx.addIssue({code:"custom",message:"Mismatched warehouse populations"});
 if(ci.covered>ci.observations||ci.warehouses.reduce((n,w)=>n+w.observations,0)!==ci.observations)ctx.addIssue({code:"custom",message:"Invalid coverage population"});
 const counts={captured:a.captured,"false-alerts":a.triggered-a.captured,missed:a.actualHigh-a.captured,"correct-non-alerts":a.observations-a.triggered-(a.actualHigh-a.captured)};
 if(a.outcomes.some(o=>o.count!==counts[o.id])||a.outcomes.reduce((n,o)=>n+o.count,0)!==a.observations)ctx.addIssue({code:"custom",message:"Invalid alert outcomes"});
});
const OutlookProtocolId=z.enum(["rolling","annual","recursive"]);
const Batch3Schema=z.object({
 outlook:z.object({protocols:z.array(z.object({id:OutlookProtocolId,title:text,scope:text,informationRule:text,source:text,horizonWeeks:number.int().positive(),observations:number.int().positive(),observationUnit:z.enum(["network-weeks","warehouse-weeks"]),cohortLabel:text,period:text,models:z.array(z.object({id:text,label:text,wape:number}).strict()).min(2).max(4)}).strict()).length(3),archive:z.object({origin:text,start:text,end:text,horizonWeeks:number.int().positive(),status:text,source:text}).strict()}).strict(),
 planning:z.object({scenarios:z.array(z.object({id:z.enum(["baseline","demand-10","demand-20"]),label:text,demandMultiplier:number.positive(),underforecastWeight:number,overforecastWeight:number}).strict()).length(3),scenarioSource:text,monitoring:z.array(z.object({review:text,evidence:text}).strict()).length(4),monitoringSource:text}).strict()
}).strict().superRefine((b,ctx)=>{
 if(new Set(b.outlook.protocols.map(p=>p.id)).size!==3||new Set(b.planning.scenarios.map(s=>s.id)).size!==3)ctx.addIssue({code:"custom",message:"Duplicate Batch 3 registry"});
 const savedMultipliers={baseline:1,"demand-10":1.1,"demand-20":1.2};if(b.planning.scenarios.some(s=>s.demandMultiplier!==savedMultipliers[s.id]||s.underforecastWeight!==2||s.overforecastWeight!==1))ctx.addIssue({code:"custom",message:"Scenario differs from saved assumptions"});
 const expected={rolling:{count:51,horizon:1,unit:"network-weeks",models:["Naive","SARIMA","Random Forest","XGBoost"]},annual:{count:52,horizon:52,unit:"network-weeks",models:["Seasonal Naive","ETS","TimesFM 3.0"]},recursive:{count:36,horizon:12,unit:"warehouse-weeks",models:["Seasonal Naive","XGBoost"]}};
 for(const p of b.outlook.protocols){const e=expected[p.id];if(p.observations!==e.count||p.horizonWeeks!==e.horizon||p.observationUnit!==e.unit||p.models.length!==e.models.length||p.models.some((m,i)=>m.label!==e.models[i]||m.id!==p.id+"-"+i))ctx.addIssue({code:"custom",message:"Outlook exhibit/cohort mismatch"});}
});
export const HorizonWeeksSchema=z.union([z.literal(1),z.literal(4),z.literal(12),z.literal(26),z.literal(52)]);
const HorizonDataset=z.enum(["M5","Favorita"]);
const HorizonDefinitionField=z.enum(["wape","mean_origin_wape","origins, stores, store_weeks","overlapping / nonoverlapping origins"]);
const Batch4Schema=z.object({horizons:z.object({protocol:z.literal("V2"),objective:text,context:text,interpretation:text,limitations:text,datasets:z.array(z.object({id:HorizonDataset,description:text}).strict()).length(2),supportedHorizons:z.array(HorizonWeeksSchema).length(5),flow:z.array(z.object({title:text,body:text}).strict()).length(4),metricsTable:z.object({id:z.literal("FR-HZ-METRICS"),title:text,source:text,rows:z.array(z.object({field:HorizonDefinitionField,meaning:text,comparisonRule:text}).strict()).length(4)}).strict(),selectionTable:z.object({id:z.literal("FR-HZ-SELECTION"),title:text,source:text}).strict(),configurations:z.array(z.object({dataset:HorizonDataset,horizonWeeks:HorizonWeeksSchema,rows:z.array(z.object({setting:text,selectedDesign:text}).strict()).length(6)}).strict()).length(10),sources:z.array(text).min(1)}).strict()}).strict().superRefine((b,ctx)=>{
 const h=b.horizons;
 if(new Set(h.datasets.map(d=>d.id)).size!==2||h.supportedHorizons.join(",")!=="1,4,12,26,52"||new Set(h.configurations.map(c=>c.dataset+":"+c.horizonWeeks)).size!==10)ctx.addIssue({code:"custom",message:"Invalid horizon context registry"});
 const fields=["wape","mean_origin_wape","origins, stores, store_weeks","overlapping / nonoverlapping origins"];
 if(h.metricsTable.rows.some((r,i)=>r.field!==fields[i]))ctx.addIssue({code:"custom",message:"Invalid methodology definitions"});
 for(const c of h.configurations){if(c.rows[0].setting!=="Dataset"||c.rows[0].selectedDesign!==c.dataset||c.rows[1].setting!=="Forecast distance"||!c.rows[1].selectedDesign.startsWith(c.horizonWeeks+" "))ctx.addIssue({code:"custom",message:"Horizon configuration context mismatch"});}
});
export const PreprocessingConfigurationSchema=z.enum(["FullControl","NoLog","NoStoreScale","NoStandardization","NoUpperCap"]);
const StabilityCheckSchema=z.enum(["Matched correction","V3 FullControl","Single-component removal","Invalid or missing configuration"]);
const Batch5Schema=z.object({stability:z.object({objective:text,context:text,interpretation:text,limitations:text,datasets:z.array(z.object({id:HorizonDataset,description:text}).strict()).length(2),supportedHorizons:z.array(HorizonWeeksSchema).length(5),flow:z.array(z.object({title:text,body:text}).strict()).length(4),componentsTable:z.object({id:z.literal("FR-NS-COMPONENTS"),title:text,source:text,rows:z.array(z.object({configuration:PreprocessingConfigurationSchema,meaning:text}).strict()).length(5)}).strict(),checksTable:z.object({id:z.literal("FR-NS-CHECKS"),title:text,source:text,rows:z.array(z.object({check:StabilityCheckSchema,requiredEvidence:text}).strict()).length(4)}).strict(),sources:z.array(text).length(3)}).strict()}).strict().superRefine((b,ctx)=>{
 const s=b.stability;
 if(new Set(s.datasets.map(d=>d.id)).size!==2||s.supportedHorizons.join(",")!=="1,4,12,26,52"||s.componentsTable.rows.map(r=>r.configuration).join(",")!==PreprocessingConfigurationSchema.options.join(",")||s.checksTable.rows.map(r=>r.check).join(",")!==StabilityCheckSchema.options.join(","))ctx.addIssue({code:"custom",message:"Invalid numerical methodology registry"});
});
export const StrategyProtocolSchema=z.enum(["V3","R16"]);
export const InferenceFamilySchema=z.enum(["V3","R19"]);
export const BlockLengthSchema=z.union([z.literal(2),z.literal(4)]);
const MethodMetadata={objective:text,context:text,interpretation:text,limitations:text,datasets:z.array(z.object({id:HorizonDataset,description:text}).strict()).length(2),sources:z.array(text).length(3)};
const CandidateSchema=z.enum(["HorizonOnly","HorizonRegime","EqualWeight","SeasonalBlend","DevConvexBlend","DirectPooledHGB","DirectRidge","RecursiveRidge","MetaHardClassifier","MetaLossBlend"]);
const ValidationEvidenceSchema=z.object({evidence:text,establishes:text,doesNotEstablish:text.optional(),currentClaim:text.optional()}).strict().refine(r=>Boolean(r.doesNotEstablish)!==Boolean(r.currentClaim),"Preserve evidence boundary type");
const Batch6Schema=z.object({strategies:z.object({...MethodMetadata,familiesTable:z.object({id:z.literal("FR-MS-FAMILIES"),title:text,source:text,rows:z.array(z.object({strategy:text,rule:text}).strict()).length(6)}).strict(),protocolTable:z.object({id:z.literal("FR-MS-PROTOCOL"),title:text,source:text}).strict(),protocols:z.array(z.object({id:StrategyProtocolSchema,candidates:z.array(CandidateSchema),contexts:z.array(z.object({dataset:HorizonDataset,rows:z.array(z.object({setting:text,selectedDesign:text}).strict()).length(5)}).strict()).length(2)}).strict()).length(2)}).strict(),validation:z.object({...MethodMetadata,families:z.array(InferenceFamilySchema).length(2),blockLengths:z.array(BlockLengthSchema).length(2),evidenceTable:z.object({id:z.literal("FR-RV-EVIDENCE"),title:text,source:text,rows:z.array(ValidationEvidenceSchema).length(4)}).strict(),protocolTable:z.object({id:z.literal("FR-RV-PROTOCOL"),title:text,source:text,rows:z.array(z.object({item:text,protocol:text}).strict()).length(7)}).strict()}).strict()}).strict().superRefine((b,ctx)=>{
 const expected={V3:["HorizonOnly","HorizonRegime","EqualWeight","SeasonalBlend","DevConvexBlend","DirectPooledHGB","DirectRidge","RecursiveRidge"],R16:["MetaHardClassifier","MetaLossBlend","HorizonOnly","HorizonRegime","EqualWeight","SeasonalBlend","DevConvexBlend"]};
 const issue=()=>ctx.addIssue({code:"custom",message:"Invalid research protocol registry or evidence identity"});
 if(b.strategies.protocols.map(p=>p.id).join(",")!=="V3,R16"||b.validation.families.join(",")!=="V3,R19"||b.validation.blockLengths.join(",")!=="2,4")issue();
 for(const d of [b.strategies,b.validation])if(d.datasets.map(d=>d.id).join(",")!=="M5,Favorita")issue();
 for(const p of b.strategies.protocols){if(p.candidates.join(",")!==expected[p.id].join(",")||p.contexts.map(c=>c.dataset).join(",")!=="M5,Favorita")issue();for(const c of p.contexts)if(c.rows[0].setting!=="Dataset / protocol"||c.rows[0].selectedDesign!==c.dataset+" / "+p.id||c.rows[1].setting!=="Candidates"||c.rows[1].selectedDesign!==p.candidates.join(", "))issue();}
 if(b.strategies.familiesTable.rows.map(r=>r.strategy).join("|")!=="HorizonOnly|HorizonRegime|EqualWeight / SeasonalBlend|DevConvexBlend|DirectPooledHGB|MetaHardClassifier / MetaLossBlend")issue();
 if(b.validation.evidenceTable.rows.map(r=>r.evidence).join("|")!=="A · Artifact verification|B · Workflow replay|C · Independent reproduction|D · Prospective validation"||b.validation.evidenceTable.rows.some((r,i)=>i<2?!r.doesNotEstablish:!r.currentClaim))issue();
 if(b.validation.protocolTable.rows.map(r=>r.item).join("|")!=="Bootstrap|Multiplicity|Interval interpretation|Replication threshold|Unavailable inference|Leakage prevention|Rolling evaluation")issue();
});

const AnnualModel=z.enum(["TimesFM 3.0","ETS","Seasonal Naive"]);
const AnnualScores={model:AnnualModel,wape:number,mae:number,rmse:number};
const Phase8Schema=z.object({
 annual:z.object({
  yearly:z.array(z.object({...AnnualScores,year:z.union([z.literal(2014),z.literal(2015)]),trainWeeks:z.union([z.literal(104),z.literal(156)]),forecastWeeks:z.literal(52)}).strict()).length(6),
  pooled:z.array(z.object(AnnualScores).strict()).length(3),yearlySource:text,pooledSource:text
 }).strict().superRefine((a,ctx)=>{
  const pairs=a.yearly.map(r=>r.year+":"+r.model);
  if(new Set(pairs).size!==6||new Set(a.pooled.map(r=>r.model)).size!==3||a.yearly.some(r=>r.trainWeeks!==(r.year===2014?104:156)))ctx.addIssue({code:"custom",message:"Annual origin cohort mismatch"});
 }),
 questions:z.object({id:z.literal("FR-OV-QUESTIONS"),title:text,source:text,rows:z.array(z.object({question:text,design:text,boundary:text}).strict()).length(4)}).strict(),
 families:z.object({id:z.literal("FR-OV-MODELS"),title:text,source:text,rows:z.array(z.object({family:text,role:text}).strict()).length(4)}).strict(),
 ablationChanges:z.array(z.object({label:text,changePP:z.number().finite()}).strict()).length(5)
}).strict();
export type Phase8Data=z.infer<typeof Phase8Schema>;

export const PilotSchema = z.object({
  schemaVersion:z.literal(8), phase8:Phase8Schema, batch6:Batch6Schema, batch5:Batch5Schema, batch4:Batch4Schema, batch3:Batch3Schema, batch2:Batch2Schema, batch1:Batch1Schema, evidencePolicy:z.literal("public-only"),
  provenance:z.object({sourceVersion:text,sources:z.array(z.object({name:z.enum(["capstone_summary.json","warehouse_operations.json","final_research_methods.json","manifest.json"]),sha256:z.string().regex(/^[a-f0-9]{64}$/)}).strict()).length(4)}).strict(),
  overview:z.object({cohort:text,informationRule:text,source:text,weeks:z.literal(51),bestWape:z.literal(12.48),baselineWape:z.literal(19),improvementPP:z.literal(6.52),models:z.array(z.object({id:text,label:text,wape:number}).strict()).length(4),dataset:z.object({name:text,records:number,products:number,warehouses:number,categories:number,period:text}).strict(),interval:z.object({target:number,observed:number,covered:number,observations:number,cohort:text,source:text,warehouses:z.array(z.object({name:text,coverage:number,observations:number}).strict()).length(4)}).strict(),alerts:z.object({precision:number,recall:number,falseAlerts:number,captured:number,triggered:number,observations:number,cohort:text,source:text}).strict()}).strict(),
  experiments:z.array(ExperimentSchema).length(4),
  research:z.object({question:text,context:text,limitations:text,datasets:z.array(z.object({id:z.enum(["M5","Favorita"]),description:text}).strict()).length(2),workstreams:z.array(WorkstreamSchema).length(4)}).strict(),
}).strict().superRefine((d,ctx)=>{
 const unique=(values:string[])=>new Set(values).size===values.length;
 if(!unique(d.experiments.map(e=>e.id))||!unique(d.research.datasets.map(e=>e.id))||!unique(d.research.workstreams.map(e=>e.id))||!unique(d.provenance.sources.map(e=>e.name)))ctx.addIssue({code:"custom",message:"Duplicate registry entries"});
 for(const e of d.experiments){
  if(!unique(e.metrics)||!e.metrics.includes("wape"))ctx.addIssue({code:"custom",message:"Invalid metric registry"});
  for(const key of e.metrics){const summary=e.summaries[key];const best=e.models.find(m=>m.id===summary?.bestModelId);const baseline=e.models.find(m=>m.id===e.baselineId);if(!summary||!best||!baseline||best.scores[key]!==summary.best||baseline.scores[key]!==summary.baseline)ctx.addIssue({code:"custom",message:"Invalid metric references"});}
 }
 if(d.research.workstreams.find(w=>w.id==="forecast-horizons")?.design.length!==4)ctx.addIssue({code:"custom",message:"Incomplete horizon design"});
});
export type PilotData = z.infer<typeof PilotSchema>;
export type HorizonWeeks=z.infer<typeof HorizonWeeksSchema>;
export type PreprocessingConfiguration=z.infer<typeof PreprocessingConfigurationSchema>;
export type StrategyProtocol=z.infer<typeof StrategyProtocolSchema>;
export type InferenceFamily=z.infer<typeof InferenceFamilySchema>;
export type BlockLength=z.infer<typeof BlockLengthSchema>;
export type Batch6Data=PilotData["batch6"];
export type Batch5Data=PilotData["batch5"];
export type Batch4Data=PilotData["batch4"];
export type Batch3Data=PilotData["batch3"];
export type Batch2Data=PilotData["batch2"];
export type Batch1Data=PilotData["batch1"];
export type Experiment = z.infer<typeof ExperimentSchema>;
export type Model = z.infer<typeof ModelSchema>;
export type Workstream = z.infer<typeof WorkstreamSchema>;
export function modelScore(model:Model,metric:Metric):number { const value=model.scores[metric];if(value===undefined)throw new Error("Unsupported metric");return value; }
export const metricLabels:Record<Metric,string>={wape:"WAPE",mae:"MAE",rmse:"RMSE"};
export const metricUnits:Record<Metric,string>={wape:"%",mae:"order-demand units",rmse:"order-demand units"};
export const formatNumber=(value:number,digits=2)=>new Intl.NumberFormat("en-US",{minimumFractionDigits:digits,maximumFractionDigits:digits}).format(value);
export const formatScore=(value:number,metric:Metric)=>formatNumber(value)+(metric==="wape"?"%":"");
export const legacyBase=process.env.NEXT_PUBLIC_STREAMLIT_URL||"http://127.0.0.1:18541";
export const legacyLink=(slug:string)=>legacyBase.replace(/\/$/,"")+"/?page="+encodeURIComponent(slug);
export function colorForModel(label:string):string {if(/naive/i.test(label))return "#97a5b5";if(/xgboost/i.test(label))return "#168a84";if(/random forest|\bRF\b/i.test(label))return "#5078b6";if(/timesfm/i.test(label))return "#8171aa";if(/sarima|arima/i.test(label))return "#66798f";return "#758ba3";}

export function methodPageLink(id:Workstream["id"],dataset:string):string{return "?page="+id+"&dataset="+(dataset==="Favorita"?"Favorita":"M5")+(["forecast-horizons","numerical-stability"].includes(id)?"&horizon=52":"");}
