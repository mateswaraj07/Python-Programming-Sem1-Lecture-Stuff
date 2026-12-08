#Electricity Consumption Analysis
import numpy as np
consumption=np.array([[2.4,3.2,2.1,1.4],
                    [2.5,5.6,3.5,2.8],  
                    [3.6,3.9,3.7,5.8]
                    ])
#Average Consumption
print("Avaerage Conusmption: ", np.mean(consumption))
print("Consumption variation: ",np.std(consumption))
print("Peak Consumption: ",np.max(consumption))
print("Peak Hour: ",np.argmax(consumption))