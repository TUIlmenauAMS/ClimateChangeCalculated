#!/usr/bin/env python3
"""School-level rare-event calculation for Episode 11 (slide 16, revised Dec 2026).

My observation: about 1000 miles of Tesla FSD (Supervised, SAE Level 2) in California,
zero critical interventions and zero near-misses (only takeover: parking).

1) Rule of three: with 0 events in n miles, the 95 % upper bound of the event rate is
   lambda_95 = -ln(0.05)/n ~ 3/n   (Poisson: P(0 events) = exp(-lambda n)).
2) What the same 1000 miles cannot show: the expected number of crashes/fatalities
   at human rates is far below 1, so "zero crashes" was expected anyway.

Sources: NHTSA 2024 fatality rate; Tesla Vehicle Safety Report (mid-2026,
airbag-level "major collision"); Tesla's own US-average estimate; Destatis/BASt 2024.
"""

import math

MILES = 1000
KM = MILES * 1.609344

US_FATALITIES_PER_100M_MILES = 1.19                 # NHTSA 2024
FSD_MILES_PER_MAJOR = 5_690_675                     # Tesla, rolling 12 months ~mid-2026
TESLA_MANUAL_AEB_MILES_PER_MAJOR = 2_076_014
US_AVG_MILES_PER_MAJOR_TESLA_EST = 698_781
DE_FATAL_PER_BILLION_KM = 3.8                       # Destatis / BASt 2024

lam95 = -math.log(0.05) / MILES
print(f"Distance: {MILES} miles = {KM:.0f} km; observed critical events: 0")
print(f"Rule of three: lambda_95 = {lam95:.5f} per mile  (3/n = {3 / MILES:.5f})")
print(f"  -> at most about 1 critical moment per {1 / lam95:.0f} miles is consistent (95 %)")
print()
print("Expected events in the same distance at reference rates (not testable with 1000 miles):")
print(f"  US fatality:                     {MILES * US_FATALITIES_PER_100M_MILES / 1e8:.6f}")
print(f"  Germany fatality:                {KM * DE_FATAL_PER_BILLION_KM / 1e9:.6f}")
print(f"  US-average major crash (Tesla):  {MILES / US_AVG_MILES_PER_MAJOR_TESLA_EST:.4f}")
print(f"  Tesla manual + AEB major crash:  {MILES / TESLA_MANUAL_AEB_MILES_PER_MAJOR:.4f}")
print(f"  Tesla FSD major crash (company): {MILES / FSD_MILES_PER_MAJOR:.5f}")
print()
n_needed = 3 * US_AVG_MILES_PER_MAJOR_TESLA_EST
print(f"Zero major crashes needed to bound the rate below the US average (rule of three): "
      f"~{n_needed / 1e6:.1f} million miles")
