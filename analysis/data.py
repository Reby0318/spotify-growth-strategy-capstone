"""Sourced input data for the Spotify growth-strategy capstone.

Every number in this file comes from a public source. The source key in the
right-hand comment matches the reference list in the report (data/sources.csv).
Figures are in EUR millions unless noted. Nothing in this file is an estimate;
all assumptions live in model.py so data and judgment stay separate.
"""

YEARS = list(range(2016, 2026))

# SEC XBRL company facts for Spotify (CIK 0001639920), Form 20-F annual values. [SEC-XBRL]
REVENUE = dict(zip(YEARS, [2952, 4090, 5259, 6764, 7880, 9668, 11727, 13247, 15673, 17186]))
COST_OF_REVENUE = dict(zip(YEARS, [2551, 3241, 3906, 5042, 5865, 7077, 8801, 9850, 10949, 11690]))
RND = dict(zip(YEARS, [207, 396, 493, 615, 837, 912, 1387, 1725, 1486, 1393]))
SALES_MARKETING = dict(zip(YEARS, [368, 567, 620, 826, 1029, 1135, 1572, 1533, 1392, 1426]))
GNA = dict(zip(YEARS, [175, 264, 283, 354, 442, 450, 626, 585, 481, 479]))
OPERATING_INCOME = dict(zip(YEARS, [-349, -378, -43, -73, -293, 94, -659, -446, 1365, 2198]))
NET_INCOME = dict(zip(YEARS, [-539, -1235, -78, -186, -581, -34, -430, -532, 1138, 2212]))
OPERATING_CASH_FLOW = dict(zip(YEARS, [101, 179, 344, 573, 259, 361, 46, 680, 2301, 2933]))
CAPEX = dict(zip(YEARS, [27, 36, 125, 135, 78, 85, 25, 6, 17, 61]))
CASH = dict(zip(YEARS, [755, 477, 891, 1065, 1151, 2744, 2483, 3114, 4781, 5258]))
EMPLOYEES_AVG = dict(zip(YEARS, [2084, 2960, 3651, 4405, 5584, 6617, 8359, 9123, 7691, 7287]))
SHARE_BASED_COMP = dict(zip(YEARS, [53, 65, 88, 122, 176, 223, 381, 321, 267, 248]))

# Segment revenue and user metrics from Spotify Q4 / annual press releases and 20-F. [SPOT-Q4-22] [SPOT-Q4-23] [SPOT-20F-25]
SEG_YEARS = list(range(2019, 2026))
PREMIUM_REVENUE = dict(zip(SEG_YEARS, [6086, 7135, 8460, 10251, 11566, 13817, 15350]))
AD_REVENUE = dict(zip(SEG_YEARS, [678, 745, 1208, 1476, 1681, 1856, 1836]))
MAU_YE = dict(zip(SEG_YEARS, [271, 345, 406, 489, 602, 675, 751]))           # millions, year end
SUBS_YE = dict(zip(SEG_YEARS, [124, 155, 180, 205, 236, 263, 290]))          # millions, year end
SUBS_YE_2018 = 96                                                            # [SPOT-Q4-19]
AD_MAU_YE = {2022: 295, 2023: 379, 2024: 425, 2025: 476}                     # millions
PREMIUM_ARPU_REPORTED_2025 = 4.63                                            # EUR / month [SPOT-20F-25]

# Quarterly results, EUR millions / millions of users. [SPOT-Q1-26] [SPOT-Q2-26] plus 2025 quarterly releases.
QUARTERS = ["Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26 (guide)"]
Q_REVENUE = [4190, 4193, 4272, 4531, 4533, 4777, 5000]
Q_OPERATING_INCOME = [509, 406, 582, 701, 715, 655, 670]
Q_SUBS = [268, 276, 281, 290, 293, 300, 305]
Q_MAU = [678, 696, 713, 751, 761, 777, 788]
Q_GROSS_MARGIN = [31.6, 31.5, 31.6, 33.1, 33.0, 33.4, 32.9]

# Q2 2026 detail. [SPOT-Q2-26]
Q2_26 = dict(revenue=4777, premium_revenue=4331, ad_revenue=446, cost_of_revenue=3181,
             rnd=403, sales_marketing=390, gna=148, operating_income=655,
             gross_margin=33.4, premium_gm=34.9, ad_gm=19.1, premium_arpu=4.89,
             fcf=797, mau=777, subs=300, ad_mau=494, cash_and_investments=9400,
             ltm_fcf=3300)

# US Premium Individual list price history, USD / month. [PRICE-US]
US_PRICE_HISTORY = [("2011", 9.99), ("Jul 2023", 10.99), ("Jul 2024", 11.99), ("Feb 2026", 12.99)]
US_PLAN_PRICES_2026 = {"Individual": 12.99, "Duo": 18.99, "Family": 21.99}

# Competitor US individual prices, 2026, USD / month. [PRICE-COMP]
COMPETITOR_PRICES_2026 = {
    "Spotify Premium": 12.99,
    "Amazon Music Unlimited (non-Prime)": 12.99,
    "Amazon Music Unlimited (Prime)": 11.99,
    "Apple Music": 10.99,
    "YouTube Music Premium": 10.99,
    "Tidal": 10.99,
}

# Industry. [IFPI-2026] [MIDIA-2025]
IFPI = dict(global_revenue_2025_usd_bn=31.7, growth_2025=6.4, streaming_share=69.6,
            paid_sub_share=52.4, paid_sub_growth=8.8, paid_sub_users_m=837,
            years_of_growth=11)
MIDIA = dict(global_subscribers_2025_m=921.6, subscriber_growth=10.1,
             spotify_share=31.4, youtube_share=12.4, youtube_share_2020=7.9)

# Payouts to rights holders. [LOUD-CLEAR-26]
PAYOUTS = dict(paid_2025_usd_bn=11.0, cumulative_usd_bn=70.0, artists_over_100k=13800,
               artists_over_1m=1500)

# Superfan evidence. [LUMINATE-25] [GS-MITA-25] [TME-SVIP]
SUPERFAN = dict(us_share_of_listeners=20, live_spend_premium_pct=66, physical_premium_pct=105,
                merch_buyers_superfan=70, merch_buyers_general=26,
                gs_superfan_share_of_subs=20, gs_spend_multiple=2.0, gs_uplift_usd_bn=4.3,
                tme_svip_m_2024q3=10, tme_svip_m_2025q2=15, tme_svip_m_2025ye=20,
                tme_svip_price_multiple=5)

# AI-generated uploads at Deezer, share of daily deliveries. [DEEZER-AI]
DEEZER_AI = [("Jan 25", 10), ("Apr 25", 18), ("Sep 25", 28), ("Nov 25", 34),
             ("Jan 26", 39), ("Apr 26", 44), ("Jul 26", 50)]

# Market data. [MKT-CAP]
MARKET = dict(share_price_usd_2026_09_25=511.38, market_cap_usd_bn=104.7,
              shares_outstanding_m=205.8)

# Churn evidence (older but the only public benchmark). [ANTENNA]
CHURN = dict(spotify_monthly=2.0, apple_music_monthly=6.4)
