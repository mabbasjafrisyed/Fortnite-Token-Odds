#after opening x amount of chests, what is the probability that you have the fortnite token
import numpy as np
import matplotlib.pyplot as plt 

probabilities =[]
probabilities_2 =[]
probabilities_3 =[]
rnd = np.random.default_rng()
chest_counts = [100,500, 1000,5000, 10000, 25000, 50000, 100000, 137500, 200000, 300000,500000,1000000] #Significant milestones of opened chests, this amount could be higher when considering squads
chest_odds = rnd.geometric(p=1/137500,size = 1000000) #odds
chest_odds_2 = rnd.geometric(p=1/13750,size = 1000000) #odds times 10
chest_odds_3 = rnd.geometric(p=2/137500,size = 1000000) #odds times 2

for i in range(len(chest_counts)):
    fortnite = np.mean(chest_odds <= chest_counts[i])
    probabilities.append(fortnite)

for j in range(len(chest_counts)):
    fortnite_2 = np.mean(chest_odds_2 <= chest_counts[j])
    probabilities_2.append(fortnite_2)

for k in range(len(chest_counts)):
    fortnite_3 = np.mean(chest_odds_3 <= chest_counts[k])
    probabilities_3.append(fortnite_3)

#Labels
plt.title("After opening N chests, What are the Odds that someone has the Fortnite Token")
plt.xlabel("# of Chests Opened")
plt.ylabel("Probability of attaining the Fortnite Token")
plt.xticks([0,250000,500000,750000,1000000])
plt.ticklabel_format(style='plain',axis='x')

#customization
line_style =dict(marker = '.',
                 ms = 20, 
                 linewidth = '2')


plt.plot(chest_counts,probabilities,**line_style,mfc = '#0d5b63',mec = '#18a6ad', linestyle ='solid',color = '#31e1eb', label = 'OG Odds')
plt.plot(chest_counts,probabilities_2,**line_style,mfc = '#c71e32',mec = '#820a18', linestyle ='solid',color = '#e6374b', label = 'Odds times 10')
plt.plot(chest_counts,probabilities_3,**line_style,mfc = '#11ab28',mec = '#095e16', linestyle ='solid',color = '#2deb49', label = 'Odds times 2')
plt.legend()
plt.show()






