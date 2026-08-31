<div align=\"center\">

# 📊 Telecom Network Performance & KPI Dashboard

*An enterprise-grade telecommunications analytics solution and Power BI dashboard designed to monitor cell-site performance, evaluate operational bottlenecks, and track critical network KPIs.*

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow.svg?style=flat-square&logo=powerbi&logoColor=white)](https://powerbi.microsoft.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-orange.svg?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Status](https://img.shields.io/badge/Status-Production-success.svg?style=flat-square)]()

</div>

---

## 📋 Executive Summary
In modern cellular infrastructure, real-time visibility into cell-site telemetry is critical for maintaining high availability and meeting carrier-grade service level agreements (SLAs). The **Telecom Network Performance & KPI Dashboard** project provides an end-to-end analytical framework—from raw data preprocessing and metric modeling in Python to visual exploration via an interactive Power BI interface. The system tracks core radio access network (RAN) parameters to empower network engineers and management in identifying degradation hotspots.

---

## 📐 Dataset Schema & Data Dictionary
The project ingests and processes automated base station logs. Below is the technical breakdown of the tracked variables:

| Column / Parameter | Data Type | Operational Significance & Description |
| :--- | :--- | :--- |
| **Site_ID** | String | Unique identifier assigned to distinct cellular base station towers. |
| **Region** | String | Geographical deployment zone (e.g., North, South, East, West, Urban, Rural). |
| **Traffic_Volume_GB** | Float | Total user-plane data transferred across the sector. |
| **Call_Drop_Rate (%)** | Float | Percentage of abnormally terminated active calls due to radio link failures. |
| **Availability (%)** | Float | Uptime percentage tracking cell operational reliability. |
| **Latency (ms)** | Float | Round-trip transmission time impacting voice clarity and real-time responsiveness. |
| **Signal_Strength_dBm** | Float | Received signal power level measuring coverage quality. |

---

## ⚙️ Technical Architecture & Methodology
1. **Data Engineering & Preprocessing:** Python and Pandas scripts ingest raw telemetry data, clean missing values, normalize distributions, and structure fields for database insertion.
2. **Key Performance Indicator (KPI) Calculations:** Automated evaluation of network health indices, combining throughput efficiency, drop rates, and site availability.
3. **Interactive Visualization (Power BI):** Designed to deliver dynamic filtering, regional performance comparisons, and executive-level summary cards.

---

## 📈 Core Analytical Insights
* **Capacity vs. Reliability:** High-traffic urban sectors exhibited increased traffic volume loads but maintained stable uptime due to automated load balancing, while specific rural sectors experienced higher latency outliers.
* **Drop Rate Thresholds:** Tracking call drop rates against signal strength ($\text{dBm}$) isolated weak-coverage handoff failures requiring antenna tilt or power adjustments.
* **Uptime Stability:** Fleet-wide cell availability averaged above carrier thresholds, with critical incidents isolated directly through automated exception reporting.

---

## 📂 Repository Structure
```text
├── telecom_kpi_data.csv    # Processed telemetry dataset powering analytics
├── telecom_data.py         # Python automation script for data processing & KPI modeling
└── .gitignore              # Git ignore rules for system and cache files
