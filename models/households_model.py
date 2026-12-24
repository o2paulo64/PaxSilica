"""Nine hypothetical exposure profiles. No interviews or inferred eligibility."""
if __package__:
    from .power_model import CUTOFF, SHOCKS, check, cli
    from .fiscal_jobs_model import clark_split, hb_11758_split
else:
    from power_model import CUTOFF, SHOCKS, check, cli
    from fiscal_jobs_model import clark_split, hb_11758_split

# INT-CHATGPT-009 E07, PIDS DP 2026-01 Table 9, monthly family of five,
# 2023 PHP. Keep separate from nominal 2026 wages and tariff changes.
CUTS = (13_873, 27_746, 55_492, 97_111, 166_476, 277_460)
STRATA = ("poor", "low", "lower-middle", "middle-middle", "upper-middle", "upper", "rich")
# E05 / DR-36 NWPC RTWPB-III-27 Tarlac, current then 2026-12-30.
DAILY = {"non_agriculture": (600, 645), "agriculture": (570, 615), "retail": (590, 635)}
# L04 HRW 2026-11-16. One farmer's reported offer in Binyayan, O'Donnell.
FARM_OFFER_PHP_HA = 300_000

# Wave 2 brief, 2026-12-24. Common units allow like-for-like shocks without
# assigning typical consumption, professional wages, parcels or employment.
# The work channel is an incremental day of work or a payroll cost for a firm.
PROFILES = (
    ("Tarlac minimum-wage family", "household", "non_agriculture",
     "Paid shifts depend on hiring and hours. The statutory increase is independent of the project."),
    ("Irrigated Tarlac farm household", "household", "agriculture",
     "Farm wages differ from crop income. Irrigation loss could recur after a one-time payment."),
    ("Indigenous Ayta household", "household", None,
     "Land access, collective rights, consent and livelihood losses need community-specific evidence."),
    ("Metro Manila middle-income family", "household", None,
     "Compare the middle-middle family band only in 2023 prices. Grid exposure depends on supply contracts."),
    ("Software engineer in Rizal", "household", None,
     "Local hiring and remote work depend on procurement and skills. No occupation salary assumed."),
    ("Graduate electrical engineer", "household", None,
     "Distinguish temporary commissioning work from an ongoing operations post."),
    ("Clark small shop", "enterprise", "retail",
     "Extra foot traffic must cover electricity and payroll. A Tarlac-side shop is assumed."),
    ("Filipino semiconductor supplier", "enterprise", None,
     "Only incremental order margin after inputs can cover higher energy and hiring costs."),
    ("Real-estate or industrial developer", "enterprise", None,
     "Tenancy, development obligations and land costs determine returns. No assumed appreciation."),
)


def exposure(kwh_month, shock, *, paid_days=None, daily_pay=None, firm=False,
             incremental_margin=None, farm_hectares=None):
    """Partial monthly channels. One-time farm analogue stays outside recurring cash."""
    bill = check(kwh_month) * check(shock)
    for value in (paid_days, daily_pay, incremental_margin, farm_hectares):
        if value is not None:
            check(value)
    labor = None if paid_days is None or daily_pay is None else paid_days * daily_pay
    if firm:
        partial = None if labor is None or incremental_margin is None else incremental_margin - labor - bill
    else:
        partial = None if labor is None else labor - bill
    return {"kWh_month": kwh_month, "shock_PHP_kWh": shock, "extra_bill_PHP_month": bill,
            "extra_paid_days": paid_days, "daily_pay_PHP": daily_pay,
            "wage_receipt_PHP_month": None if firm else labor,
            "payroll_cost_PHP_month": labor if firm else None,
            "margin_needed_to_cover_bill_and_payroll_PHP": bill + labor if firm and labor is not None else None,
            "partial_monthly_change_PHP": partial,
            "one_time_farm_offer_analogue_PHP": (None if farm_hectares is None else
                                               farm_hectares * FARM_OFFER_PHP_HA)}


def profile(name, kind, sector, channel):
    firm = kind == "enterprise"
    # No assigned income. One Tarlac non-agricultural workday is a common
    # comparison unit where no sector baseline applies, never an occupational rate.
    today, later = DAILY[sector or "non_agriculture"]
    return {"name": name, "kind": kind, "channel": channel, "Tarlac_sector_if_applicable": sector,
            "observed_monthly_income_or_margin_PHP": None, "observed_kWh_month": None,
            "actual_compensation_PHP": None, "actual_transfer_PHP": None,
            "workday_basis": sector or "Tarlac non-agricultural equivalent only",
            "bill_only_per_100_kWh_PHP_month": [100 * shock for shock in SHOCKS],
            "per_100_kWh_and_one_extra_workday": [
                {"wage_period": label, **exposure(100, shock, paid_days=1, daily_pay=pay,
                                                   firm=firm, farm_hectares=1 if sector == "agriculture" else None)}
                for label, pay in (("at_cutoff", today), ("from_2026-12-30", later)) for shock in SHOCKS]}


def results():
    return {"cutoff": CUTOFF, "hypothetical_profiles": [profile(*p) for p in PROFILES],
            "shock_PHP_kWh": SHOCKS,
            "PIDS_family_of_five_monthly_PHP_2023": [
                {"stratum": label, "lower": lo, "upper": hi}
                for label, lo, hi in zip(STRATA, (None, *CUTS), (*CUTS, None))],
            # Constant-price stress only. No inflation series or inferred 2026 band.
            "if_shocks_also_in_2023_PHP": [
                {"family_income_at_cut_PHP_month": cut, "per_100_kWh_at_shock_PHP_kWh": shock,
                 "fraction_of_income": 100 * shock / cut}
                for cut in CUTS for shock in SHOCKS],
            "Tarlac_daily_PHP": {sector: {"at_cutoff": now, "from_2026-12-30": later,
                                          "statutory_gain_per_day": later - now}
                                 for sector, (now, later) in DAILY.items()},
            # A07 RA 9400 §2 (2007), DOC-008 HB 11758 §28 (proposed), QST-010.
            # Conditional statutory comparators only; no verified Capas allocation.
            "if_Capas_were_eligible_host_per_million_PHP_gross": clark_split(1e6),
            "if_proposed_HB_11758_sec28_enacted_per_million_PHP_gross": hb_11758_split(1e6)}


def summary(data):
    sample = data["hypothetical_profiles"][0]["per_100_kWh_and_one_extra_workday"]
    charges = ", ".join(f"{x['extra_bill_PHP_month']:g}" for x in sample if x["wage_period"] == "at_cutoff")
    return (f"{len(data['hypothetical_profiles'])} profiles. Per 100 kWh, extra PHP/month {charges}.\n"
            "The Dec 30 wage step is prospective. Actual hiring, compensation and Capas transfers unknown.")


if __name__ == "__main__":
    cli(__doc__, results, summary)
