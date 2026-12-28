model_name = "Demo Model"
request_count = 0
cost_per_request = 0.5
service_active = True
additional_requests = 0

# Usage cost calculations
initial_cost = request_count * cost_per_request
updated_request_count = request_count + additional_requests
updated_cost = updated_request_count * cost_per_request
cost_difference = updated_cost - initial_cost

# Display the formatted usage report
print("=== AI Usage Report ===")
print(f"Model Name: {model_name}")
print(f"Service Active: {service_active}")
print(f"Initial Requests: {request_count}")
print(f"Initial Usage Cost: {initial_cost}")
print(f"Updated Request Count: {updated_request_count}")
print(f"Updated Usage Cost: {updated_cost}")
print(f"Cost Difference: {cost_difference}")