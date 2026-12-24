"""Lease, employment and tax counterfactuals. No inferred public valuation."""
import math
from itertools import product

if __package__:
    from .power_model import CUTOFF, IT_MW, check, cli
else:
    from power_model import CUTOFF, IT_MW, check, cli

# DSP-005 DOC-001 (2026-04-09), DOC-007 conditional acceptance (2026-04-16).
AREA_M2 = 4000 * 4046.8564224
AREA_HA = AREA_M2 / 10_000
TERMS = {"year_3_plus_PHP_m2_year": None, "duration_years": None, "advance_PHP": None,
         "capex_floor_PHP": None, "escalation_fraction": None, "sublease_share": None}
# CLM-008 / DSP-006 CAP-009 2026-07-23 L65–77 and SRC-071/072.
JOBS = (130_000, 190_000)
TARGETS = (68e9, 75e9)
# INT-CHATGPT-011 A30 RA 10963 §5 NIRC §24(A)(2)(a), 2023-01-01 onward.
TAX = ((0, 0, 0), (250_000, 0, .15), (400_000, 22_500, .20),
       (800_000, 102_500, .25), (2_000_000, 402_500, .30), (8_000_000, 2_202_500, .35))


def tax(income):
    """Annual ordinary compensation income tax on taxable PHP."""
    check(income)
    floor, base, rate = next(b for b in reversed(TAX) if income >= b[0])
    return base + (income - floor) * rate


def monthly_equivalent(total, population, years=1):
    if not all(check(v) > 0 for v in (total, population, years)):
        raise ValueError("Need positive tax, workers and horizon")
    due = total / years / population
    floor, base, rate = next(b for b in reversed(TAX) if due >= b[1])
    return (floor + (due - base) / rate) / 12


def worker_tax():
    return [{"workers": n, "total_PHP": t, "years": y, "annual_tax_PHP_worker": t / y / n,
             "monthly_taxable_PHP_worker": monthly_equivalent(t, n, y)}
            for y, n, t in product((1, 25), JOBS, TARGETS)]


def lease_benchmark(takeup=1):
    """DSP-005 SRC-047 (2024-10) pp.3–6,41–42 and SRC-048 (2024-11-11)."""
    scaled_area = AREA_M2 * check(takeup, 0, 1)
    annual = scaled_area * 80
    return {
        "gross_ha": AREA_HA, "DOC_001": {"grace_years": 2, **TERMS},
        "IE1_linear_comparator": {
            "takeup": takeup, "original_ha": 100, "grace_years": 3,
            "PHP_m2_year_incl_VAT": 80, "quoted_PHP_m2_year_ex_VAT": 71.43,
            "escalation": {"first_year": 3, "interval_years": 3, "fraction": .075},
            "initial_sublease_share": .03, "nonrefundable_advance_years": 3,
            "advance_PHP_incl_VAT": annual * 3, "advance_PHP_ex_VAT": annual * 3 / 1.12,
            "two_year_face_rent_PHP_incl_VAT": annual * 2,
            "two_year_face_rent_PHP_ex_VAT": annual * 2 / 1.12,
            "capex_floor_PHP_per_100ha": 2.7e9, "scaled_floor_PHP": 2.7e9 * scaled_area / 1e6,
            "development_deadline_year": 2, "operations_deadline_year": 3,
            "executed_advance_credit_years": None},
        # INV-008. 25-year press horizon, two possible counts of paid years.
        "flat_60B_implied_PHP_m2_year_by_paid_years": {
            str(years): 60e9 / AREA_M2 / years for years in (23, 25)}}


# INT-CHATGPT-001 A22 RA 12066 (2024), amended NIRC §§27,294,301.
def threshold_met(capital_php=None, direct_local_jobs_by_year3=None):
    """Numerical limb only. A sustainable plan and discretionary approval still matter."""
    tests = [check(value) >= minimum for value, minimum in
             ((capital_php, 50e9), (direct_local_jobs_by_year3, 10_000)) if value is not None]
    if any(tests):
        return True
    return False if len(tests) == 2 else None


def corporate_tax(regular_taxable, edr_taxable, gross_earned, local_base, local_rate,
                  years=1, ith_years=0):
    """Constant annual bases in PHP, undiscounted special-package sensitivity."""
    if type(years) is not int or type(ith_years) is not int or not (
            1 <= years <= 40 and 0 <= ith_years <= min(10, years)):
        raise ValueError("Invalid §301 total or ITH duration")
    ordinary = check(regular_taxable) * .25
    edr = check(edr_taxable) * .20
    scit = check(gross_earned) * .05
    # §294 local ordinance during ITH/EDR only. No surcharge on SCIT.
    local = check(local_base) * check(local_rate, 0, .02)
    paid = years - ith_years
    baseline = ordinary * years
    edr_total = edr * paid + local * years
    scit_total = scit * paid + local * ith_years
    return {"years": years, "ITH_years": ith_years, "regular_taxable_PHP_year": regular_taxable,
            "EDR_taxable_PHP_year": edr_taxable, "SCIT_gross_earned_PHP_year": gross_earned,
            "RBE_local_base_PHP_year": local_base, "RBE_local_rate": local_rate,
            "ordinary_CIT_PHP": baseline, "ITH_then_EDR_incl_local_PHP": edr_total,
            "ITH_then_SCIT_incl_ITH_local_PHP": scit_total,
            "ordinary_CIT_minus_EDR_path_PHP": baseline - edr_total,
            "ordinary_CIT_minus_SCIT_path_PHP": baseline - scit_total}


def clark_split(gross_earned):
    """Track B A07 RA 9400 §2 (2007) CFZ comparison only, applicability unknown."""
    return {"gross_earned_PHP": check(gross_earned), "national_PHP": gross_earned * .03,
            "host_LGU_PHP": gross_earned * .02, "actual_Capas_PHP": None}


def hb_11758_split(gross_earned):
    """DOC-008 HB 11758 §28 (filed 2026-10-26, not law) proposed 5% SCIT split comparator."""
    return {"status": "proposed_bill_not_enacted", "gross_earned_PHP": check(gross_earned),
            "national_PHP": gross_earned * .02, "province_PHP": gross_earned * .01,
            "host_LGU_PHP": gross_earned * .01, "AIDA_PHP": gross_earned * .01,
            "actual_Capas_PHP": None,
            "baseline_caveat": (
                "1% host share equals half of RA 9400's 2% CFZ rate only if the same parcel "
                "and activity would otherwise qualify for a 2% host share; RA 9400 §2 applies "
                "within CFZ proper and CREATE MORE/local-tax baselines depend on registration."
            )}


def public_npv(terms=None, proposal_net_php=None, alternative_net_php=None, discount_rate=None):
    """Compare complete user scenarios t=0 through expiry, same PHP price basis."""
    contract = TERMS if terms is None else terms
    if not isinstance(contract, dict):
        raise ValueError("terms must be a mapping")
    missing = [k for k in TERMS if contract.get(k) is None]
    for key, series in (("proposal_net_php", proposal_net_php),
                        ("alternative_net_php", alternative_net_php)):
        if series is None:
            missing.append(key)
        elif not isinstance(series, (list, tuple)):
            raise ValueError("Supply annual cash flows as a list or tuple")
        elif any(v is None for v in series):
            missing.append(key)
    if discount_rate is None:
        missing.append("discount_rate")
    if missing:
        return {"status": "insufficient_data", "missing": missing, "incremental_npv_PHP": None}
    for k in TERMS:
        check(contract[k])
    check(contract["sublease_share"], 0, 1)
    years = contract["duration_years"]
    if type(years) is not int or years < 1 or len(proposal_net_php) != years + 1 or (
            len(alternative_net_php) != years + 1):
        raise ValueError("Supply t=0 through end of term for both scenarios")
    if check(discount_rate, -math.inf) <= -1:
        raise ValueError("Discount rate must exceed -1")
    terms_pv = []
    for t, (a, b) in enumerate(zip(proposal_net_php, alternative_net_php)):
        try:
            factor = (1 + discount_rate)**t
        except OverflowError as exc:
            raise ValueError("Discount factor overflow") from exc
        if factor == 0 or not math.isfinite(factor):
            raise ValueError("Discount factor underflow or overflow")
        terms_pv.append((check(a, -math.inf) - check(b, -math.inf)) / factor)
    value = math.fsum(terms_pv)
    if not math.isfinite(value):
        raise ValueError("Discounted NPV overflow")
    return {"status": "hypothetical", "incremental_npv_PHP": value}


def retention(spend_and_profit, retained_share):
    """Unretained spending can include imports. It is not all repatriated profit."""
    retained = check(spend_and_profit) * check(retained_share, 0, 1)
    return {"spend_and_profit_PHP": spend_and_profit, "retained_fraction": retained_share,
            "domestic_PHP": retained, "external_PHP": spend_and_profit - retained,
            "profit_repatriated_PHP": None}


def employment(mw, target, dc_mw, dc_ha):
    """Required jobs outside DCs if every headline job were a permanent FTE."""
    if not check(mw) or not check(target):
        raise ValueError("Positive capacity and target required")
    remaining_mw = mw - check(dc_mw, 0, mw)
    remaining_ha = AREA_HA - check(dc_ha, 0, AREA_HA)
    # INT-CHATGPT-010 C23 KPMG Ireland 2026 p.145. Comparable MW assumed.
    ops = dc_mw * 1.8
    gap = max(0, target - ops)
    return {"capacity_MW": mw, "DC_MW": dc_mw, "DC_ha": dc_ha, "target_jobs": target,
            "target_per_gross_ha": target / AREA_HA, "target_per_MW": target / mw,
            "Irish_proxy_DC_ops_FTE": ops, "remaining_FTE_required": gap,
            "ATP_or_other_required_FTE_ha": gap / remaining_ha if remaining_ha else None,
            "ATP_or_other_required_FTE_MW": gap / remaining_mw if remaining_mw else None}


def results():
    # INT-CHATGPT-011 sensitivity only, E13 Aug 2024 occupational figure.
    # QST-005: no forecast of worker distribution or horizon.
    return {"cutoff": CUTOFF, "leases": lease_benchmark(), "public_NPV": public_npv(),
            "net_fiscal_PHP": None, "worker_tax_scenarios": worker_tax(),
            "if_65806_monthly_taxable_190k_PHP_year": tax(65_806 * 12) * JOBS[1],
            "DSP_006_export_claims_unresolved": {"transcript_PHP": 200e9, "press_USD": 200e9},
            # INV-007/009 2026-07-23 scenario and 2026-12-24 status. No summing stages.
            "capital": {"ambition_USD": [40e9, 70e9], "included_initial_infrastructure_USD": 10e9,
                        "binding_USD": None, "disbursed_USD": None, "cost_per_lasting_job_USD": None,
                        "domestic_retained_USD": None, "profit_repatriated_USD": None},
            # C25 Central Bank of Ireland Q4 2026 Box B. Approximately one third
            # of 2025 operator spend and profit, bounded by the two logical extremes.
            "hypothetical_retention_per_100": [retention(100, share) for share in (0, 1/3, 1)],
            "section_301_numeric_limb_for_project": threshold_met(),
            # Normalize to PHP100 gross. 20% taxable share is 5%/25% break-even.
            "hypothetical_tax_per_100_gross": [
                corporate_tax(base, base, 100, 100, rate, years, holiday)
                for base, rate, (years, holiday) in product((0, 20, 100), (0, .02),
                                                            ((1, 0), (40, 0), (40, 10)))],
            "conditional_CFZ_split_per_100": clark_split(100),
            "proposed_HB_11758_SCIT_split_per_100": hb_11758_split(100),
            "hypothetical_employment": [employment(mw, target, mw * share, AREA_HA * share)
                                        for mw, target, share in product(IT_MW, JOBS, (0, .5, 1))],
            # C27 Oct 2026, pp.2–3. Different units from Irish FTE.
            "NW_Indiana_1GW_model": {"regional_build_job_years": 14_651, "on_site_ops_workers": 300},
            "unverified_intensities": {"Johor_ops_FTE_MW": None, "Singapore_ops_FTE_MW": None,
                                       "PH_ATP_FTE_ha": None}}


def summary(data):
    rows = data["worker_tax_scenarios"]
    lines = []
    for years in (1, 25):
        pay = [r["monthly_taxable_PHP_worker"] for r in rows if r["years"] == years]
        lines.append(f"{years} yr horizon, equal taxable PHP/month {min(pay):,.0f}–{max(pay):,.0f}")
    lease = data["leases"]["IE1_linear_comparator"]
    return "\n".join(lines + [f"IE1 scaled signing advance incl. VAT PHP {lease['advance_PHP_incl_VAT']:,.0f}",
                              f"Public NPV {data['public_NPV']['status']}"])


if __name__ == "__main__":
    cli(__doc__, results, summary)
