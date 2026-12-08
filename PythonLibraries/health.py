#HEALTH CARE ANALYSIS
import numpy as np
#Columns: Patient1, patient2 and patient3
#row: three illustrative timings readings of heart rate
heart_rate=np.array([[80,90,100],
                    [85,95,105],    
                    [90,100,110]])
#Average heart rate of each patient
avg_heart_rate=heart_rate.mean(axis=0)
print("Average heart rate of each patient:")
print(avg_heart_rate)
#highest heart rate of each patient
print(heart_rate.max(axis=0))
#Readings above threshold of 80
print(heart_rate>80)