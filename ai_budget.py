daily_limit = 100

# Test A 
used_requests = 80
new_requests = 20
service_active = True
blocked = False

remaining_requests = daily_limit - used_requests
fits_batch = new_requests <= remaining_requests
processing_allowed = service_active and not blocked and fits_batch

print("--- Test A ---")
print("Remaining requests:", remaining_requests)
print("New batch fits:", fits_batch)
print("Processing allowed:", processing_allowed)

# Assignment shortcut in first test only
used_requests += new_requests
print("Updated used_requests:", used_requests)

# Test B 
used_requests = 80
new_requests = 21
service_active = True
blocked = False

remaining_requests = daily_limit - used_requests
fits_batch = new_requests <= remaining_requests
processing_allowed = service_active and not blocked and fits_batch

print("\n--- Test B ---")
print("Remaining requests:", remaining_requests)
print("New batch fits:", fits_batch)
print("Processing allowed:", processing_allowed)

# Test C 
used_requests = 10
new_requests = 5
service_active = False
blocked = False

remaining_requests = daily_limit - used_requests
fits_batch = new_requests <= remaining_requests
processing_allowed = service_active and not blocked and fits_batch

print("\n--- Test C ---")
print("Remaining requests:", remaining_requests)
print("New batch fits:", fits_batch)
print("Processing allowed:", processing_allowed)

# Test D 
used_requests = 10
new_requests = 5
service_active = True
blocked = True

remaining_requests = daily_limit - used_requests
fits_batch = new_requests <= remaining_requests
processing_allowed = service_active and not blocked and fits_batch

print("\n--- Test D ---")
print("Remaining requests:", remaining_requests)
print("New batch fits:", fits_batch)
print("Processing allowed:", processing_allowed)