"""Revenue analytics — SQL aggregate meter queries for churned_mrr, expansion_mrr, and NRR.

These are executed by the Sahel metering engine using the `aggregate sql` form.
The engine binds `period_start` and `period_end` at query time.
"""

from __future__ import annotations

import os
import psycopg2

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/meridian")


def _get_conn():
    return psycopg2.connect(DATABASE_URL)


# ── churned_mrr ───────────────────────────────────────────────────────────────
# Corresponds to:
#   meter churned_mrr {
#     aggregate sql '''
#       SELECT COALESCE(SUM(s.mrr_amount), 0)
#       FROM subscriptions s
#       WHERE s.status = 'canceled'
#         AND s.canceled_at BETWEEN period_start AND period_end
#     '''
#     unit "usd_cents"
#     reset billing_period
#   }

CHURNED_MRR_QUERY = """
    SELECT COALESCE(SUM(s.mrr_amount), 0) AS churned_mrr
    FROM subscriptions s
    WHERE s.status = 'canceled'
      AND s.canceled_at BETWEEN %(period_start)s AND %(period_end)s
"""


def compute_churned_mrr(period_start: str, period_end: str) -> int:
    with _get_conn() as conn, conn.cursor() as cur:
        cur.execute(CHURNED_MRR_QUERY, {"period_start": period_start, "period_end": period_end})
        row = cur.fetchone()
        return int(row[0]) if row else 0


# ── expansion_mrr ─────────────────────────────────────────────────────────────
# Captures MRR gained from upgrades and seat additions on existing accounts.
# Corresponds to:
#   meter expansion_mrr {
#     aggregate sql '''
#       SELECT COALESCE(SUM(e.delta_mrr), 0)
#       FROM subscription_events e
#       WHERE e.event_type IN ('upgrade', 'seat_add')
#         AND e.created_at BETWEEN period_start AND period_end
#         AND e.delta_mrr > 0
#     '''
#     unit "usd_cents"
#     reset billing_period
#   }

EXPANSION_MRR_QUERY = """
    SELECT COALESCE(SUM(e.delta_mrr), 0) AS expansion_mrr
    FROM subscription_events e
    WHERE e.event_type IN ('upgrade', 'seat_add')
      AND e.created_at BETWEEN %(period_start)s AND %(period_end)s
      AND e.delta_mrr > 0
"""


def compute_expansion_mrr(period_start: str, period_end: str) -> int:
    with _get_conn() as conn, conn.cursor() as cur:
        cur.execute(EXPANSION_MRR_QUERY, {"period_start": period_start, "period_end": period_end})
        row = cur.fetchone()
        return int(row[0]) if row else 0


# ── net_revenue_retention ─────────────────────────────────────────────────────
# NRR expressed as basis points (10000 = 100%).
# Derived from starting MRR, contraction, churn, and expansion within a cohort.
# Corresponds to:
#   meter net_revenue_retention {
#     aggregate sql '''
#       SELECT
#         CASE
#           WHEN cohort.starting_mrr = 0 THEN 10000
#           ELSE CAST(
#             ROUND(
#               (cohort.starting_mrr - churned.total_churn - contracted.total_contraction
#                + expanded.total_expansion)
#               * 10000.0 / cohort.starting_mrr
#             ) AS INTEGER
#           )
#         END AS nrr_bps
#       FROM (
#         SELECT SUM(mrr_amount) AS starting_mrr
#         FROM subscriptions
#         WHERE status = 'active' AND created_at < period_start
#       ) cohort,
#       (
#         SELECT COALESCE(SUM(mrr_amount), 0) AS total_churn
#         FROM subscriptions
#         WHERE status = 'canceled'
#           AND canceled_at BETWEEN period_start AND period_end
#       ) churned,
#       (
#         SELECT COALESCE(SUM(ABS(delta_mrr)), 0) AS total_contraction
#         FROM subscription_events
#         WHERE event_type IN ('downgrade', 'seat_remove')
#           AND created_at BETWEEN period_start AND period_end
#           AND delta_mrr < 0
#       ) contracted,
#       (
#         SELECT COALESCE(SUM(delta_mrr), 0) AS total_expansion
#         FROM subscription_events
#         WHERE event_type IN ('upgrade', 'seat_add')
#           AND created_at BETWEEN period_start AND period_end
#           AND delta_mrr > 0
#       ) expanded
#     '''
#     unit "bps"
#     reset billing_period
#   }

NRR_QUERY = """
    SELECT
      CASE
        WHEN cohort.starting_mrr = 0 THEN 10000
        ELSE CAST(
          ROUND(
            (cohort.starting_mrr
             - churned.total_churn
             - contracted.total_contraction
             + expanded.total_expansion)
            * 10000.0 / cohort.starting_mrr
          ) AS INTEGER
        )
      END AS nrr_bps
    FROM (
      SELECT SUM(mrr_amount) AS starting_mrr
      FROM subscriptions
      WHERE status = 'active' AND created_at < %(period_start)s
    ) cohort,
    (
      SELECT COALESCE(SUM(mrr_amount), 0) AS total_churn
      FROM subscriptions
      WHERE status = 'canceled'
        AND canceled_at BETWEEN %(period_start)s AND %(period_end)s
    ) churned,
    (
      SELECT COALESCE(SUM(ABS(delta_mrr)), 0) AS total_contraction
      FROM subscription_events
      WHERE event_type IN ('downgrade', 'seat_remove')
        AND created_at BETWEEN %(period_start)s AND %(period_end)s
        AND delta_mrr < 0
    ) contracted,
    (
      SELECT COALESCE(SUM(delta_mrr), 0) AS total_expansion
      FROM subscription_events
      WHERE event_type IN ('upgrade', 'seat_add')
        AND created_at BETWEEN %(period_start)s AND %(period_end)s
        AND delta_mrr > 0
    ) expanded
"""


def compute_nrr(period_start: str, period_end: str) -> int:
    with _get_conn() as conn, conn.cursor() as cur:
        cur.execute(NRR_QUERY, {"period_start": period_start, "period_end": period_end})
        row = cur.fetchone()
        return int(row[0]) if row else 10000
