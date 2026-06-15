# 🚗 Riding Analysis & Booking Insights Dashboard

An end-to-end data analysis and visualization project analyzing **150,000 ride bookings**. This repository contains a comprehensive Power BI dashboard (`yt.pbix`), raw booking data (`rideBookings.csv`), and automated Python analysis scripts providing actionable insights into ride status distribution, vehicle-wise revenue, customer and driver cancellation behaviors, and peak booking patterns.

---

## 📊 Dashboard Preview

Below is a preview of the interactive Power BI Riding Analysis Dashboard:

![Riding Analysis Dashboard Preview](dashboard_preview.png)

---

## 📈 Key Performance Indicators (KPIs)

Based on the statistical analysis of the dataset, here are the core metrics for the ride-hailing operations:

| Metric | Value | Description |
| :--- | :--- | :--- |
| **Total Bookings** | **150,000** | Total ride requests registered in the system |
| **Completed Rides** | **93,000** | Successfully completed bookings |
| **Ride Completion Rate** | **62.0%** | Percentage of requests that resulted in a completed ride |
| **Total Revenue** | **₹47.26 Million** | Total billing amount generated from completed rides |
| **Average Ride Distance** | **26.0 km** | Average distance covered per completed ride |
| **Average Customer Rating** | **4.40 / 5.0** | Average feedback score given by riders |
| **Average Driver Rating** | **4.23 / 5.0** | Average feedback score given by drivers |

---

## 🔍 Detailed Data Analysis

### 1. Booking Status Distribution
Understanding the lifecycle of booking requests reveals operational bottlenecks:

![Booking Status Distribution](booking_status_distribution.png)

*   **Completed Rides:** **62.0%** (93,000 bookings)
*   **Cancelled by Driver:** **18.0%** (27,000 bookings) — *Major operational leak.*
*   **Cancelled by Customer:** **7.0%** (10,500 bookings)
*   **No Driver Found:** **7.0%** (10,500 bookings)
*   **Incomplete Rides:** **6.0%** (9,000 bookings)

> [!WARNING]  
> **Driver Cancellations** represent 18% of all ride requests (nearly 3 times customer cancellations). Reducing this driver-churn rate is critical to improving user experience and increasing overall booking completion.

---

### 2. Vehicle Type Performance & Revenue
Analysing ride volume and revenue contribution across different vehicle categories:

![Revenue by Vehicle Type](revenue_by_vehicle_type.png)

| Vehicle Type | Bookings | Completed | Completion Rate | Revenue (INR) | Avg. Distance (km) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Auto** | 37,419 | 23,155 | 61.9% | **₹11,727,615** | 26.0 km |
| **Go Mini** | 29,806 | 18,549 | 62.2% | **₹9,411,418** | 26.0 km |
| **Go Sedan** | 27,141 | 16,676 | 61.4% | **₹8,538,560** | 26.0 km |
| **Bike** | 22,517 | 14,034 | 62.3% | **₹7,144,913** | 26.0 km |
| **Premier Sedan** | 18,111 | 11,252 | 62.1% | **₹5,733,655** | 25.9 km |
| **eBike** | 10,557 | 6,551 | 62.1% | **₹3,298,157** | 26.3 km |
| **Uber XL** | 4,449 | 2,783 | 62.6% | **₹1,406,256** | 25.7 km |

> [!TIP]  
> **Auto** remains the most dominant category, generating the highest volume of bookings (37.4K) and leading revenue contribution (~₹11.73M), followed closely by **Go Mini** and **Go Sedan**.

---

### 3. Temporal Booking Patterns (Peak Hours & Monthly Trends)

#### 🕒 Peak Booking Hours
Bookings show a distinct dual-peak pattern corresponding to morning office hours and evening rush hours:

![Hourly Peak Hours](hourly_peak_hours.png)

*   **Evening Peak:** The absolute highest booking volume occurs between **5:00 PM and 7:00 PM (17:00 - 19:00)**, peaking at **6:00 PM** with **12,397 bookings**.
*   **Morning Peak:** A secondary peak occurs at **10:00 AM** with **9,577 bookings**.
*   **Night Slack:** Bookings fall to their lowest between **12:00 AM and 4:00 AM**.

#### 📅 Monthly Booking Volume
Ride demand remains highly consistent throughout the year, averaging ~12.5k bookings per month.

![Monthly Booking Trend](monthly_booking_trend.png)

*   **Highest Month:** July 2024 (**12,897 bookings**) and January 2024 (**12,861 bookings**)
*   **Lowest Month:** February 2024 (**11,927 bookings**)

---

### 4. Cancellation & Incomplete Ride Insights

#### 🚫 Customer Cancellation Reasons (Total: 10,500)
1.  **Wrong Address:** 2,362 cancellations
2.  **Change of plans:** 2,353 cancellations
3.  **Driver is not moving towards pickup location:** 2,335 cancellations
4.  **Driver asked to cancel:** 2,295 cancellations
5.  **AC is not working:** 1,155 cancellations

#### 🚫 Driver Cancellation Reasons (Total: 27,000)
1.  **Customer related issue:** 6,837 cancellations
2.  **The customer was coughing/sick:** 6,751 cancellations
3.  **Personal & Car related issues:** 6,726 cancellations
4.  **More than permitted people in there:** 6,686 cancellations

#### ⚠️ Incomplete Ride Reasons (Total: 9,000)
1.  **Customer Demand:** 3,040 rides
2.  **Vehicle Breakdown:** 3,012 rides
3.  **Other Issue:** 2,948 rides

> [!IMPORTANT]  
> "Driver is not moving towards pickup location" (2,335) and "Driver asked to cancel" (2,295) make up nearly **44%** of customer cancellations, highlighting driver behavior/incentive issues. Similarly, "Vehicle Breakdown" accounts for over **33%** of incomplete rides, showing a need for better vehicle maintenance compliance.

---

### 5. Payment Preferences & Revenue Share
Digital payment options dominate customer transaction preference:

*   **UPI:** **45,909 bookings** | Revenue: **₹21,274,591** (45.0% of total revenue)
*   **Cash:** **25,367 bookings** | Revenue: **₹11,756,071** (24.9% of total revenue)
*   **Uber Wallet:** **12,276 bookings** | Revenue: **₹5,669,070** (12.0% of total revenue)
*   **Credit Card:** **10,209 bookings** | Revenue: **₹4,753,767** (10.1% of total revenue)
*   **Debit Card:** **8,239 bookings** | Revenue: **₹3,807,075** (8.1% of total revenue)

---

## 📂 Project Structure

```
├── rideBookings.csv           # Raw dataset (150K rows, 21 columns)
├── yt.pbix                    # Power BI Dashboard file
├── riding_analysis_report.json # Automated Python analysis JSON output
├── README.md                  # Project documentation (this file)
├── dashboard_preview.png      # Power BI Dashboard screenshot
├── booking_status_distribution.png
├── revenue_by_vehicle_type.png
├── monthly_booking_trend.png
└── hourly_peak_hours.png
```

---

## 🛠️ Data Schema & Field Details

The raw dataset `rideBookings.csv` contains the following fields:

*   `Date` / `Time`: Timestamp of the booking.
*   `Booking ID`: Unique identifier for each ride.
*   `Booking Status`: Status of the ride (`Completed`, `Cancelled by Driver`, `Cancelled by Customer`, `No Driver Found`, `Incomplete`).
*   `Customer ID`: Unique identifier for the customer.
*   `Vehicle Type`: Vehicle category requested (`eBike`, `Go Sedan`, `Auto`, `Premier Sedan`, `Bike`, `Go Mini`, `Uber XL`).
*   `Pickup Location` / `Drop Location`: Location names in the Delhi NCR area.
*   `Avg VTAT` (Vehicle Turnaround Time): Average time taken for the vehicle to reach the customer.
*   `Avg CTAT` (Customer Turnaround Time): Average time taken for the customer to board the vehicle.
*   `Cancelled Rides by Customer`: Cancellation indicator (1 or null).
*   `Reason for cancelling by Customer`: Reasons provided by the rider.
*   `Cancelled Rides by Driver`: Cancellation indicator (1 or null).
*   `Driver Cancellation Reason`: Reasons provided by the driver.
*   `Incomplete Rides`: Indicator for incomplete journeys (1 or null).
*   `Incomplete Rides Reason`: Reasons for ride discontinuation (e.g., breakdown, customer demand).
*   `Booking Value`: Total fare of the ride (INR).
*   `Ride Distance`: Distance of the trip (km).
*   `Driver Ratings`: Score given by the customer (1 to 5).
*   `Customer Rating`: Score given by the driver (1 to 5).
*   `Payment Method`: Mode of payment used (`UPI`, `Cash`, `Debit Card`, `Credit Card`, `Uber Wallet`).

---

## 🚀 How to Open the Power BI Dashboard

1.  Ensure you have **Power BI Desktop** installed on your system.
2.  Clone this repository or download the files.
3.  Open `yt.pbix` in Power BI Desktop.
4.  If prompted to update data source, point it to the local `rideBookings.csv` file in your directory.
