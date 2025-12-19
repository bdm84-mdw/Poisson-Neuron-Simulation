# Poisson Neuron Simulation
This code simulates the firing of a poisson neuron, a theoretical neuron whose action potentials fire in a Poisson distribution. The main features of a Poisson neuron are that it has an average firing rate (Hz) and the probability of an action potential firing does not depend on when the last action potential was fired. Given these assumptions, the code asks the user for an average firing rate and the duration of simulation (s) and draws the raster plot of the simulated firing. 

Some examples are below:
![Raster plot of Poisson Neuron firing at 5 Hz for 20s](images/Spike_train_5hz_20s.png) 

![Raster plot of Poisson Neuron firing at 10 Hz for 20s](images/10hz_20s.png) 

As can be seen in the plots, a poisson neuron does not fire uniformly but alternates between firing in burst and firing sparsely. The sparse firing becomes less frequent as the average rate of firing increases. 