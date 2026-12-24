"""On-site water, separate generator-basin water and dry-season storage."""
from itertools import product

if __package__:
    from .power_model import CUTOFF, IT_MW, PUE, UTILIZATION, check, cli, load
else:
    from power_model import CUTOFF, IT_MW, PUE, UTILIZATION, check, cli, load

# INT-CHATGPT-008. L30 PAGASA Clark Airport normals, L25 BCDA IAESP p.1,
# L27 Aug 14 report, CAP-009 Jul 23 L85–87 and G32 SRN 547 p.2.
BASELINE = {
    "Clark_1997_2020_rain_mm": {"annual": 2454.5, "January": 13.6, "August": 695.1},
    "NCC_2018_concession_end_water_demand_m3_day": 200_000,
    "NCC_2018_concession_end_wastewater_m3_day": 150_000,
    "candidate_rivers": ["Cutcut", "O'Donnell", "Bangut"],
    "reported_NCC_well_ceiling_MLD_2026_08": 20,
    "BCDA_industrial_estimate_MLD_2026_07_23": [65, 90],
    "BCDA_impounding_design_then_possible_expansion_MLD": [120, 300],
    "SRN_547_recital_2026": {"MLD": 130, "approx_households": 600_000},
    "permitted_site_draw_MLD": None, "firm_dry_yield_MLD": None,  # QST-006
}
# INT-CHATGPT-008 L33 Microsoft APAC FY2025 cooling/humidification,
# L43 AWS Singapore 2025 withdrawal. Different boundaries, no site measurement.
REFERENCES = {"MS_APAC_cooling_humidification": (1.28, .25),
              "AWS_SG_withdrawal": (1.30, 1.57)}
# Wave 2 stress axes, 2026-12-24. Reuse magnitudes only. These companies
# are not being classified by technology. Reclaimed supply is external makeup.
CASES = {"air_dry_min": (0., 0.), "air_dry_high": (.2, 0.),
         "closed_loop_liquid": (REFERENCES["MS_APAC_cooling_humidification"][1], 0.),
         "evaporative_tropical": (REFERENCES["AWS_SG_withdrawal"][1], 0.),
         "fully_reclaimed_evaporative": (REFERENCES["AWS_SG_withdrawal"][1], 1.)}

# L38 Macknick et al. 2012 Tables 2–3. US tower medians, US gal per
# generated MWh (consumption, withdrawal). Gas CCGT proxy excludes LNG supply chain.
TOWERS = {"coal": (687, 1005), "gas_CCGT": (205, 255)}
L_PER_US_GAL = 3.785411784


def cooling(it_mw, utilization, pue, wue, reclaimed_fraction=0):
    energy = load(it_mw, utilization, pue, 1)
    volume_m3 = energy["annual_IT_MWh"] * check(wue)
    mld = volume_m3 / 365_000
    recycled = mld * check(reclaimed_fraction, 0, 1)
    return {"rated_IT_MW": it_mw, "utilization": utilization, "PUE": pue,
            "annual_facility_MWh": energy["annual_facility_MWh"],
            "WUE_L_per_IT_kWh": wue, "reclaimed_fraction": reclaimed_fraction,
            "water_m3_year": volume_m3, "water_MLD": mld,
            "reclaimed_MLD": recycled, "remaining_makeup_MLD": mld - recycled}


def indirect_generation_water(generated_mwh_year, consumption_l_mwh, withdrawal_l_mwh):
    """A generator's basin only. Withdrawal includes consumption."""
    check(generated_mwh_year)
    check(withdrawal_l_mwh, check(consumption_l_mwh))
    return {"scope": "off-site / grid-basin", "generated_MWh_year": generated_mwh_year,
            "consumption_L_MWh": consumption_l_mwh, "withdrawal_L_MWh": withdrawal_l_mwh,
            "consumption_MLD": generated_mwh_year * consumption_l_mwh / 365e6,
            "withdrawal_MLD": generated_mwh_year * withdrawal_l_mwh / 365e6}


def storage_m3(demand_mld, days, *, inflow_mld=0, losses_mld=0):
    """Constant flows. Defaults explicitly stress no inflow and no storage losses."""
    deficit = check(demand_mld) + check(losses_mld) - check(inflow_mld)
    return 1000 * check(days) * max(0, deficit)


def gross_storage_m3(demand_mld, days, *, inflow_mld=0, losses_mld=0, dead_storage_fraction=0):
    """Gross impounding volume dividing usable storage by (1 - dead_storage_fraction)."""
    dead = check(dead_storage_fraction, 0, 1)
    if dead >= 1:
        raise ValueError("dead_storage_fraction must be strictly less than 1")
    return storage_m3(demand_mld, days, inflow_mld=inflow_mld, losses_mld=losses_mld) / (1 - dead)


def results():
    demand = BASELINE["BCDA_industrial_estimate_MLD_2026_07_23"]
    design = BASELINE["BCDA_impounding_design_then_possible_expansion_MLD"][0]
    recital = BASELINE["SRN_547_recital_2026"]["MLD"]
    # Wave 2 Jan–Apr drawdown stress, 2026-12-24. No rainfall-to-runoff assumption.
    return {"cutoff": CUTOFF, "baseline": BASELINE,
            "concession_end_demand_MLD": BASELINE["NCC_2018_concession_end_water_demand_m3_day"] / 1000,
            "hub_to_reported_well_ceiling": [q / BASELINE["reported_NCC_well_ceiling_MLD_2026_08"]
                                              for q in demand],
            "Jan_Apr_no_inflow_no_losses": [
                {"demand_MLD": q, "days": d, "usable_storage_m3": storage_m3(q, d)}
                for q, d in product((*demand, design, recital), (90, 120))],
            # Illustrative tropical evaporation/seepage (+10 MLD) and 20% dead/lahar-sediment reserve.
            "Jan_Apr_illustrative_loss_and_dead_storage_sensitivity": [
                {"demand_MLD": q, "days": 120, "inflow_MLD": 0, "losses_MLD": 10,
                 "dead_storage_fraction": 0.20,
                 "usable_storage_m3": storage_m3(q, 120, losses_mld=10),
                 "gross_storage_m3": gross_storage_m3(q, 120, losses_mld=10, dead_storage_fraction=0.20)}
                for q in demand],
            "reference_metrics_at_100_IT_MW_full_load": {
                name: cooling(100, 1, *pair) for name, pair in REFERENCES.items()},
            "hypothetical_cooling": [
                {"architecture": name, **cooling(mw, u, p, *CASES[name])}
                for name, mw, u, p in product(CASES, IT_MW, UTILIZATION, PUE)],
            "off_site_single_fuel_no_line_losses": [
                {"technology": tech, "rated_IT_MW": mw, "utilization": u, "PUE": p,
                 **indirect_generation_water(load(mw, u, p, 1)["annual_facility_MWh"],
                                             consume * L_PER_US_GAL, draw * L_PER_US_GAL)}
                for (tech, (consume, draw)), mw, u, p in product(TOWERS.items(), IT_MW, UTILIZATION, PUE)]}


def summary(data):
    return "Jan–Apr usable storage, zero inflow and losses\n" + "\n".join(
        f"{r['demand_MLD']} MLD × {r['days']} days = {r['usable_storage_m3']:,} m³"
        for r in data["Jan_Apr_no_inflow_no_losses"])


if __name__ == "__main__":
    cli(__doc__, results, summary)
