import os
import csv
import json
from datetime import datetime

# Set paths
csv_path = r"c:\Users\Manish Kumar\Downloads\Riding Analysis\Riding Analysis\rideBookings.csv"
output_dir = r"c:\Users\Manish Kumar\Downloads\Riding Analysis\Riding Analysis"

# Check if file exists
if not os.path.exists(csv_path):
    print(f"Error: {csv_path} does not exist.")
    exit(1)

# Metrics dictionaries
total_bookings = 0
status_counts = {}
vehicle_stats = {}  # {vehicle_type: {bookings, completed, revenue, distance, rating_sum, rating_count}}
payment_stats = {}  # {payment_method: {bookings, revenue}}
customer_cancel_reasons = {}
driver_cancel_reasons = {}
incomplete_reasons = {}
hourly_bookings = {i: 0 for i in range(24)}
daily_bookings = {i: 0 for i in range(7)}  # 0=Monday, 6=Sunday
monthly_bookings = {}  # YYYY-MM: count

completed_bookings = 0
total_revenue = 0.0
total_distance = 0.0
distance_count = 0
driver_ratings_sum = 0.0
driver_ratings_count = 0
customer_ratings_sum = 0.0
customer_ratings_count = 0

print("Starting analysis of rideBookings.csv...")

with open(csv_path, mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        total_bookings += 1
        
        # 1. Booking Status
        status = row.get('Booking Status', 'Unknown')
        status_counts[status] = status_counts.get(status, 0) + 1
        
        # 2. Date and Time parse
        date_str = row.get('Date', '')
        time_str = row.get('Time', '')
        if date_str:
            try:
                dt_obj = datetime.strptime(date_str, '%Y-%m-%d')
                month_key = dt_obj.strftime('%Y-%m')
                monthly_bookings[month_key] = monthly_bookings.get(month_key, 0) + 1
                
                day_of_week = dt_obj.weekday()
                daily_bookings[day_of_week] += 1
            except ValueError:
                pass
                
        if time_str:
            try:
                hour = int(time_str.split(':')[0])
                if 0 <= hour < 24:
                    hourly_bookings[hour] += 1
            except (ValueError, IndexError):
                pass
                
        # 3. Vehicle Type
        vehicle = row.get('Vehicle Type', 'Unknown')
        if vehicle not in vehicle_stats:
            vehicle_stats[vehicle] = {
                'bookings': 0, 'completed': 0, 'revenue': 0.0, 
                'distance': 0.0, 'distance_count': 0,
                'driver_rating_sum': 0.0, 'driver_rating_count': 0,
                'customer_rating_sum': 0.0, 'customer_rating_count': 0
            }
        vehicle_stats[vehicle]['bookings'] += 1
        
        # 4. Payment Method
        pay_method = row.get('Payment Method', 'Unknown')
        if not pay_method or pay_method == 'null':
            pay_method = 'Unknown'
        if pay_method not in payment_stats:
            payment_stats[pay_method] = {'bookings': 0, 'revenue': 0.0}
        payment_stats[pay_method]['bookings'] += 1
        
        # Extract numerical metrics for completed/incomplete rides
        is_completed = (status == 'Completed')
        
        booking_value_str = row.get('Booking Value', 'null')
        booking_value = 0.0
        if booking_value_str and booking_value_str != 'null':
            try:
                booking_value = float(booking_value_str)
            except ValueError:
                pass
                
        distance_str = row.get('Ride Distance', 'null')
        distance = 0.0
        has_distance = False
        if distance_str and distance_str != 'null':
            try:
                distance = float(distance_str)
                has_distance = True
            except ValueError:
                pass
                
        driver_rating_str = row.get('Driver Ratings', 'null')
        driver_rating = None
        if driver_rating_str and driver_rating_str != 'null':
            try:
                driver_rating = float(driver_rating_str)
            except ValueError:
                pass
                
        customer_rating_str = row.get('Customer Rating', 'null')
        customer_rating = None
        if customer_rating_str and customer_rating_str != 'null':
            try:
                customer_rating = float(customer_rating_str)
            except ValueError:
                pass
        
        # Accumulate metrics if Completed
        if is_completed:
            completed_bookings += 1
            total_revenue += booking_value
            vehicle_stats[vehicle]['completed'] += 1
            vehicle_stats[vehicle]['revenue'] += booking_value
            payment_stats[pay_method]['revenue'] += booking_value
            
            if has_distance:
                total_distance += distance
                distance_count += 1
                vehicle_stats[vehicle]['distance'] += distance
                vehicle_stats[vehicle]['distance_count'] += 1
                
            if driver_rating is not None:
                driver_ratings_sum += driver_rating
                driver_ratings_count += 1
                vehicle_stats[vehicle]['driver_rating_sum'] += driver_rating
                vehicle_stats[vehicle]['driver_rating_count'] += 1
                
            if customer_rating is not None:
                customer_ratings_sum += customer_rating
                customer_ratings_count += 1
                vehicle_stats[vehicle]['customer_rating_sum'] += customer_rating
                vehicle_stats[vehicle]['customer_rating_count'] += 1
                
        # 5. Cancellation Reasons
        c_reason = row.get('Reason for cancelling by Customer', 'null')
        if c_reason and c_reason != 'null':
            customer_cancel_reasons[c_reason] = customer_cancel_reasons.get(c_reason, 0) + 1
            
        d_reason = row.get('Driver Cancellation Reason', 'null')
        if d_reason and d_reason != 'null':
            driver_cancel_reasons[d_reason] = driver_cancel_reasons.get(d_reason, 0) + 1
            
        inc_reason = row.get('Incomplete Rides Reason', 'null')
        if inc_reason and inc_reason != 'null':
            incomplete_reasons[inc_reason] = incomplete_reasons.get(inc_reason, 0) + 1

# Calculate averages
avg_distance = total_distance / distance_count if distance_count > 0 else 0
avg_driver_rating = driver_ratings_sum / driver_ratings_count if driver_ratings_count > 0 else 0
avg_customer_rating = customer_ratings_sum / customer_ratings_count if customer_ratings_count > 0 else 0

# Sort maps for top reasons
sorted_customer_cancel = sorted(customer_cancel_reasons.items(), key=lambda x: x[1], reverse=True)
sorted_driver_cancel = sorted(driver_cancel_reasons.items(), key=lambda x: x[1], reverse=True)
sorted_incomplete = sorted(incomplete_reasons.items(), key=lambda x: x[1], reverse=True)

# Prepare results
results = {
    'total_bookings': total_bookings,
    'completed_bookings': completed_bookings,
    'completion_rate': (completed_bookings / total_bookings) * 100 if total_bookings > 0 else 0,
    'total_revenue': total_revenue,
    'average_distance': avg_distance,
    'average_driver_rating': avg_driver_rating,
    'average_customer_rating': avg_customer_rating,
    'status_counts': status_counts,
    'vehicle_stats': vehicle_stats,
    'payment_stats': payment_stats,
    'top_customer_cancel_reasons': sorted_customer_cancel[:5],
    'top_driver_cancel_reasons': sorted_driver_cancel[:5],
    'top_incomplete_reasons': sorted_incomplete[:5],
    'hourly_bookings': hourly_bookings,
    'daily_bookings': daily_bookings,
    'monthly_bookings': dict(sorted(monthly_bookings.items()))
}

# Write text report
report_path = os.path.join(output_dir, "riding_analysis_report.json")
with open(report_path, 'w', encoding='utf-8') as rf:
    json.dump(results, rf, indent=4)

print(f"Analysis complete. JSON report written to {report_path}")

# Now attempt plotting with matplotlib if possible
try:
    import matplotlib.pyplot as plt
    import seaborn as sns
    sns.set_theme(style="whitegrid")
    
    # 1. Booking Status Pie Chart
    plt.figure(figsize=(8, 6))
    labels = list(status_counts.keys())
    sizes = list(status_counts.values())
    colors = ['#2ec4b6', '#e71d36', '#ff9f1c', '#011627', '#e0e0e0']
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors[:len(labels)], 
            textprops={'fontsize': 12}, wedgeprops={'edgecolor': 'w', 'linewidth': 1})
    plt.title('Distribution of Ride Booking Statuses', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'booking_status_distribution.png'), dpi=150)
    plt.close()
    
    # 2. Revenue by Vehicle Type Bar Chart
    plt.figure(figsize=(10, 6))
    vehicles = [v for v in vehicle_stats.keys() if vehicle_stats[v]['revenue'] > 0]
    revenue = [vehicle_stats[v]['revenue'] for v in vehicles]
    # Sort by revenue
    vehicles_sorted, revenue_sorted = zip(*sorted(zip(vehicles, revenue), key=lambda x: x[1], reverse=True))
    
    ax = sns.barplot(x=list(revenue_sorted), y=list(vehicles_sorted), palette='viridis')
    plt.title('Total Revenue by Vehicle Type (Completed Rides)', fontsize=14, fontweight='bold')
    plt.xlabel('Revenue (INR)', fontsize=12)
    plt.ylabel('Vehicle Type', fontsize=12)
    # Add values on bars
    for i, v in enumerate(revenue_sorted):
        ax.text(v + (max(revenue_sorted)*0.01), i, f"₹{v:,.0f}", va='center', fontweight='semibold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'revenue_by_vehicle_type.png'), dpi=150)
    plt.close()
    
    # 3. Monthly Booking Trend
    plt.figure(figsize=(10, 5))
    months = list(dict(sorted(monthly_bookings.items())).keys())
    counts = list(dict(sorted(monthly_bookings.items())).values())
    sns.lineplot(x=months, y=counts, marker='o', color='#4361ee', linewidth=2.5)
    plt.title('Monthly Ride Bookings Trend', fontsize=14, fontweight='bold')
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Number of Bookings', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'monthly_booking_trend.png'), dpi=150)
    plt.close()
    
    # 4. Hourly Bookings (Peak Hours)
    plt.figure(figsize=(10, 5))
    hours = list(hourly_bookings.keys())
    hour_counts = list(hourly_bookings.values())
    sns.barplot(x=hours, y=hour_counts, color='#ff7096')
    plt.title('Hourly Bookings Distribution (Peak Hours)', fontsize=14, fontweight='bold')
    plt.xlabel('Hour of the Day (24-hour)', fontsize=12)
    plt.ylabel('Number of Bookings', fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'hourly_peak_hours.png'), dpi=150)
    plt.close()
    
    print("Matplotlib charts successfully generated and saved!")
except Exception as e:
    print(f"Skipping chart plotting: {e}")
