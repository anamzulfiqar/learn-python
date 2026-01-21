weight = 8.4
# Ground Shipping
if weight <= 2:
  cost_ground = weight*1.5+20
elif weight > 2 and weight <= 6:
  cost_ground = weight*3.0+20
elif weight > 6 and weight <= 10:
  cost_ground = weight*4.00+20
else:
  cost_ground = weight*4.75 + 20
print(cost_ground)
premium_ground_shipping = 125.00
print(premium_ground_shipping)

# Drone shipping
weight = 1.5
if weight <= 2:
  cost_premium = weight*4.50
elif weight > 2 and weight <= 6:
  cost_premium = weight*9.0
elif weight > 6 and weight <= 10:
  cost_premium = weight*12.00
else:
  cost_premium = weight*14.25 
print(cost_premium)






