"""Pax Silica screening calculations, Python 3.10+, standard library only.

Run python model.py. Inputs load from the copy of inputs.json beside the script.
These are arithmetic diagnostics, never a probability-weighted site forecast.
"""
from pathlib import Path
import argparse
import json
import math
BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / 'inputs.json').read_text(encoding='utf-8'))
SQM_PER_ACRE = 4046.8564224
HOURS = 365 * 24
# A30, NIRC 24(A)(2)(a), effective 2023. (income floor, base tax, marginal rate).
TAX = [(0,0,0),(250000,0,.15),(400000,22500,.20),(800000,102500,.25),
       (2000000,402500,.30),(8000000,2202500,.35)]

def number(name, year=None):
    found = [r for r in DATA if r["parameter"] == name and (year is None or str(r["year"]) == str(year))]
    if len(found) != 1:
        raise ValueError(f"Choose a unique parameter and date: {name} {year}")
    v = found[0]["value"]
    if v is None:
        raise ValueError(f"NOT FOUND: {name}")
    return v

def finite(v):
    return type(v) in (int,float) and math.isfinite(v)

def tax(income):
    if not finite(income) or income < 0:
        raise ValueError("Nonnegative annual taxable income required")
    floor, base, rate = next(t for t in reversed(TAX) if income >= t[0])
    return base + (income-floor)*rate

def monthly_equivalent(total, population):
    if not finite(total) or not finite(population) or total <= 0 or population <= 0:
        raise ValueError("Positive annual target and workers required")
    due = total/population
    floor, base, rate = next(t for t in reversed(TAX) if due >= t[1])
    return (floor+(due-base)/rate)/12

def cooling(it_mw, utilization, pue, wue):
    if not all(finite(v) for v in (it_mw,utilization,pue,wue)) or not (0<=utilization<=1 and it_mw>=0 and pue>=1 and wue>=0):
        raise ValueError("Invalid load, utilization, PUE or WUE")
    kwh = it_mw*1000*utilization*HOURS
    return {"facility_GWh_year": kwh*pue/1e6,"water_m3_year":kwh*wue/1000,"water_MLD":kwh*wue/365e6}

def compare(options):
    """Incremental NPV. Each series starts at t=0. Do not silently fill missing amounts."""
    if not isinstance(options,dict):
        raise ValueError("Expected a comparison object")
    rate = options.get('discount_rate')
    a,b = options.get('proposal_net_php'), options.get('alternative_net_php')
    if not (isinstance(a,list) and isinstance(b,list) and a and len(a)==len(b)):
        raise ValueError("Equal nonempty dated series required")
    if not finite(rate) or rate <= -1 or not all(finite(v) for v in a+b):
        raise ValueError("NOT FOUND: supply every annual value and a valid discount rate explicitly")
    return sum((x-y)/(1+rate)**t for t,(x,y) in enumerate(zip(a,b)))

def results(mw=100, utilization=1, takeup=1, options=None):
    if not finite(takeup) or not 0<=takeup<=1:
        raise ValueError("Take-up fraction must be between 0 and 1")
    n=number
    area=n("proposed_acres")*SQM_PER_ACRE
    floor=area*n("sppi_annual_floor")*n("relief_years")*takeup
    jobs=[n("direct_low"),n("direct_high"),n("direct_high")+n("indirect_high")]
    out={"assumptions":{"it_mw":mw,"utilization":utilization,"alternative_takeup":takeup,
        "hours_year":HOURS,"overlap_assumption_last_jobs_row":"none, stress only"},
        "area_ha":area/1e4, "excess_conditional_ha":area/1e4-n("public_corporate_ceiling"),
        "remaining_after_open_space_ha":area/1e4*(1-n('open_space_floor')/100),
        "gross_grace_comparator_php":floor, "ex_vat_grace_comparator_php":floor/(1+n("sppi_vat")/100),
        "flat_php_m2_per_paid_year":{str(t):n('lease_headline')/area/t for t in
            [n('rent_headline_horizon'),n('rent_headline_horizon')-n("relief_years")]},
        "metro_sale_nominal_pct":sum(n("metro_sale_item_"+str(i)) for i in range(1,17)),
        "monthly_taxable_equivalent_php":{str(j):{q:monthly_equivalent(n('worker_tax_'+q),j)
            for q in ('low','high')} for j in jobs},
        "tax_php_utilities_pay_sensitivity":tax(n("utilities_engineer")*12)*n("direct_high"),
        "cooling_singapore_withdrawal":cooling(mw,utilization,n("aws_sg_pue_2025"),n("aws_sg_wue_2025")),
        "cooling_apac_cooling_humidification":cooling(mw,utilization,n("ms_apac_pue_2025"),n("ms_apac_wue_2025")),
        "hub_water_to_wells_capacity_ratio":[n('hub_water_'+q)/n('ncc_deep_wells_max') for q in ('low','high')],
        "hub_water_million_m3_year_if_continuous":[n('hub_water_'+q)*365/1000 for q in ('low','high')],
        "hub_full_draw_TWh_year":n("pax_initial_full_development_estimate")*HOURS/1e6,
        "hub_to_2025_peak_pct":100*n("pax_initial_full_development_estimate")/n("luzon_peak_mw","2025"),
        "hub_to_aug_2026_dependable_pct":100*n("pax_initial_full_development_estimate")/n("luzon_dependable_mw","2026-08-31"),
        "ph_coal_gross_import_ratio":n("ph_coal_imports")/n("ph_coal_supply"),
        "ph_coal_net_import_ratio":(n("ph_coal_imports")-n("ph_coal_exports"))/n("ph_coal_supply"),
        "ph_lng_gas_ratio":n("ph_gas_lng_imports")/n("ph_gas_supply"),
        "class_usd_per_kwh":{}, "fuel_share_pct":{},
        "incremental_npv_php":None if options is None else compare(options),
        "npv_status":"NOT FOUND" if options is None else "user-supplied comparison"}
    for y in ("2024","2025"):
        out['fuel_share_pct'][y]={f:100*n("luzon_generation_"+f,y)/n("luzon_generation_total",y)
            for f in ('coal','oil','natural_gas','renewable')}
        out['class_usd_per_kwh'][y]={f"{du}_{c}":n(f"{du}_{c}_average",y)/n("bsp_php_per_usd",y)
            for du in ('meralco','clark_electric') for c in ('industrial','commercial','residential')}
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--it-mw",type=float,default=100,help="IT nameplate only, not the hub-wide planning load")
    p.add_argument("--utilization",type=float,default=1.0,help="Average IT load divided by nameplate")
    p.add_argument("--takeup",type=float,default=1.0,help="Illustrative occupied fraction under the alternative")
    p.add_argument("--comparison",type=Path,help="Optional complete JSON for two dated net series")
    args=p.parse_args()
    options=json.loads(args.comparison.read_text(encoding="utf-8")) if args.comparison else None
    print(json.dumps(results(args.it_mw,args.utilization,args.takeup,options),indent=2,allow_nan=False))
