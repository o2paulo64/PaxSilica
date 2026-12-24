"""Luzon load, solar and bill sensitivities. No dispatch or allocation forecast."""
import argparse
import json
import math
from itertools import product

CUTOFF = "2026-12-24 Asia/Manila"
HOURS = 365 * 24
# Wave 2 brief, 2026-12-24. Hypothetical axes, including bill shocks.
IT_MW = (50, 100, 250, 500, 1000, 2000, 3000)
UTILIZATION = (.60, .75, .85)
PUE = (1.25, 1.40, 1.60)
COINCIDENCE = (.85, 1.)
SHOCKS = (.25, .50, 1.)

# INT-CHATGPT-006, Track B G11–15, G20, G23. Stocks, peaks and
# a single alert snapshot have distinct dates and measurement boundaries.
BASELINE = {
    "DOE_installed_dependable_MW": {"2024": [21232, 18770], "2025": [23344, 20340],
                                    "2026-08-31": [23410, 20458]},
    "DOE_annual_peak_MW": {"2024": 14016, "2025": 13839},
    "IEMOP_peak_MW_through_2026_05": 14359,
    "alert_2026_05_14_available_MW": 12479,
    "alert_2026_05_14_projected_MW": 12595,
    "PH_coal_gross_import_ratio_2024": 21299.76 / 24632.45,  # ktoe, all sectors
    "PH_coal_net_import_ratio_2024": (21299.76 - 4157.47) / 24632.45,
    # G10 TDP 2026–2050 and G05 DOE DC2025-04-0008 §§3.4, 4.3
    "Capas_planned": {"kV": 230, "transformers_MVA": [300, 300], "delayed_to": "2035-06"},
    "new_direct_connection_min_kV": 69, "applicant_connection_in_TNP_RAB": False,
    "proposed_HB_11758_sec19_note": (
        "Filed bill (not law; DOC-008 p.14) permits Congress-appropriated National Government "
        "interconnection funding and AIDA retained-income payment of Locator transmission charges "
        "treated as non-cross-subsidy under RA 9136; both permissive, no GAA appropriation shown."
    ),
    "binding_site_service_MW": None,  # QST-006
}
# INT-CHATGPT-007 G24 p.75, residential, commercial, industrial class averages.
RATES = {
    "2024": {"Meralco": (12.14, 10.14, 8.86), "Clark Electric": (6.70, 6.65, 6.50)},
    "2025": {"Meralco": (13.42, 11.48, 10.04), "Clark Electric": (6.71, 6.64, 6.48)},
}
# Preliminary FX only, audit §3.2 / INT-CHATGPT-020 G25 Table 13, G27 SEFI.
# December uses Dec 1–17, not full month. No automatic cross-date fallback.
BSP = {"2024": 57.2907, "2025": 57.5051, "2026-05": 61.441, "2026-12-01/17": 64.029}


def check(value, lower=0, upper=math.inf):
    if type(value) not in (int, float) or not math.isfinite(value) or not lower <= value <= upper:
        raise ValueError(f"Expected a finite number in [{lower}, {upper}], got {value!r}")
    return value


def tariffs():
    # G20 May 2026 WESM and G26 Dec 2026 Shin Clark 69 kV, VAT excluded.
    def price(php, period):
        return {"PHP_kWh": php, "BSP_period": period, "preliminary_USD_kWh": php / BSP[period]}

    return {
        "preliminary_BSP_PHP_per_USD": BSP,
        "class_averages": {
            year: {du: {c: price(p, year) for c, p in zip(
                ("residential", "commercial", "industrial"), rates)}
                for du, rates in utilities.items()} for year, utilities in RATES.items()},
        "WESM_2026_05": price(7.02, "2026-05"),
        "Shin_Clark_2026_12_ex_VAT": {
            "purchased_power_only": price(6.6980, "2026-12-01/17"),
            "distribution_PHP_kWh": .6831, "distribution_PHP_kW": 246.02},
    }


def load(rated_IT_MW, utilization, pue, coincidence):
    it_average = check(rated_IT_MW) * check(utilization, 0, 1)
    peak = rated_IT_MW * check(pue, 1)
    coincident = peak * check(coincidence, 0, 1)
    available = BASELINE["alert_2026_05_14_available_MW"]
    stressed = BASELINE["alert_2026_05_14_projected_MW"] + coincident
    return {
        "rated_IT_MW": rated_IT_MW, "utilization": utilization, "PUE": pue,
        "annual_IT_MWh": it_average * HOURS, "annual_facility_MWh": it_average * pue * HOURS,
        "facility_peak_MW": peak, "peak_coincidence": coincidence,
        "coincident_MW": coincident,
        "share_of_May_YTD_peak": coincident / BASELINE["IEMOP_peak_MW_through_2026_05"],
        "alert_balance_MW_if_all_grid_no_new_supply": available - stressed,
        "alert_margin_fraction_if_all_grid": (available - stressed) / stressed,
    }


# CAP-009 2026-07-23 L171–187. The planning number is hub-wide, already facility MW.
def solar(capacity_factor, facility_MW=3000, solar_MW=500):
    avg = check(solar_MW) * check(capacity_factor, 0, 1)
    return {"solar_nameplate_MW": solar_MW, "CF": capacity_factor, "solar_mean_MW": avg,
            "flat_facility_MW": check(facility_MW), "flat_demand_TWh_year": facility_MW * HOURS / 1e6,
            "mean_shortfall_MW": max(0, facility_MW - avg),
            "night_solar_MW_without_storage": 0, "night_backup_MW": facility_MW,
            "share_of_Aug_dependable": facility_MW / BASELINE["DOE_installed_dependable_MW"]["2026-08-31"][1],
            "share_of_2025_peak": facility_MW / BASELINE["DOE_annual_peak_MW"]["2025"]}


def incidence(wesm_delta_php_kwh, exposed_fraction, shared_network_php_year,
              billed_kwh_year, customer_kwh_month):
    """Incremental pass-through only. Shared cost excludes applicant assets."""
    if check(billed_kwh_year) == 0:
        raise ValueError("Positive billed energy required")
    energy = check(wesm_delta_php_kwh, -math.inf) * check(exposed_fraction, 0, 1)
    network = check(shared_network_php_year) / billed_kwh_year
    return {"WESM_delta_PHP_kWh": wesm_delta_php_kwh, "exposed_fraction": exposed_fraction,
            "shared_network_PHP_year": shared_network_php_year, "billed_kWh_year": billed_kwh_year,
            "customer_kWh_month": check(customer_kwh_month), "energy_delta_PHP_kWh": energy,
            "network_delta_PHP_kWh": network, "bill_delta_PHP_month": (energy + network) * customer_kwh_month}


def results():
    # Unit sensitivities per 100 kWh, network normalization per GWh billed.
    # INT-CHATGPT-002 MO 47 n.8 (2026-05-21) independent supply is stronger
    # than G05 RAB exclusion. A grid-connected PPA can retain price exposure.
    return {"cutoff": CUTOFF, "baseline": BASELINE, "tariffs": tariffs(),
            "hypothetical_loads": [load(*row) for row in product(IT_MW, UTILIZATION, PUE, COINCIDENCE)],
            "solar_stress": [solar(cf) for cf in (.18, .20, .22)],
            "hypothetical_incidence": {
                "independent_embedded_PPA_no_spillover": incidence(0, 0, 0, 1e6, 100),
                "direct_connect_grid_price_only": [incidence(d, 1, 0, 1e6, 100) for d in SHOCKS],
                "pooled_grid": [incidence(d, f, 250_000, 1e6, 100)
                                for d, f in product(SHOCKS, (0, .5, 1))],
                "actual_bill_delta_PHP_month": None}}


def cli(description, build, summary):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--json", action="store_true", help="print all scenarios and inputs")
    args = parser.parse_args()
    data = build()
    print(json.dumps(data, ensure_ascii=False, sort_keys=True, allow_nan=False) if args.json
          else f"{CUTOFF} | Hypothetical sensitivities\n{summary(data)}")


def summary(data):
    cases = data["solar_stress"]
    return (f"{len(data['hypothetical_loads'])} IT cases. Flat 3 GW uses {cases[0]['flat_demand_TWh_year']} TWh/year.\n"
            f"500 MW solar averages {cases[0]['solar_mean_MW']:g}–{cases[-1]['solar_mean_MW']:g} MW. "
            f"Night backup without storage {cases[0]['night_backup_MW']} MW.\n"
            "Actual bill change unknown. See --json for dedicated and pooled cases.")


if __name__ == "__main__":
    cli(__doc__, results, summary)
