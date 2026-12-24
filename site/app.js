/* ==========================================================================
   Pax Silica — Zero-Backend Interactive Explorer & Audited Calculator
   Dynamically bound to ./graph.json (fallback ../graph/graph.json).
   ========================================================================== */

(function (globalScope) {
  "use strict";

  // ------------------------------------------------------------------------
  // 1. Audited Quantitative Formula Engine (1:1 parity with models/*.py)
  // ------------------------------------------------------------------------
  const HOURS = 365 * 24;
  const AREA_M2 = 4000 * 4046.8564224;
  const AREA_HA = AREA_M2 / 10000;
  const L_PER_US_GAL = 3.785411784;

  const POWER_BASELINE = {
    IEMOP_peak_MW_through_2026_05: 14359,
    alert_2026_05_14_available_MW: 12479,
    alert_2026_05_14_projected_MW: 12595,
    DOE_dependable_MW_2026_08_31: 20458,
    DOE_annual_peak_MW_2025: 13839,
    binding_site_service_MW: null
  };

  const WATER_BASELINE = {
    reported_NCC_well_ceiling_MLD_2026_08: 20,
    BCDA_industrial_estimate_MLD: [65, 90],
    SRN_547_recital_MLD: 130,
    TOWERS: {
      coal: { consumption: 687, withdrawal: 1005 },
      gas_CCGT: { consumption: 205, withdrawal: 255 }
    }
  };

  // RA 10963 §5 NIRC §24(A)(2)(a), 2023-01-01 onward
  const TRAIN_TAX_BRACKETS = [
    [0, 0, 0],
    [250000, 0, 0.15],
    [400000, 22500, 0.20],
    [800000, 102500, 0.25],
    [2000000, 402500, 0.30],
    [8000000, 2202500, 0.35]
  ];

  // PIDS DP 2026-01 Table 9 (2023 PHP, monthly family of 5) & Tarlac RTWPB-III-27
  const PIDS_CUTS = [13873, 27746, 55492, 97111, 166476, 277460];
  const PIDS_STRATA = [
    "poor",
    "low",
    "lower-middle",
    "middle-middle",
    "upper-middle",
    "upper",
    "rich"
  ];
  const TARLAC_DAILY = {
    non_agriculture: { label: "Non-Agriculture", at_cutoff: 600, from_dec30: 645 },
    agriculture: { label: "Agriculture", at_cutoff: 570, from_dec30: 615 },
    retail: { label: "Retail & Service", at_cutoff: 590, from_dec30: 635 }
  };

  const Models = {
    HOURS,
    AREA_M2,
    AREA_HA,
    POWER_BASELINE,
    WATER_BASELINE,
    PIDS_CUTS,
    PIDS_STRATA,
    TARLAC_DAILY,

    powerLoad(ratedITMW, utilization, pue, coincidence) {
      const itAverage = ratedITMW * utilization;
      const peak = ratedITMW * pue;
      const coincident = peak * coincidence;
      const available = POWER_BASELINE.alert_2026_05_14_available_MW;
      const stressed = POWER_BASELINE.alert_2026_05_14_projected_MW + coincident;
      return {
        rated_IT_MW: ratedITMW,
        utilization,
        PUE: pue,
        annual_IT_MWh: itAverage * HOURS,
        annual_facility_MWh: itAverage * pue * HOURS,
        facility_peak_MW: peak,
        peak_coincidence: coincidence,
        coincident_MW: coincident,
        share_of_May_YTD_peak: coincident / POWER_BASELINE.IEMOP_peak_MW_through_2026_05,
        alert_balance_MW_if_all_grid_no_new_supply: available - stressed,
        alert_margin_fraction_if_all_grid: (available - stressed) / stressed
      };
    },

    powerSolar(capacityFactor, facilityMW = 3000, solarMW = 500) {
      const avg = solarMW * capacityFactor;
      return {
        solar_nameplate_MW: solarMW,
        CF: capacityFactor,
        solar_mean_MW: avg,
        flat_facility_MW: facilityMW,
        flat_demand_TWh_year: (facilityMW * HOURS) / 1e6,
        mean_shortfall_MW: Math.max(0, facilityMW - avg),
        night_solar_MW_without_storage: 0,
        night_backup_MW: facilityMW,
        share_of_Aug_dependable: facilityMW / POWER_BASELINE.DOE_dependable_MW_2026_08_31,
        share_of_2025_peak: facilityMW / POWER_BASELINE.DOE_annual_peak_MW_2025
      };
    },

    waterCooling(itMW, utilization, pue, wue, reclaimedFraction = 0) {
      const energy = Models.powerLoad(itMW, utilization, pue, 1);
      const volumeM3 = energy.annual_IT_MWh * wue;
      const mld = volumeM3 / 365000;
      const recycled = mld * reclaimedFraction;
      return {
        rated_IT_MW: itMW,
        utilization,
        PUE: pue,
        annual_facility_MWh: energy.annual_facility_MWh,
        WUE_L_per_IT_kWh: wue,
        reclaimed_fraction: reclaimedFraction,
        water_m3_year: volumeM3,
        water_MLD: mld,
        reclaimed_MLD: recycled,
        remaining_makeup_MLD: mld - recycled
      };
    },

    waterIndirect(generatedMWhYear, consumptionGalMWh, withdrawalGalMWh) {
      const consumptionLMWh = consumptionGalMWh * L_PER_US_GAL;
      const withdrawalLMWh = withdrawalGalMWh * L_PER_US_GAL;
      return {
        scope: "off-site / grid-basin",
        generated_MWh_year: generatedMWhYear,
        consumption_L_MWh: consumptionLMWh,
        withdrawal_L_MWh: withdrawalLMWh,
        consumption_MLD: (generatedMWhYear * consumptionLMWh) / 365e6,
        withdrawal_MLD: (generatedMWhYear * withdrawalLMWh) / 365e6
      };
    },

    waterStorageM3(demandMLD, days, inflowMLD = 0, lossesMLD = 0) {
      const deficit = demandMLD + lossesMLD - inflowMLD;
      return 1000 * days * Math.max(0, deficit);
    },

    waterGrossStorageM3(demandMLD, days, inflowMLD = 0, lossesMLD = 0, deadStorageFraction = 0) {
      if (deadStorageFraction < 0 || deadStorageFraction >= 1) {
        throw new RangeError("deadStorageFraction must be in [0, 1)");
      }
      return Models.waterStorageM3(demandMLD, days, inflowMLD, lossesMLD) / (1 - deadStorageFraction);
    },

    trainTax(income) {
      let matched = TRAIN_TAX_BRACKETS[0];
      for (let i = TRAIN_TAX_BRACKETS.length - 1; i >= 0; i -= 1) {
        if (income >= TRAIN_TAX_BRACKETS[i][0]) {
          matched = TRAIN_TAX_BRACKETS[i];
          break;
        }
      }
      const [floor, base, rate] = matched;
      return base + (income - floor) * rate;
    },

    trainMonthlyEquivalent(totalPHP, population, years = 1) {
      const due = totalPHP / years / population;
      let matched = TRAIN_TAX_BRACKETS[1];
      for (let i = TRAIN_TAX_BRACKETS.length - 1; i >= 0; i -= 1) {
        if (due >= TRAIN_TAX_BRACKETS[i][1]) {
          matched = TRAIN_TAX_BRACKETS[i];
          break;
        }
      }
      const [floor, base, rate] = matched;
      return (floor + (due - base) / rate) / 12;
    },

    leaseBenchmark(takeup = 1) {
      const scaledArea = AREA_M2 * takeup;
      const annual = scaledArea * 80;
      return {
        gross_ha: AREA_HA,
        scaled_ha: scaledArea / 10000,
        DOC_001: {
          grace_years: 2,
          year_3_plus_PHP_m2_year: null,
          duration_years: null,
          advance_PHP: null,
          capex_floor_PHP: null,
          escalation_fraction: null,
          sublease_share: null
        },
        IE1_linear_comparator: {
          takeup,
          original_ha: 100,
          grace_years: 3,
          PHP_m2_year_incl_VAT: 80,
          quoted_PHP_m2_year_ex_VAT: 71.43,
          escalation_fraction: 0.075,
          initial_sublease_share: 0.03,
          nonrefundable_advance_years: 3,
          advance_PHP_incl_VAT: annual * 3,
          advance_PHP_ex_VAT: (annual * 3) / 1.12,
          two_year_face_rent_PHP_incl_VAT: annual * 2,
          two_year_face_rent_PHP_ex_VAT: (annual * 2) / 1.12,
          capex_floor_PHP_per_100ha: 2.7e9,
          scaled_floor_PHP: (2.7e9 * scaledArea) / 1e6
        },
        flat_60B_implied_PHP_m2_year_by_paid_years: {
          "23": 60e9 / AREA_M2 / 23,
          "25": 60e9 / AREA_M2 / 25
        }
      };
    },

    clarkSplit(grossEarned) {
      return {
        gross_earned_PHP: grossEarned,
        national_PHP: grossEarned * 0.03,
        host_LGU_PHP: grossEarned * 0.02,
        actual_Capas_PHP: null
      };
    },

    hb11758Split(grossEarned) {
      return {
        status: "proposed_bill_not_enacted",
        gross_earned_PHP: grossEarned,
        national_PHP: grossEarned * 0.02,
        province_PHP: grossEarned * 0.01,
        host_LGU_PHP: grossEarned * 0.01,
        AIDA_PHP: grossEarned * 0.01,
        actual_Capas_PHP: null
      };
    },

    householdShock(kwhMonth, shockPHPkWh, sector = "non_agriculture") {
      const extraBill = kwhMonth * shockPHPkWh;
      const wage = TARLAC_DAILY[sector] || TARLAC_DAILY.non_agriculture;
      const pids = PIDS_CUTS.map((cut, idx) => ({
        stratum: PIDS_STRATA[idx],
        upper_cut_PHP: cut,
        fraction_of_income: extraBill / cut
      }));
      return {
        kWh_month: kwhMonth,
        shock_PHP_kWh: shockPHPkWh,
        extra_bill_PHP_month: extraBill,
        wage_at_cutoff: wage.at_cutoff,
        wage_from_dec30: wage.from_dec30,
        share_of_daily_wage_now: extraBill / wage.at_cutoff,
        share_of_daily_wage_later: extraBill / wage.from_dec30,
        pids
      };
    }
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { Models };
  }
  if (globalScope) {
    globalScope.PaxSilicaModels = Models;
  }

  // Exit early when required inside Node.js verification scripts
  if (typeof document === "undefined") {
    return;
  }

  // ------------------------------------------------------------------------
  // 2. Formatting & Safety Helpers
  // ------------------------------------------------------------------------
  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function safeUrl(raw) {
    if (typeof raw !== "string") return null;
    const trimmed = raw.trim();
    return /^https?:\/\//i.test(trimmed) ? trimmed : null;
  }

  function isBlank(val) {
    return val === null || val === undefined || String(val).trim() === "";
  }

  function formatNumber(val, decimals = 0) {
    if (!Number.isFinite(val)) return "—";
    return val.toLocaleString("en-US", {
      minimumFractionDigits: decimals,
      maximumFractionDigits: decimals
    });
  }

  function formatPHP(val, decimals = 0) {
    if (!Number.isFinite(val)) return "—";
    return `₱${formatNumber(val, decimals)}`;
  }

  function formatPHPBillion(val, decimals = 3) {
    return `₱${formatNumber(val / 1e9, decimals)}B`;
  }

  function formatUnknownNumeric(val, opts = {}) {
    if (isBlank(val)) {
      return '<span class="unknown-val">Unknown / Unspecified</span>';
    }
    const num = Number(val);
    if (Number.isFinite(num)) {
      const formatted = formatNumber(num, opts.decimals ?? 2);
      return `${opts.prefix || ""}${formatted}${opts.suffix || ""}`;
    }
    return escapeHtml(val);
  }

  function formatLabelToken(token) {
    if (!token) return "—";
    return String(token).replace(/_/g, " ");
  }

  function truncate(str, maxLen) {
    const s = String(str || "");
    return s.length > maxLen ? `${s.slice(0, maxLen - 1)}…` : s;
  }

  // Deterministic PRNG for clean repeatable layout
  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // ------------------------------------------------------------------------
  // 3. Application State
  // ------------------------------------------------------------------------
  const NODE_TYPE_META = {
    entity: { label: "Entity", color: "#244b66", radius: 10 },
    document: { label: "Document", color: "#8c3b2b", radius: 9.5 },
    project: { label: "Project", color: "#265c47", radius: 10.5 },
    investment: { label: "Investment", color: "#7a5c1f", radius: 9 },
    country: { label: "Country", color: "#4a416b", radius: 10 },
    stakeholder: { label: "Stakeholder", color: "#854454", radius: 9 },
    claim: { label: "Claim", color: "#b33a24", radius: 9 },
    open_question: { label: "Open Question", color: "#596068", radius: 8.5 },
    event: { label: "Event", color: "#6b6557", radius: 7.5 },
    source: { label: "Source", color: "#7b848c", radius: 6.5 }
  };

  const DEFAULT_ENABLED_TYPES = new Set([
    "entity",
    "document",
    "project",
    "investment",
    "country",
    "stakeholder",
    "claim",
    "open_question"
  ]);

  const CANONICAL_VERDICTS = [
    "supported",
    "mixed",
    "misleading",
    "false",
    "outdated",
    "insufficient_evidence",
    "unverified"
  ];

  const state = {
    data: null,
    dataOrigin: "",
    nodeById: new Map(),
    sourceById: new Map(),
    activeView: "graph",

    // Graph state
    graph: {
      enabledTypes: new Set(DEFAULT_ENABLED_TYPES),
      certainty: "all",
      search: "",
      connectedOnly: true,
      includeSources: false,
      selectedNodeId: null,
      hoveredNodeId: null,
      positions: new Map(),
      visibleNodes: [],
      visibleEdges: [],
      transform: { x: 0, y: 0, k: 1 },
      draggingNodeId: null,
      panning: false,
      panStart: { x: 0, y: 0, tx: 0, ty: 0 },
      dragMoved: false
    },

    // Claims state
    claims: {
      verdict: "all",
      topic: "all",
      confidence: "all",
      search: "",
      expandedIds: new Set()
    },

    // Countries state
    countries: {
      cohort: "asean",
      search: ""
    },

    // Calculator state
    calc: {
      itMW: 100,
      utilization: 0.75,
      pue: 1.40,
      coincidence: 1.0,
      solarCF: 0.20,
      wue: 1.57,
      reclaimed: 0,
      impMLD: 65,
      impDays: 120,
      impLoss: 10,
      impDead: 0.20,
      trainHorizon: 1,
      workers: 190000,
      taxTargetB: 68,
      takeup: 1.0,
      scitGrossM: 1000,
      shock: 0.50,
      kwh: 200,
      sector: "non_agriculture"
    }
  };

  // ------------------------------------------------------------------------
  // 4. Data Loading (./graph.json -> fallback ../graph/graph.json)
  // ------------------------------------------------------------------------
  async function loadGraphData() {
    const candidates = ["./graph.json", "../graph/graph.json"];
    const errors = [];
    for (const url of candidates) {
      try {
        const res = await fetch(url, { cache: "no-store" });
        if (!res.ok) {
          errors.push(`${url} (HTTP ${res.status})`);
          continue;
        }
        const json = await res.json();
        if (!json || !Array.isArray(json.nodes) || !json.tables) {
          errors.push(`${url} (invalid schema)`);
          continue;
        }
        return { data: json, origin: url };
      } catch (err) {
        errors.push(`${url} (${err.message})`);
      }
    }
    throw new Error(errors.join(" · "));
  }

  function showLoadBanner(message) {
    const banner = document.getElementById("load-banner");
    banner.hidden = false;
    banner.innerHTML = message;
  }

  // ------------------------------------------------------------------------
  // 5. Navigation & Hash Routing
  // ------------------------------------------------------------------------
  function setActiveView(viewName, updateHash = true) {
    const validViews = ["graph", "claims", "countries", "calculator"];
    const nextView = validViews.includes(viewName) ? viewName : "graph";
    state.activeView = nextView;

    document.querySelectorAll(".nav-tab").forEach((tab) => {
      const isMatch = tab.dataset.view === nextView;
      tab.classList.toggle("is-active", isMatch);
      if (isMatch) {
        tab.setAttribute("aria-current", "page");
      } else {
        tab.removeAttribute("aria-current");
      }
    });

    document.querySelectorAll("[data-view-panel]").forEach((panel) => {
      const isMatch = panel.dataset.viewPanel === nextView;
      panel.hidden = !isMatch;
      panel.classList.toggle("is-active", isMatch);
    });

    if (updateHash && window.location.hash !== `#${nextView}`) {
      window.history.replaceState(null, "", `#${nextView}`);
    }

    if (nextView === "graph" && state.data) {
      fitGraphToViewport();
    }
  }

  function initNavigation() {
    document.querySelectorAll("[data-view], [data-view-link]").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.preventDefault();
        const target = el.dataset.view || el.dataset.viewLink;
        setActiveView(target, true);
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    });

    window.addEventListener("hashchange", () => {
      const hashView = window.location.hash.replace(/^#/, "");
      setActiveView(hashView || "graph", false);
    });

    const initialHash = window.location.hash.replace(/^#/, "");
    setActiveView(initialHash || "graph", false);
  }

  // ------------------------------------------------------------------------
  // 6. Overview KPIs & Masthead Population
  // ------------------------------------------------------------------------
  function renderOverviewKPIs() {
    const { data, dataOrigin } = state;
    const tc = (data.summary && data.summary.table_counts) || {};
    const nodeCount = data.nodes.length;
    const edgeCount = data.edges.length;
    const claimsCount = (data.tables.claims || []).length;
    const countriesCount = (data.tables.countries || []).length;
    const sourcesCount = (data.tables.sources || []).length;
    const questionsCount = (data.tables.open_questions || []).length;

    document.getElementById("kpi-nodes").textContent = formatNumber(nodeCount);
    document.getElementById("kpi-edges").textContent = formatNumber(edgeCount);
    document.getElementById("kpi-claims").textContent = formatNumber(claimsCount);
    document.getElementById("kpi-countries").textContent = formatNumber(countriesCount);
    document.getElementById("kpi-sources").textContent = formatNumber(sourcesCount);
    document.getElementById("kpi-questions").textContent = formatNumber(questionsCount);

    document.getElementById("nav-count-graph").textContent = formatNumber(nodeCount);
    document.getElementById("nav-count-claims").textContent = formatNumber(claimsCount);
    document.getElementById("nav-count-countries").textContent = formatNumber(countriesCount);

    const cutoffDate = (data.generated_at_manila || "2026-12-24").slice(0, 10);
    document.getElementById("meta-cutoff").textContent = cutoffDate;

    const schemaVer = data.schema_version || "1.x";
    const stamp = data.generated_at_manila || "2026-12-24";
    const tableCountTotal = Object.keys(tc).length || Object.keys(data.tables).length;
    document.getElementById("dataset-provenance").textContent =
      `Source: ${dataOrigin} · Schema v${schemaVer} · Built ${stamp} · ${tableCountTotal} canonical tables`;
  }

  // ------------------------------------------------------------------------
  // 7. Interactive Knowledge Graph Explorer (SVG + Force Layout)
  // ------------------------------------------------------------------------
  function renderGraphTypeFilters() {
    const container = document.getElementById("graph-type-filters");
    const counts = new Map();
    for (const node of state.data.nodes) {
      counts.set(node.type, (counts.get(node.type) || 0) + 1);
    }

    const order = [
      "entity",
      "document",
      "project",
      "investment",
      "country",
      "stakeholder",
      "claim",
      "open_question",
      "event",
      "source"
    ];

    container.innerHTML = order
      .filter((t) => counts.has(t))
      .map((type) => {
        const meta = NODE_TYPE_META[type] || { label: type, color: "#555" };
        const isActive = state.graph.enabledTypes.has(type);
        return `
          <button type="button" class="type-chip ${isActive ? "is-active" : ""}" data-node-type="${escapeHtml(type)}" aria-pressed="${isActive}">
            <span class="chip-dot" style="background:${meta.color}"></span>
            <span>${escapeHtml(meta.label)}</span>
            <span class="chip-count">${counts.get(type)}</span>
          </button>
        `;
      })
      .join("");

    container.querySelectorAll("[data-node-type]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const type = btn.dataset.nodeType;
        if (state.graph.enabledTypes.has(type)) {
          state.graph.enabledTypes.delete(type);
        } else {
          state.graph.enabledTypes.add(type);
        }
        if (type === "source") {
          state.graph.includeSources = state.graph.enabledTypes.has("source");
          document.getElementById("graph-include-sources").checked = state.graph.includeSources;
        }
        renderGraphTypeFilters();
        rebuildAndRenderGraph(true);
      });
    });
  }

  function computeFilteredGraph() {
    const { enabledTypes, certainty, search, connectedOnly, includeSources } = state.graph;
    const query = search.trim().toLowerCase();

    // Active explicit edges
    const activeEdges = state.data.edges.filter((e) => {
      if (certainty !== "all" && e.certainty !== certainty) return false;
      const src = state.nodeById.get(e.source);
      const tgt = state.nodeById.get(e.target);
      if (!src || !tgt) return false;
      return enabledTypes.has(src.type) && enabledTypes.has(tgt.type);
    });

    const connectedIds = new Set();
    for (const e of activeEdges) {
      connectedIds.add(e.source);
      connectedIds.add(e.target);
    }

    // Optional synthetic citation edges only when raw sources are explicitly included
    const edges = activeEdges.map((e) => ({ ...e, synthetic: false }));
    if (includeSources && enabledTypes.has("source")) {
      const candidateNodeIds = connectedOnly ? connectedIds : new Set(state.data.nodes.map((n) => n.id));
      for (const id of candidateNodeIds) {
        const node = state.nodeById.get(id);
        if (!node || node.type === "source") continue;
        const srcIds = (node.attributes && node.attributes.source_ids) || [];
        for (const sid of srcIds) {
          if (state.nodeById.has(sid)) {
            edges.push({
              id: `CITE-${id}-${sid}`,
              source: id,
              target: sid,
              relation: "CITES",
              certainty: "verified",
              notes: "Linked canonical source citation",
              synthetic: true
            });
            connectedIds.add(id);
            connectedIds.add(sid);
          }
        }
      }
    }

    // Filter nodes
    let nodes = state.data.nodes.filter((n) => {
      if (!enabledTypes.has(n.type)) return false;
      if (connectedOnly && !query && !connectedIds.has(n.id)) return false;
      if (query) {
        const hay = `${n.id} ${n.label} ${n.type} ${JSON.stringify(n.attributes || {})}`.toLowerCase();
        return hay.includes(query);
      }
      return true;
    });

    // If a search matched nodes, also bring in their direct 1-hop neighbors so context stays visible
    if (query) {
      const matchedIds = new Set(nodes.map((n) => n.id));
      const neighborIds = new Set(matchedIds);
      for (const e of edges) {
        if (matchedIds.has(e.source)) neighborIds.add(e.target);
        if (matchedIds.has(e.target)) neighborIds.add(e.source);
      }
      nodes = state.data.nodes.filter((n) => neighborIds.has(n.id) && enabledTypes.has(n.type));
    }

    const visibleNodeIds = new Set(nodes.map((n) => n.id));
    const visibleEdges = edges.filter(
      (e) => visibleNodeIds.has(e.source) && visibleNodeIds.has(e.target)
    );

    return { nodes, edges: visibleEdges };
  }

  function computeLayout(nodes, edges) {
    const pos = state.graph.positions;
    const width = 960;
    const height = 640;
    const cx = width / 2;
    const cy = height / 2;

    const typeAngles = {
      entity: 0,
      document: 0.9,
      project: 1.8,
      investment: 2.5,
      country: 3.2,
      stakeholder: 4.0,
      claim: 4.8,
      open_question: 5.5,
      event: 2.1,
      source: 5.9
    };

    const rng = mulberry32(20261224);
    const items = nodes.map((n, i) => {
      const existing = pos.get(n.id);
      if (existing) {
        return { id: n.id, x: existing.x, y: existing.y, vx: 0, vy: 0 };
      }
      const baseAngle = typeAngles[n.type] ?? 0;
      const jitterAngle = baseAngle + (rng() - 0.5) * 0.85;
      const radius = 140 + (i % 5) * 34 + rng() * 35;
      return {
        id: n.id,
        x: cx + Math.cos(jitterAngle) * radius,
        y: cy + Math.sin(jitterAngle) * radius,
        vx: 0,
        vy: 0
      };
    });

    const idxById = new Map(items.map((item, idx) => [item.id, idx]));
    const count = items.length;
    const ticks = count > 180 ? 55 : count > 90 ? 110 : 175;
    const repulsion = count > 120 ? 2400 : 4200;
    const springLen = count > 120 ? 95 : 122;

    for (let t = 0; t < ticks; t += 1) {
      const alpha = 1 - t / ticks;

      // Pairwise repulsion
      for (let i = 0; i < count; i += 1) {
        const a = items[i];
        for (let j = i + 1; j < count; j += 1) {
          const b = items[j];
          let dx = b.x - a.x;
          let dy = b.y - a.y;
          let distSq = dx * dx + dy * dy;
          if (distSq < 1) {
            dx = (rng() - 0.5) * 2;
            dy = (rng() - 0.5) * 2;
            distSq = 4;
          }
          const dist = Math.sqrt(distSq);
          const force = (repulsion / distSq) * alpha;
          const fx = (dx / dist) * force;
          const fy = (dy / dist) * force;
          a.vx -= fx;
          a.vy -= fy;
          b.vx += fx;
          b.vy += fy;
        }
      }

      // Edge spring attraction
      for (const e of edges) {
        const ai = idxById.get(e.source);
        const bi = idxById.get(e.target);
        if (ai === undefined || bi === undefined) continue;
        const a = items[ai];
        const b = items[bi];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const dist = Math.sqrt(dx * dx + dy * dy) || 1;
        const stiffness = e.synthetic ? 0.025 : 0.055;
        const force = (dist - springLen) * stiffness * alpha;
        const fx = (dx / dist) * force;
        const fy = (dy / dist) * force;
        a.vx += fx;
        a.vy += fy;
        b.vx -= fx;
        b.vy -= fy;
      }

      // Gentle centering gravity + damping
      for (let i = 0; i < count; i += 1) {
        const a = items[i];
        a.vx += (cx - a.x) * 0.012 * alpha;
        a.vy += (cy - a.y) * 0.012 * alpha;
        a.vx *= 0.82;
        a.vy *= 0.82;
        a.x += Math.max(-24, Math.min(24, a.vx));
        a.y += Math.max(-24, Math.min(24, a.vy));
      }
    }

    for (const item of items) {
      pos.set(item.id, { x: item.x, y: item.y });
    }
  }

  function applyViewportTransform() {
    const vp = document.getElementById("graph-viewport");
    const { x, y, k } = state.graph.transform;
    vp.setAttribute("transform", `translate(${x.toFixed(2)}, ${y.toFixed(2)}) scale(${k.toFixed(4)})`);
  }

  function fitGraphToViewport() {
    const svg = document.getElementById("graph-svg");
    const nodes = state.graph.visibleNodes;
    if (!svg || !nodes.length) return;
    const rect = svg.getBoundingClientRect();
    const w = rect.width || 900;
    const h = rect.height || 620;

    let minX = Infinity;
    let maxX = -Infinity;
    let minY = Infinity;
    let maxY = -Infinity;
    for (const n of nodes) {
      const p = state.graph.positions.get(n.id);
      if (!p) continue;
      if (p.x < minX) minX = p.x;
      if (p.x > maxX) maxX = p.x;
      if (p.y < minY) minY = p.y;
      if (p.y > maxY) maxY = p.y;
    }

    const pad = 68;
    const spanX = Math.max(120, maxX - minX);
    const spanY = Math.max(120, maxY - minY);
    const k = Math.min(1.45, Math.max(0.28, Math.min((w - pad * 2) / spanX, (h - pad * 2) / spanY)));
    const x = w / 2 - ((minX + maxX) / 2) * k;
    const y = h / 2 - ((minY + maxY) / 2) * k;

    state.graph.transform = { x, y, k };
    applyViewportTransform();
  }

  function updateGraphHighlight() {
    const focusId = state.graph.hoveredNodeId || state.graph.selectedNodeId;
    const edgesLayer = document.getElementById("graph-edges-layer");
    const nodesLayer = document.getElementById("graph-nodes-layer");

    const neighborIds = new Set();
    if (focusId) {
      neighborIds.add(focusId);
      for (const e of state.graph.visibleEdges) {
        if (e.source === focusId) neighborIds.add(e.target);
        if (e.target === focusId) neighborIds.add(e.source);
      }
    }

    nodesLayer.querySelectorAll(".graph-node").forEach((el) => {
      const id = el.dataset.id;
      el.classList.toggle("is-selected", id === state.graph.selectedNodeId);
      el.classList.toggle("is-dimmed", Boolean(focusId && !neighborIds.has(id)));
    });

    edgesLayer.querySelectorAll(".graph-edge").forEach((el) => {
      const s = el.dataset.source;
      const t = el.dataset.target;
      const isHit = Boolean(focusId && (s === focusId || t === focusId));
      el.classList.toggle("is-highlighted", isHit);
      el.classList.toggle("is-dimmed", Boolean(focusId && !isHit));
    });

    edgesLayer.querySelectorAll(".graph-edge-label").forEach((el) => {
      const s = el.dataset.source;
      const t = el.dataset.target;
      const isHit = Boolean(focusId && (s === focusId || t === focusId));
      el.classList.toggle("is-highlighted", isHit);
    });
  }

  function updateNodeSVGPosition(nodeId) {
    const p = state.graph.positions.get(nodeId);
    if (!p) return;
    const nodeEl = document.querySelector(`.graph-node[data-id="${CSS.escape(nodeId)}"]`);
    if (nodeEl) {
      nodeEl.setAttribute("transform", `translate(${p.x.toFixed(1)}, ${p.y.toFixed(1)})`);
    }
    const edgesLayer = document.getElementById("graph-edges-layer");
    edgesLayer.querySelectorAll(`.graph-edge[data-source="${CSS.escape(nodeId)}"], .graph-edge[data-target="${CSS.escape(nodeId)}"]`).forEach((line) => {
      const sp = state.graph.positions.get(line.dataset.source);
      const tp = state.graph.positions.get(line.dataset.target);
      if (!sp || !tp) return;
      line.setAttribute("x1", sp.x.toFixed(1));
      line.setAttribute("y1", sp.y.toFixed(1));
      line.setAttribute("x2", tp.x.toFixed(1));
      line.setAttribute("y2", tp.y.toFixed(1));
    });
    edgesLayer.querySelectorAll(`.graph-edge-label[data-source="${CSS.escape(nodeId)}"], .graph-edge-label[data-target="${CSS.escape(nodeId)}"]`).forEach((lbl) => {
      const sp = state.graph.positions.get(lbl.dataset.source);
      const tp = state.graph.positions.get(lbl.dataset.target);
      if (!sp || !tp) return;
      lbl.setAttribute("x", ((sp.x + tp.x) / 2).toFixed(1));
      lbl.setAttribute("y", ((sp.y + tp.y) / 2 - 4).toFixed(1));
    });
  }

  function rebuildAndRenderGraph(shouldFit = false) {
    const { nodes, edges } = computeFilteredGraph();
    state.graph.visibleNodes = nodes;
    state.graph.visibleEdges = edges;

    computeLayout(nodes, edges);

    const edgesLayer = document.getElementById("graph-edges-layer");
    const nodesLayer = document.getElementById("graph-nodes-layer");

    const edgeHtml = edges
      .map((e) => {
        const sp = state.graph.positions.get(e.source);
        const tp = state.graph.positions.get(e.target);
        if (!sp || !tp) return "";
        const cert = e.certainty || "verified";
        const marker = `url(#arrow-${cert})`;
        const mx = (sp.x + tp.x) / 2;
        const my = (sp.y + tp.y) / 2 - 4;
        return `
          <line class="graph-edge certainty-${escapeHtml(cert)}"
                data-source="${escapeHtml(e.source)}"
                data-target="${escapeHtml(e.target)}"
                x1="${sp.x.toFixed(1)}" y1="${sp.y.toFixed(1)}"
                x2="${tp.x.toFixed(1)}" y2="${tp.y.toFixed(1)}"
                marker-end="${marker}"></line>
          <text class="graph-edge-label"
                data-source="${escapeHtml(e.source)}"
                data-target="${escapeHtml(e.target)}"
                x="${mx.toFixed(1)}" y="${my.toFixed(1)}">${escapeHtml(e.relation)}</text>
        `;
      })
      .join("");

    const showShortLabels = nodes.length <= 130;
    const nodeHtml = nodes
      .map((n) => {
        const p = state.graph.positions.get(n.id);
        const meta = NODE_TYPE_META[n.type] || { color: "#444", radius: 8 };
        const label = showShortLabels ? truncate(n.label, 28) : n.id;
        return `
          <g class="graph-node" data-id="${escapeHtml(n.id)}" transform="translate(${p.x.toFixed(1)}, ${p.y.toFixed(1)})" tabindex="0" role="button" aria-label="${escapeHtml(n.id)}: ${escapeHtml(n.label)}">
            <circle r="${meta.radius}" fill="${meta.color}"></circle>
            <text x="${meta.radius + 5}" y="3.5">${escapeHtml(label)}</text>
          </g>
        `;
      })
      .join("");

    edgesLayer.innerHTML = edgeHtml;
    nodesLayer.innerHTML = nodeHtml;

    // Bind node interactions
    nodesLayer.querySelectorAll(".graph-node").forEach((el) => {
      const id = el.dataset.id;
      el.addEventListener("mouseenter", () => {
        state.graph.hoveredNodeId = id;
        updateGraphHighlight();
      });
      el.addEventListener("mouseleave", () => {
        if (state.graph.hoveredNodeId === id) {
          state.graph.hoveredNodeId = null;
          updateGraphHighlight();
        }
      });
      el.addEventListener("pointerdown", (ev) => {
        ev.stopPropagation();
        state.graph.draggingNodeId = id;
        state.graph.dragMoved = false;
        el.setPointerCapture(ev.pointerId);
      });
      el.addEventListener("click", (ev) => {
        ev.stopPropagation();
        if (!state.graph.dragMoved) {
          selectNode(id);
        }
      });
      el.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          selectNode(id);
        }
      });
    });

    const explicitEdgeCount = edges.filter((e) => !e.synthetic).length;
    const extraCitations = edges.length - explicitEdgeCount;
    document.getElementById("graph-visible-summary").textContent =
      `Showing ${nodes.length} nodes · ${explicitEdgeCount} edges` +
      (extraCitations > 0 ? ` (+${extraCitations} citation links)` : "");

    if (shouldFit) {
      fitGraphToViewport();
    } else {
      applyViewportTransform();
    }
    updateGraphHighlight();
  }

  function renderSourceCitationsList(sourceIds) {
    if (!Array.isArray(sourceIds) || !sourceIds.length) {
      return '<span class="unknown-val">None linked</span>';
    }
    const items = sourceIds
      .map((sid) => {
        const src = state.sourceById.get(sid);
        if (!src) {
          return `<li class="source-item"><code>${escapeHtml(sid)}</code></li>`;
        }
        const href = safeUrl(src.url);
        const titleHtml = href
          ? `<a href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(src.title)}</a>`
          : escapeHtml(src.title);
        const rootNote =
          src.root_source_id && src.root_source_id !== src.source_id
            ? ` · root: <code>${escapeHtml(src.root_source_id)}</code>`
            : "";
        return `
          <li class="source-item">
            <div><code>${escapeHtml(src.source_id)}</code> ${titleHtml}</div>
            <div class="source-meta">${escapeHtml(src.publisher || "Unknown publisher")} · ${escapeHtml(src.published_at || "n.d.")} · ${escapeHtml(src.verification_status || "unclassified")}${rootNote}</div>
          </li>
        `;
      })
      .join("");
    return `<ul class="source-list">${items}</ul>`;
  }

  function selectNode(nodeId, autoReveal = false) {
    const node = state.nodeById.get(nodeId);
    if (!node) return;

    if (autoReveal && !state.graph.visibleNodes.some((n) => n.id === nodeId)) {
      state.graph.enabledTypes.add(node.type);
      state.graph.connectedOnly = false;
      document.getElementById("graph-connected-only").checked = false;
      if (node.type === "source") {
        state.graph.includeSources = true;
        document.getElementById("graph-include-sources").checked = true;
      }
      renderGraphTypeFilters();
      rebuildAndRenderGraph(true);
    }

    state.graph.selectedNodeId = nodeId;
    updateGraphHighlight();

    const titleEl = document.getElementById("inspector-title");
    const clearBtn = document.getElementById("btn-inspector-clear");
    const bodyEl = document.getElementById("inspector-body");

    titleEl.textContent = node.label;
    clearBtn.hidden = false;

    const attrs = node.attributes || {};
    const meta = NODE_TYPE_META[node.type] || { label: node.type, color: "#555" };

    // Build incoming and outgoing explicit edges
    const outgoing = state.data.edges.filter((e) => e.source === nodeId);
    const incoming = state.data.edges.filter((e) => e.target === nodeId);

    const hiddenKeys = new Set([
      "source_ids",
      "independent_root_sources",
      "verified_by",
      "run_ref",
      "last_verified"
    ]);

    const attrRows = Object.entries(attrs)
      .filter(([k]) => !hiddenKeys.has(k))
      .map(([k, v]) => {
        let rendered;
        if (Array.isArray(v)) {
          rendered = v.length
            ? v.map((item) => `<code>${escapeHtml(item)}</code>`).join(" ")
            : '<span class="unknown-val">Unknown / Unspecified</span>';
        } else if (isBlank(v)) {
          rendered = '<span class="unknown-val">Unknown / Unspecified</span>';
        } else if (k === "url" || k === "archive_url") {
          const href = safeUrl(v);
          rendered = href
            ? `<a href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(v)}</a>`
            : escapeHtml(v);
        } else {
          rendered = escapeHtml(v);
        }
        return `<div class="attr-row"><dt>${escapeHtml(k)}</dt><dd>${rendered}</dd></div>`;
      })
      .join("");

    const renderEdgeList = (list, direction) => {
      if (!list.length) return '<p class="unknown-val">None recorded</p>';
      return `<ul class="edge-list">${list
        .map((e) => {
          const peerId = direction === "out" ? e.target : e.source;
          const peer = state.nodeById.get(peerId);
          const arrow = direction === "out" ? "&rarr;" : "&larr;";
          return `
            <li class="edge-item certainty-${escapeHtml(e.certainty)}">
              <div class="edge-rel">${arrow} <strong>${escapeHtml(e.relation)}</strong> · ${escapeHtml(formatLabelToken(e.certainty))}</div>
              <button type="button" class="edge-target-btn" data-jump-node="${escapeHtml(peerId)}">
                <code>${escapeHtml(peerId)}</code> ${escapeHtml(peer ? peer.label : peerId)}
              </button>
              ${e.notes ? `<p class="edge-note">${escapeHtml(e.notes)}</p>` : ""}
            </li>
          `;
        })
        .join("")}</ul>`;
    };

    const sourceIds =
      node.type === "source"
        ? [node.id]
        : Array.isArray(attrs.source_ids)
        ? attrs.source_ids
        : [];

    bodyEl.innerHTML = `
      <div class="inspector-badges">
        <span class="badge" style="background:${meta.color};color:#fff">${escapeHtml(meta.label)}</span>
        <span class="badge verdict-unverified">${escapeHtml(node.id)}</span>
        ${attrs.stage ? `<span class="badge verdict-mixed">${escapeHtml(formatLabelToken(attrs.stage))}</span>` : ""}
        ${attrs.verdict ? `<span class="badge verdict-${escapeHtml(attrs.verdict)}">${escapeHtml(formatLabelToken(attrs.verdict))}</span>` : ""}
      </div>

      <div class="inspector-section" style="margin-top:0;padding-top:0;border-top:none">
        <h3>Verification Provenance</h3>
        <dl class="attr-list">
          <div class="attr-row"><dt>verified_by</dt><dd>${isBlank(attrs.verified_by) ? '<span class="unknown-val">Unrecorded</span>' : `<code>${escapeHtml(attrs.verified_by)}</code>`}</dd></div>
          <div class="attr-row"><dt>run_ref</dt><dd>${isBlank(attrs.run_ref) ? '<span class="unknown-val">Unrecorded</span>' : `<code>${escapeHtml(attrs.run_ref)}</code>`}</dd></div>
          <div class="attr-row"><dt>last_verified</dt><dd>${isBlank(attrs.last_verified) ? '<span class="unknown-val">Unrecorded</span>' : escapeHtml(attrs.last_verified)}</dd></div>
        </dl>
      </div>

      <div class="inspector-section">
        <h3>Outgoing Edges (${outgoing.length})</h3>
        ${renderEdgeList(outgoing, "out")}
      </div>

      <div class="inspector-section">
        <h3>Incoming Edges (${incoming.length})</h3>
        ${renderEdgeList(incoming, "in")}
      </div>

      <div class="inspector-section">
        <h3>Canonical Sources (${sourceIds.length})</h3>
        ${renderSourceCitationsList(sourceIds)}
      </div>

      <div class="inspector-section">
        <h3>Attributes</h3>
        <dl class="attr-list">${attrRows}</dl>
      </div>
    `;

    bodyEl.querySelectorAll("[data-jump-node]").forEach((btn) => {
      btn.addEventListener("click", () => {
        selectNode(btn.dataset.jumpNode, true);
      });
    });
  }

  function renderInspectorEmpty() {
    state.graph.selectedNodeId = null;
    updateGraphHighlight();
    document.getElementById("inspector-title").textContent = "Select a node";
    document.getElementById("btn-inspector-clear").hidden = true;

    const degree = new Map();
    for (const e of state.data.edges) {
      degree.set(e.source, (degree.get(e.source) || 0) + 1);
      degree.set(e.target, (degree.get(e.target) || 0) + 1);
    }
    const topNodes = [...degree.entries()]
      .sort((a, b) => b[1] - a[1])
      .slice(0, 6)
      .map(([id, deg]) => ({ node: state.nodeById.get(id), deg }))
      .filter((x) => x.node);

    const picksHtml = topNodes
      .map(
        ({ node, deg }) => `
        <button type="button" class="quickpick-btn" data-quickpick="${escapeHtml(node.id)}">
          <code>${escapeHtml(node.id)}</code>
          <span>${escapeHtml(truncate(node.label, 42))} (${deg} edges)</span>
        </button>
      `
      )
      .join("");

    document.getElementById("inspector-body").innerHTML = `
      <p class="inspector-empty">
        Click any node on the canvas or pick a high-centrality anchor below to inspect verified attributes, <code>verified_by</code> / <code>run_ref</code> provenance, canonical sources, and relationships.
      </p>
      <p class="sub-eyebrow">Key Anchor Nodes</p>
      <div class="inspector-quickpicks">${picksHtml}</div>
    `;

    document.querySelectorAll("[data-quickpick]").forEach((btn) => {
      btn.addEventListener("click", () => selectNode(btn.dataset.quickpick, true));
    });
  }

  function initGraphInteractions() {
    const svg = document.getElementById("graph-svg");

    // Panning & node dragging
    svg.addEventListener("pointerdown", (ev) => {
      if (ev.target.closest(".graph-node")) return;
      state.graph.panning = true;
      state.graph.panStart = {
        x: ev.clientX,
        y: ev.clientY,
        tx: state.graph.transform.x,
        ty: state.graph.transform.y
      };
      svg.classList.add("is-panning");
      svg.setPointerCapture(ev.pointerId);
    });

    svg.addEventListener("pointermove", (ev) => {
      if (state.graph.draggingNodeId) {
        const rect = svg.getBoundingClientRect();
        const { x, y, k } = state.graph.transform;
        const gx = (ev.clientX - rect.left - x) / k;
        const gy = (ev.clientY - rect.top - y) / k;
        const prev = state.graph.positions.get(state.graph.draggingNodeId);
        if (prev && Math.hypot(gx - prev.x, gy - prev.y) > 2) {
          state.graph.dragMoved = true;
        }
        state.graph.positions.set(state.graph.draggingNodeId, { x: gx, y: gy });
        updateNodeSVGPosition(state.graph.draggingNodeId);
        return;
      }
      if (state.graph.panning) {
        const dx = ev.clientX - state.graph.panStart.x;
        const dy = ev.clientY - state.graph.panStart.y;
        state.graph.transform.x = state.graph.panStart.tx + dx;
        state.graph.transform.y = state.graph.panStart.ty + dy;
        applyViewportTransform();
      }
    });

    const endDrag = () => {
      state.graph.draggingNodeId = null;
      state.graph.panning = false;
      svg.classList.remove("is-panning");
    };
    svg.addEventListener("pointerup", endDrag);
    svg.addEventListener("pointercancel", endDrag);

    // Wheel zoom around cursor
    svg.addEventListener(
      "wheel",
      (ev) => {
        ev.preventDefault();
        const rect = svg.getBoundingClientRect();
        const mx = ev.clientX - rect.left;
        const my = ev.clientY - rect.top;
        const factor = ev.deltaY < 0 ? 1.12 : 0.89;
        const nextK = Math.min(3.5, Math.max(0.22, state.graph.transform.k * factor));
        const ratio = nextK / state.graph.transform.k;
        state.graph.transform.x = mx - (mx - state.graph.transform.x) * ratio;
        state.graph.transform.y = my - (my - state.graph.transform.y) * ratio;
        state.graph.transform.k = nextK;
        applyViewportTransform();
      },
      { passive: false }
    );

    // Toolbar controls
    document.getElementById("graph-search").addEventListener("input", (ev) => {
      state.graph.search = ev.target.value;
      rebuildAndRenderGraph(true);
    });

    document.getElementById("graph-certainty").addEventListener("change", (ev) => {
      state.graph.certainty = ev.target.value;
      rebuildAndRenderGraph(true);
    });

    document.getElementById("graph-connected-only").addEventListener("change", (ev) => {
      state.graph.connectedOnly = ev.target.checked;
      rebuildAndRenderGraph(true);
    });

    document.getElementById("graph-include-sources").addEventListener("change", (ev) => {
      state.graph.includeSources = ev.target.checked;
      if (ev.target.checked) {
        state.graph.enabledTypes.add("source");
      } else {
        state.graph.enabledTypes.delete("source");
      }
      renderGraphTypeFilters();
      rebuildAndRenderGraph(true);
    });

    const zoomBy = (factor) => {
      const rect = svg.getBoundingClientRect();
      const cx = (rect.width || 900) / 2;
      const cy = (rect.height || 620) / 2;
      const nextK = Math.min(3.5, Math.max(0.22, state.graph.transform.k * factor));
      const ratio = nextK / state.graph.transform.k;
      state.graph.transform.x = cx - (cx - state.graph.transform.x) * ratio;
      state.graph.transform.y = cy - (cy - state.graph.transform.y) * ratio;
      state.graph.transform.k = nextK;
      applyViewportTransform();
    };

    document.getElementById("btn-zoom-in").addEventListener("click", () => zoomBy(1.22));
    document.getElementById("btn-zoom-out").addEventListener("click", () => zoomBy(0.82));
    document.getElementById("btn-zoom-fit").addEventListener("click", fitGraphToViewport);
    document.getElementById("btn-inspector-clear").addEventListener("click", renderInspectorEmpty);

    document.getElementById("btn-graph-reset").addEventListener("click", () => {
      state.graph.enabledTypes = new Set(DEFAULT_ENABLED_TYPES);
      state.graph.certainty = "all";
      state.graph.search = "";
      state.graph.connectedOnly = true;
      state.graph.includeSources = false;
      state.graph.positions.clear();
      document.getElementById("graph-search").value = "";
      document.getElementById("graph-certainty").value = "all";
      document.getElementById("graph-connected-only").checked = true;
      document.getElementById("graph-include-sources").checked = false;
      renderGraphTypeFilters();
      rebuildAndRenderGraph(true);
      renderInspectorEmpty();
    });
  }

  // ------------------------------------------------------------------------
  // 8. Claim Verdict Explorer (#claims)
  // ------------------------------------------------------------------------
  function initClaimsControls() {
    const claims = state.data.tables.claims || [];

    // Populate topics & confidences dynamically
    const topics = [...new Set(claims.map((c) => c.topic).filter(Boolean))].sort();
    const topicSelect = document.getElementById("claims-topic");
    topicSelect.innerHTML =
      '<option value="all">All topics</option>' +
      topics.map((t) => `<option value="${escapeHtml(t)}">${escapeHtml(formatLabelToken(t))}</option>`).join("");

    const confs = [...new Set(claims.map((c) => c.confidence).filter(Boolean))].sort();
    const confSelect = document.getElementById("claims-confidence");
    confSelect.innerHTML =
      '<option value="all">All confidence</option>' +
      confs.map((c) => `<option value="${escapeHtml(c)}">${escapeHtml(formatLabelToken(c))}</option>`).join("");

    document.getElementById("claims-search").addEventListener("input", (e) => {
      state.claims.search = e.target.value;
      renderClaimsTable();
    });
    topicSelect.addEventListener("change", (e) => {
      state.claims.topic = e.target.value;
      renderClaimsTable();
    });
    confSelect.addEventListener("change", (e) => {
      state.claims.confidence = e.target.value;
      renderClaimsTable();
    });
    document.getElementById("btn-claims-expand-all").addEventListener("click", () => {
      const visible = getFilteredClaims();
      const allOpen = visible.length > 0 && visible.every((c) => state.claims.expandedIds.has(c.claim_id));
      if (allOpen) {
        visible.forEach((c) => state.claims.expandedIds.delete(c.claim_id));
      } else {
        visible.forEach((c) => state.claims.expandedIds.add(c.claim_id));
      }
      renderClaimsTable();
    });

    renderClaimsVerdictStrip();
    renderClaimsTable();
  }

  function renderClaimsVerdictStrip() {
    const claims = state.data.tables.claims || [];
    const counts = new Map();
    for (const c of claims) {
      counts.set(c.verdict, (counts.get(c.verdict) || 0) + 1);
    }
    const allVerdicts = [
      ...CANONICAL_VERDICTS,
      ...[...counts.keys()].filter((v) => !CANONICAL_VERDICTS.includes(v))
    ];

    const strip = document.getElementById("claims-verdict-strip");
    strip.innerHTML =
      `<button type="button" class="verdict-filter-btn ${state.claims.verdict === "all" ? "is-active" : ""}" data-verdict="all">
         <span>All verdicts</span><span class="chip-count">${claims.length}</span>
       </button>` +
      allVerdicts
        .map((v) => {
          const count = counts.get(v) || 0;
          const active = state.claims.verdict === v ? "is-active" : "";
          return `
            <button type="button" class="verdict-filter-btn ${active}" data-verdict="${escapeHtml(v)}">
              <span>${escapeHtml(formatLabelToken(v))}</span>
              <span class="chip-count">${count}</span>
            </button>
          `;
        })
        .join("");

    strip.querySelectorAll("[data-verdict]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.claims.verdict = btn.dataset.verdict;
        renderClaimsVerdictStrip();
        renderClaimsTable();
      });
    });
  }

  function getFilteredClaims() {
    const claims = state.data.tables.claims || [];
    const q = state.claims.search.trim().toLowerCase();
    return claims.filter((c) => {
      if (state.claims.verdict !== "all" && c.verdict !== state.claims.verdict) return false;
      if (state.claims.topic !== "all" && c.topic !== state.claims.topic) return false;
      if (state.claims.confidence !== "all" && c.confidence !== state.claims.confidence) return false;
      if (q) {
        const hay = `${c.claim_id} ${c.claim} ${c.topic} ${c.counterevidence} ${c.uncertainty} ${c.revision_trigger} ${(c.locators || []).join(" ")}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }

  function renderClaimsTable() {
    const filtered = getFilteredClaims();
    const total = (state.data.tables.claims || []).length;
    document.getElementById("claims-summary").textContent = `Showing ${filtered.length} of ${total} audited claims`;

    const allOpen = filtered.length > 0 && filtered.every((c) => state.claims.expandedIds.has(c.claim_id));
    document.getElementById("btn-claims-expand-all").textContent = allOpen ? "Collapse all" : "Expand all";

    const tbody = document.getElementById("claims-tbody");
    if (!filtered.length) {
      tbody.innerHTML = '<tr><td colspan="6" class="unknown-val">No claims match the current filter criteria.</td></tr>';
      return;
    }

    tbody.innerHTML = filtered
      .map((c) => {
        const isOpen = state.claims.expandedIds.has(c.claim_id);
        const rootCount = Number.isFinite(c.independent_root_count)
          ? c.independent_root_count
          : (c.independent_root_sources || []).length;
        const citedCount = (c.source_ids || []).length;
        const locatorsHtml =
          Array.isArray(c.locators) && c.locators.length
            ? c.locators.map((l) => `<code>${escapeHtml(l)}</code>`).join(" ")
            : '<span class="unknown-val">None recorded</span>';

        const summaryRow = `
          <tr class="claim-summary-row ${isOpen ? "is-expanded" : ""}" data-claim-toggle="${escapeHtml(c.claim_id)}" tabindex="0" aria-expanded="${isOpen}">
            <td class="mono-id">${escapeHtml(c.claim_id)}</td>
            <td><span class="badge verdict-${escapeHtml(c.verdict)}">${escapeHtml(formatLabelToken(c.verdict))}</span></td>
            <td>
              <p class="claim-text-main">${escapeHtml(c.claim)}</p>
              <p class="claim-subline">${escapeHtml(c.place || "Philippines")} · ${escapeHtml(formatLabelToken(c.evidence_type))} · verified ${escapeHtml(c.last_verified || c.as_of)} (${escapeHtml(c.verified_by || "unrecorded")})</p>
            </td>
            <td><code>${escapeHtml(formatLabelToken(c.topic))}</code></td>
            <td>${escapeHtml(formatLabelToken(c.confidence))}</td>
            <td class="root-pill" title="Independent root sources vs total cited sources">${rootCount} root / ${citedCount} cited</td>
          </tr>
        `;

        if (!isOpen) return summaryRow;

        const detailRow = `
          <tr class="claim-detail-row">
            <td colspan="6">
              <div class="claim-detail-grid">
                <div class="detail-block">
                  <h4>Primary Locators</h4>
                  <p>${locatorsHtml}</p>
                </div>
                <div class="detail-block">
                  <h4>Provenance &amp; Echo Deduplication</h4>
                  <p>
                    <code>verified_by: ${escapeHtml(c.verified_by || "unrecorded")}</code> ·
                    <code>run_ref: ${escapeHtml(c.run_ref || "unrecorded")}</code> ·
                    Independent roots: <strong>${rootCount}</strong> (${(c.independent_root_sources || []).map((r) => `<code>${escapeHtml(r)}</code>`).join(" ") || "—"})
                  </p>
                </div>
                <div class="detail-block">
                  <h4>Counterevidence</h4>
                  <p>${isBlank(c.counterevidence) ? '<span class="unknown-val">None documented</span>' : escapeHtml(c.counterevidence)}</p>
                </div>
                <div class="detail-block">
                  <h4>Uncertainty</h4>
                  <p>${isBlank(c.uncertainty) ? '<span class="unknown-val">None documented</span>' : escapeHtml(c.uncertainty)}</p>
                </div>
                <div class="detail-block full-span">
                  <h4>Revision Trigger</h4>
                  <p>${isBlank(c.revision_trigger) ? '<span class="unknown-val">None documented</span>' : escapeHtml(c.revision_trigger)}</p>
                </div>
                <div class="detail-block full-span">
                  <h4>Linked Canonical Sources (${citedCount})</h4>
                  ${renderSourceCitationsList(c.source_ids)}
                </div>
              </div>
            </td>
          </tr>
        `;
        return summaryRow + detailRow;
      })
      .join("");

    tbody.querySelectorAll("[data-claim-toggle]").forEach((row) => {
      const toggle = () => {
        const id = row.dataset.claimToggle;
        if (state.claims.expandedIds.has(id)) {
          state.claims.expandedIds.delete(id);
        } else {
          state.claims.expandedIds.add(id);
        }
        renderClaimsTable();
      };
      row.addEventListener("click", toggle);
      row.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          toggle();
        }
      });
    });
  }

  // ------------------------------------------------------------------------
  // 9. Philippines vs. ASEAN & Global Matrix (#countries)
  // ------------------------------------------------------------------------
  function initCountriesControls() {
    const countries = state.data.tables.countries || [];
    const aseanCount = countries.filter((c) => c.region === "ASEAN").length;
    const sigCount = countries.filter((c) =>
      ["founding_signatory", "signatory", "partner"].includes(c.role)
    ).length;

    const tabs = document.getElementById("countries-tabs");
    tabs.querySelector('[data-cohort="asean"]').textContent = `ASEAN (${aseanCount} States)`;
    tabs.querySelector('[data-cohort="signatories"]').textContent = `Pax Silica Signatories + Taiwan (${sigCount})`;
    tabs.querySelector('[data-cohort="all"]').textContent = `All Jurisdictions (${countries.length})`;

    tabs.querySelectorAll("[data-cohort]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.countries.cohort = btn.dataset.cohort;
        tabs.querySelectorAll("[data-cohort]").forEach((b) => {
          const active = b.dataset.cohort === state.countries.cohort;
          b.classList.toggle("is-active", active);
          b.setAttribute("aria-selected", String(active));
        });
        renderCountriesTable();
      });
    });

    document.getElementById("countries-search").addEventListener("input", (e) => {
      state.countries.search = e.target.value;
      renderCountriesTable();
    });

    renderCountriesTable();
  }

  function renderCountriesTable() {
    const countries = state.data.tables.countries || [];
    const { cohort, search } = state.countries;
    const q = search.trim().toLowerCase();

    const roleOrder = {
      founding_signatory: 1,
      signatory: 2,
      partner: 3,
      non_signatory_benchmark: 4
    };

    const filtered = countries
      .filter((c) => {
        if (cohort === "asean" && c.region !== "ASEAN") return false;
        if (
          cohort === "signatories" &&
          !["founding_signatory", "signatory", "partner"].includes(c.role)
        ) {
          return false;
        }
        if (q) {
          const hay = `${c.country} ${c.region} ${c.role} ${c.agreement_type} ${c.contributions} ${c.benefits} ${c.safeguards} ${c.risks} ${c.protest_or_scrutiny}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .sort((a, b) => {
        if (a.country === "Philippines") return -1;
        if (b.country === "Philippines") return 1;
        const ra = roleOrder[a.role] ?? 9;
        const rb = roleOrder[b.role] ?? 9;
        if (ra !== rb) return ra - rb;
        return a.country.localeCompare(b.country);
      });

    document.getElementById("countries-summary").textContent =
      `Showing ${filtered.length} of ${countries.length} jurisdictions`;

    const tbody = document.getElementById("countries-tbody");
    if (!filtered.length) {
      tbody.innerHTML = '<tr><td colspan="11" class="unknown-val">No jurisdictions match the current filter.</td></tr>';
      return;
    }

    tbody.innerHTML = filtered
      .map((c) => {
        const isPH = c.country === "Philippines";
        const srcTags = (c.source_ids || [])
          .map((sid) => {
            const src = state.sourceById.get(sid);
            const href = src && safeUrl(src.url);
            if (href) {
              return `<a class="src-tag" href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer" title="${escapeHtml(src.title)}">${escapeHtml(sid)}</a>`;
            }
            return `<span class="src-tag">${escapeHtml(sid)}</span>`;
          })
          .join("");

        return `
          <tr class="${isPH ? "is-philippines" : ""}">
            <td class="sticky-col">
              <span class="country-name">${escapeHtml(c.country)}</span>
              <span class="country-region">${escapeHtml(c.region)} · <code>${escapeHtml(c.country_id)}</code></span>
              ${srcTags ? `<div class="inline-sources">${srcTags}</div>` : ""}
            </td>
            <td>
              <span class="badge ${c.role === "non_signatory_benchmark" ? "verdict-unverified" : "verdict-supported"}">${escapeHtml(formatLabelToken(c.role))}</span>
              <div class="claim-subline">${isBlank(c.role_date) ? '<span class="unknown-val">n/a</span>' : escapeHtml(c.role_date)}</div>
            </td>
            <td>${isBlank(c.counterparty_type) ? '<span class="unknown-val">Unknown</span>' : escapeHtml(formatLabelToken(c.counterparty_type))}</td>
            <td class="cell-text">${isBlank(c.agreement_type) ? '<span class="unknown-val">Unknown / Unspecified</span>' : escapeHtml(c.agreement_type)}</td>
            <td class="num-col">${formatUnknownNumeric(c.land_ha, { decimals: 2 })}</td>
            <td class="num-col">${formatUnknownNumeric(c.committed_capex_usd_m, { decimals: 1, prefix: "$" })}</td>
            <td class="cell-text">${isBlank(c.contributions) ? '<span class="unknown-val">Unknown / Unspecified</span>' : escapeHtml(c.contributions)}</td>
            <td class="cell-text">${isBlank(c.benefits) ? '<span class="unknown-val">Unknown / Unspecified</span>' : escapeHtml(c.benefits)}</td>
            <td class="cell-text">${isBlank(c.safeguards) ? '<span class="unknown-val">Unknown / Unspecified</span>' : escapeHtml(c.safeguards)}</td>
            <td class="cell-text">${isBlank(c.risks) ? '<span class="unknown-val">Unknown / Unspecified</span>' : escapeHtml(c.risks)}</td>
            <td class="cell-text">${isBlank(c.protest_or_scrutiny) ? '<span class="unknown-val">None documented</span>' : escapeHtml(c.protest_or_scrutiny)}</td>
          </tr>
        `;
      })
      .join("");
  }

  // ------------------------------------------------------------------------
  // 10. Interactive Philippines Impact Calculator (#calculator)
  // ------------------------------------------------------------------------
  function metricCell(label, value, sub = "", isAlert = false) {
    return `
      <div class="metric-cell">
        <div class="metric-label">${escapeHtml(label)}</div>
        <div class="metric-value ${isAlert ? "is-alert" : ""}">${value}</div>
        ${sub ? `<div class="metric-sub">${sub}</div>` : ""}
      </div>
    `;
  }

  function renderCalculator() {
    const c = state.calc;

    // Sync slider outputs
    document.getElementById("out-it-mw").textContent = `${formatNumber(c.itMW)} MW`;
    document.getElementById("out-util").textContent = `${formatNumber(c.utilization * 100)}%`;
    document.getElementById("out-pue").textContent = c.pue.toFixed(2);
    document.getElementById("out-coinc").textContent = `${formatNumber(c.coincidence * 100)}%`;
    document.getElementById("out-solar-cf").textContent = `${formatNumber(c.solarCF * 100)}%`;
    document.getElementById("out-wue").textContent = `${c.wue.toFixed(2)} L/kWh`;
    document.getElementById("out-reclaimed").textContent = `${formatNumber(c.reclaimed * 100)}%`;
    document.getElementById("out-imp-mld").textContent = `${formatNumber(c.impMLD)} MLD`;
    document.getElementById("out-imp-days").textContent = `${formatNumber(c.impDays)} days`;
    document.getElementById("out-imp-loss").textContent = `${formatNumber(c.impLoss)} MLD`;
    document.getElementById("out-imp-dead").textContent = `${formatNumber(c.impDead * 100)}%`;
    document.getElementById("out-workers").textContent = formatNumber(c.workers);
    document.getElementById("out-tax-target").textContent = `₱${formatNumber(c.taxTargetB)} B`;
    document.getElementById("out-takeup").textContent = `${formatNumber(c.takeup * 100)}%`;
    document.getElementById("out-scit-gross").textContent = `₱${formatNumber(c.scitGrossM)} M`;
    document.getElementById("out-shock").textContent = `₱${c.shock.toFixed(2)} / kWh`;
    document.getElementById("out-kwh").textContent = `${formatNumber(c.kwh)} kWh`;

    // --- Band 1: Power ---
    const p = Models.powerLoad(c.itMW, c.utilization, c.pue, c.coincidence);
    const s = Models.powerSolar(c.solarCF, 3000, 500);

    document.getElementById("power-metrics").innerHTML = [
      metricCell("Annual IT Energy", `${formatNumber(p.annual_IT_MWh)} MWh`, `${(p.annual_IT_MWh / 1e6).toFixed(3)} TWh/yr`),
      metricCell("Annual Facility Energy", `${formatNumber(p.annual_facility_MWh)} MWh`, `IT × util × PUE × 8,760 (zero double-count)`),
      metricCell("Facility Peak Demand", `${formatNumber(p.facility_peak_MW, 1)} MW`, `Coincident peak: ${formatNumber(p.coincident_MW, 1)} MW`),
      metricCell("Share of Luzon May 2026 Peak", `${(p.share_of_May_YTD_peak * 100).toFixed(2)}%`, `Of 14,359 MW IEMOP YTD peak`),
      metricCell(
        "May 14 Alert Balance (If All Grid)",
        `${formatNumber(p.alert_balance_MW_if_all_grid_no_new_supply, 1)} MW`,
        `Margin: ${(p.alert_margin_fraction_if_all_grid * 100).toFixed(2)}% (baseline -116 MW)`,
        p.alert_balance_MW_if_all_grid_no_new_supply < 0
      )
    ].join("");

    const peakPct = Math.min(100, p.share_of_May_YTD_peak * 100);
    const solarCoverPct = Math.min(100, (s.solar_mean_MW / s.flat_facility_MW) * 100);
    document.getElementById("power-bars").innerHTML = `
      <div>
        <div class="bar-row-head">
          <span>Coincident Facility Load vs. Luzon May 2026 YTD Peak (14,359 MW)</span>
          <strong>${formatNumber(p.coincident_MW, 1)} MW (${(p.share_of_May_YTD_peak * 100).toFixed(2)}%)</strong>
        </div>
        <div class="bar-track"><div class="bar-fill is-accent" style="width:${peakPct.toFixed(2)}%"></div></div>
      </div>
      <div>
        <div class="bar-row-head">
          <span>500 MW ACWA Solar Mean Output vs. 3,000 MW Hub Ambition</span>
          <strong>${formatNumber(s.solar_mean_MW, 1)} MW avg (${solarCoverPct.toFixed(2)}%) · 0 MW night</strong>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:${solarCoverPct.toFixed(2)}%"></div></div>
      </div>
    `;

    document.getElementById("solar-metrics").innerHTML = [
      metricCell("500 MW Solar Mean Output", `${formatNumber(s.solar_mean_MW, 1)} MW`, `Range at 18–22% CF: 90–110 MW`),
      metricCell("Mean Shortfall vs. 3 GW", `${formatNumber(s.mean_shortfall_MW, 1)} MW`, `Flat demand: ${s.flat_demand_TWh_year.toFixed(2)} TWh/yr`),
      metricCell("Night Backup (No Storage)", `${formatNumber(s.night_backup_MW)} MW`, `${(s.share_of_Aug_dependable * 100).toFixed(2)}% of Aug 2026 dependable capacity`, true)
    ].join("");

    // --- Band 2: Water ---
    const w = Models.waterCooling(c.itMW, c.utilization, c.pue, c.wue, c.reclaimed);
    const impNoLoss = Models.waterStorageM3(c.impMLD, c.impDays, 0, 0);
    const impAdjUsable = Models.waterStorageM3(c.impMLD, c.impDays, 0, c.impLoss);
    const impGross = Models.waterGrossStorageM3(c.impMLD, c.impDays, 0, c.impLoss, c.impDead);
    const coalWater = Models.waterIndirect(
      w.annual_facility_MWh,
      WATER_BASELINE.TOWERS.coal.consumption,
      WATER_BASELINE.TOWERS.coal.withdrawal
    );
    const gasWater = Models.waterIndirect(
      w.annual_facility_MWh,
      WATER_BASELINE.TOWERS.gas_CCGT.consumption,
      WATER_BASELINE.TOWERS.gas_CCGT.withdrawal
    );

    document.getElementById("water-cooling-metrics").innerHTML = [
      metricCell("On-Site Cooling Demand", `${w.water_MLD.toFixed(3)} MLD`, `${formatNumber(w.water_m3_year)} m³/yr (PUE-invariant)`),
      metricCell("Reclaimed Makeup", `${w.reclaimed_MLD.toFixed(3)} MLD`, `${formatNumber(c.reclaimed * 100)}% external reclaimed share`),
      metricCell("Remaining Fresh Makeup", `${w.remaining_makeup_MLD.toFixed(3)} MLD`, `${(w.remaining_makeup_MLD / 20).toFixed(2)}× reported 20 MLD NCC well ceiling`, w.remaining_makeup_MLD > 20)
    ].join("");

    document.getElementById("water-impound-metrics").innerHTML = [
      metricCell("Usable Storage (No Loss)", `${(impNoLoss / 1e6).toFixed(2)}M m³`, `${formatNumber(impNoLoss)} m³ (${c.impMLD} MLD × ${c.impDays}d)`),
      metricCell("Usable (+Evap/Seepage)", `${(impAdjUsable / 1e6).toFixed(2)}M m³`, `Includes +${c.impLoss} MLD dry-season losses`),
      metricCell("Gross Impoundment Volume", `${(impGross / 1e6).toFixed(2)}M m³`, `Dividing by (1 − ${formatNumber(c.impDead * 100)}% dead/lahar reserve)`, true)
    ].join("");

    document.getElementById("water-offsite-metrics").innerHTML = [
      metricCell("If 100% Coal Tower (Off-Site)", `${coalWater.consumption_MLD.toFixed(2)} / ${coalWater.withdrawal_MLD.toFixed(2)} MLD`, "Consumption / Withdrawal (generator basin)"),
      metricCell("If 100% Gas CCGT (Off-Site)", `${gasWater.consumption_MLD.toFixed(2)} / ${gasWater.withdrawal_MLD.toFixed(2)} MLD`, "Consumption / Withdrawal (excludes LNG chain)")
    ].join("");

    // --- Band 3: Fiscal, TRAIN, Lease & SCIT ---
    const targetPHP = c.taxTargetB * 1e9;
    const annualTaxPerWorker = targetPHP / c.trainHorizon / c.workers;
    const monthlyTaxable = Models.trainMonthlyEquivalent(targetPHP, c.workers, c.trainHorizon);
    const rangeLow = Models.trainMonthlyEquivalent(68e9, 190000, c.trainHorizon);
    const rangeHigh = Models.trainMonthlyEquivalent(75e9, 130000, c.trainHorizon);

    document.getElementById("train-metrics").innerHTML = [
      metricCell("Annual Tax / Direct Worker", formatPHP(annualTaxPerWorker, 0), `${c.trainHorizon}-year horizon · ${formatNumber(c.workers)} workers`),
      metricCell("Required Monthly Taxable Pay", `${formatPHP(monthlyTaxable, 0)} / mo`, `6-bracket TRAIN inversion (equal-pay screen)`, c.trainHorizon === 1),
      metricCell(
        `${c.trainHorizon}-Yr Corner Range (₱68B–₱75B)`,
        `${formatPHP(rangeLow, 0)} – ${formatPHP(rangeHigh, 0)}`,
        "Across 190k–130k direct workers"
      )
    ].join("");

    const lease = Models.leaseBenchmark(c.takeup);
    const ie1 = lease.IE1_linear_comparator;
    document.getElementById("lease-tbody").innerHTML = `
      <tr>
        <td>Gross / Scaled Parcel Area</td>
        <td>${formatNumber(lease.gross_ha, 2)} ha (4,000 acres; Annex A omitted)</td>
        <td>${formatNumber(lease.scaled_ha, 2)} ha (${formatNumber(c.takeup * 100)}% linear scale of 100 ha IE1)</td>
      </tr>
      <tr>
        <td>Lease-Free Grace Period</td>
        <td>2 years</td>
        <td>3 years</td>
      </tr>
      <tr>
        <td>Year 3+ Base Rent</td>
        <td><span class="unknown-val">Unknown / Unspecified ("To be discussed")</span></td>
        <td>₱80.00/m²/yr incl. VAT (₱71.43 ex VAT; +7.5% / 3 yrs)</td>
      </tr>
      <tr>
        <td>Signing Advance (3-Yr Nonrefundable)</td>
        <td><span class="unknown-val">Unknown / Unspecified</span></td>
        <td><strong>${formatPHPBillion(ie1.advance_PHP_incl_VAT)}</strong> incl. VAT (${formatPHPBillion(ie1.advance_PHP_ex_VAT)} ex VAT)</td>
      </tr>
      <tr>
        <td>2-Year Face Rent Benchmark</td>
        <td><span class="unknown-val">Unknown / Unspecified</span></td>
        <td>${formatPHPBillion(ie1.two_year_face_rent_PHP_incl_VAT)} incl. VAT (${formatPHPBillion(ie1.two_year_face_rent_PHP_ex_VAT)} ex VAT)</td>
      </tr>
      <tr>
        <td>Minimum Capex Floor</td>
        <td><span class="unknown-val">Unknown / Unspecified</span></td>
        <td>${formatPHPBillion(ie1.scaled_floor_PHP)} (₱2.7B per 100 ha)</td>
      </tr>
      <tr>
        <td>Public NPV vs. Alternative</td>
        <td colspan="2"><span class="unknown-val">insufficient_data — missing rent, duration, advance, capex floor &amp; discount rate</span></td>
      </tr>
    `;

    const grossPHP = c.scitGrossM * 1e6;
    const cfz = Models.clarkSplit(grossPHP);
    const hb = Models.hb11758Split(grossPHP);
    document.getElementById("scit-tbody").innerHTML = `
      <tr>
        <td>National Government</td>
        <td class="num-col">${formatPHP(cfz.national_PHP)} (3%)</td>
        <td class="num-col">${formatPHP(hb.national_PHP)} (2%)</td>
      </tr>
      <tr>
        <td>Host LGU (Capas, if eligible)</td>
        <td class="num-col"><strong>${formatPHP(cfz.host_LGU_PHP)} (2%)</strong></td>
        <td class="num-col"><strong>${formatPHP(hb.host_LGU_PHP)} (1%)</strong></td>
      </tr>
      <tr>
        <td>Provincial Government</td>
        <td class="num-col">— (0%)</td>
        <td class="num-col">${formatPHP(hb.province_PHP)} (1%)</td>
      </tr>
      <tr>
        <td>AIDA (Proposed Authority)</td>
        <td class="num-col">— (0%)</td>
        <td class="num-col">${formatPHP(hb.AIDA_PHP)} (1%)</td>
      </tr>
    `;

    // --- Band 4: Households ---
    const hh = Models.householdShock(c.kwh, c.shock, c.sector);
    document.getElementById("household-metrics").innerHTML = [
      metricCell("Monthly Extra Electricity Bill", `${formatPHP(hh.extra_bill_PHP_month, 2)} / mo`, `${formatNumber(c.kwh)} kWh × ₱${c.shock.toFixed(2)}/kWh`, true),
      metricCell("Share of 1 Tarlac Workday (Cutoff)", `${(hh.share_of_daily_wage_now * 100).toFixed(1)}%`, `Of ₱${hh.wage_at_cutoff}/day (${TARLAC_DAILY[c.sector].label})`),
      metricCell("Share of 1 Workday (Dec 30 Step)", `${(hh.share_of_daily_wage_later * 100).toFixed(1)}%`, `Of ₱${hh.wage_from_dec30}/day (prospective statutory step)`)
    ].join("");

    document.getElementById("pids-tbody").innerHTML = hh.pids
      .map(
        (row) => `
        <tr>
          <td>${escapeHtml(formatLabelToken(row.stratum))}</td>
          <td class="num-col">${formatPHP(row.upper_cut_PHP)}</td>
          <td class="num-col">${(row.fraction_of_income * 100).toFixed(2)}%</td>
        </tr>
      `
      )
      .join("");
  }

  function initCalculatorControls() {
    const bindRange = (id, key, scale = 1, onAfter) => {
      const el = document.getElementById(id);
      el.addEventListener("input", () => {
        state.calc[key] = Number(el.value) * scale;
        if (onAfter) onAfter();
        renderCalculator();
      });
    };

    const syncPresetButtons = (attr, value) => {
      document.querySelectorAll(`[${attr}]`).forEach((btn) => {
        btn.classList.toggle("is-active", Number(btn.getAttribute(attr)) === value);
      });
    };

    bindRange("calc-it-mw", "itMW", 1, () => syncPresetButtons("data-power-mw", state.calc.itMW));
    bindRange("calc-util", "utilization", 0.01);
    bindRange("calc-pue", "pue", 1);
    bindRange("calc-coinc", "coincidence", 0.01);
    bindRange("calc-solar-cf", "solarCF", 0.01);
    bindRange("calc-wue", "wue", 1, () => syncPresetButtons("data-wue", state.calc.wue));
    bindRange("calc-reclaimed", "reclaimed", 0.01);
    bindRange("calc-imp-mld", "impMLD", 1, () => syncPresetButtons("data-imp-mld", state.calc.impMLD));
    bindRange("calc-imp-days", "impDays", 1);
    bindRange("calc-imp-loss", "impLoss", 1);
    bindRange("calc-imp-dead", "impDead", 0.01);
    bindRange("calc-workers", "workers", 1);
    bindRange("calc-tax-target", "taxTargetB", 1);
    bindRange("calc-takeup", "takeup", 0.01);
    bindRange("calc-scit-gross", "scitGrossM", 1);
    bindRange("calc-shock", "shock", 1, () => syncPresetButtons("data-shock", state.calc.shock));
    bindRange("calc-kwh", "kwh", 1);

    document.getElementById("calc-sector").addEventListener("change", (e) => {
      state.calc.sector = e.target.value;
      renderCalculator();
    });

    // Preset buttons
    document.querySelectorAll("[data-power-mw]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.powerMw);
        state.calc.itMW = val;
        document.getElementById("calc-it-mw").value = String(val);
        syncPresetButtons("data-power-mw", val);
        renderCalculator();
      });
    });

    document.querySelectorAll("[data-wue]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.wue);
        state.calc.wue = val;
        document.getElementById("calc-wue").value = String(val);
        syncPresetButtons("data-wue", val);
        renderCalculator();
      });
    });

    document.getElementById("btn-water-bench").addEventListener("click", () => {
      state.calc.itMW = 100;
      state.calc.utilization = 1.0;
      document.getElementById("calc-it-mw").value = "100";
      document.getElementById("calc-util").value = "100";
      syncPresetButtons("data-power-mw", 100);
      renderCalculator();
    });

    document.querySelectorAll("[data-imp-mld]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.impMld);
        state.calc.impMLD = val;
        document.getElementById("calc-imp-mld").value = String(val);
        syncPresetButtons("data-imp-mld", val);
        renderCalculator();
      });
    });

    document.querySelectorAll("[data-horizon]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.horizon);
        state.calc.trainHorizon = val;
        document.querySelectorAll("[data-horizon]").forEach((b) => {
          b.classList.toggle("is-active", Number(b.dataset.horizon) === val);
        });
        renderCalculator();
      });
    });

    document.querySelectorAll("[data-shock]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.shock);
        state.calc.shock = val;
        document.getElementById("calc-shock").value = String(val);
        syncPresetButtons("data-shock", val);
        renderCalculator();
      });
    });

    renderCalculator();
  }

  // ------------------------------------------------------------------------
  // 11. Bootstrap
  // ------------------------------------------------------------------------
  async function init() {
    initNavigation();
    initCalculatorControls();

    try {
      const { data, origin } = await loadGraphData();
      state.data = data;
      state.dataOrigin = origin;
      state.nodeById = new Map(data.nodes.map((n) => [n.id, n]));
      state.sourceById = new Map((data.tables.sources || []).map((s) => [s.source_id, s]));

      renderOverviewKPIs();
      renderGraphTypeFilters();
      initGraphInteractions();
      rebuildAndRenderGraph(true);
      renderInspectorEmpty();

      initClaimsControls();
      initCountriesControls();
    } catch (err) {
      showLoadBanner(
        `<strong>Unable to load <code>graph.json</code>.</strong> Tried <code>./graph.json</code> and <code>../graph/graph.json</code> (${escapeHtml(err.message)}). ` +
          `If viewing locally, serve the repository with <code>python3 -m http.server 8000</code> and open <code>http://localhost:8000/site/</code>.`
      );
      document.getElementById("dataset-provenance").textContent =
        "Dataset unavailable — interactive calculator remains active offline.";
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})(typeof window !== "undefined" ? window : globalThis);
