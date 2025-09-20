import sys

import time



def Axell():
    lirik = [


    
       ("Do you think I have forgotten?", 0.11),
       ("Do you think I have forgotten?", 0.12),
       ("Do you think I have forgotten?", 0.13), 
       ("About you?", 0.3),
       ("There was something 'bout you..... that now I can't remember", 0.058 ),
       ("It's the same damn thing... that made my heart surrender", 0.084),
       ("And I miss you on a train, I miss you in the morning", 0.09),
       ("I.... never know what to think about", 0.104),
       ("I think about youuuuu ", 0.092),
    ]
    delay = [1.2, 1.3, 0.7, 3.3, 0.52, 0.5, 0.4, 0.36, 0.4 ]
    print ("\n== About You - The 1975==")
    







    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush ()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')

    

Axell()

