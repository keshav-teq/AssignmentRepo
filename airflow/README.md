# Zombie Survival Airflow
Zombies are roaming all around, and our baricaded safehouse stands surrounded by three layered walls. The zombie infested world has been walled much akin to AOT's three walls. But in our world, the walls play a simple role.

**Wall 1** or **Zone 1** stands as our first layer which acts as the first defensive layer between us and the zombies.

**Wall 2** or **Zone 2** stands as the response layer wherein guns and our defensive mechanism has been placed which eliminates all the zombies trapped between Wall 1 and Wall 2.

Finally, the **Wall 3** or **Zone 3** stands as the last and final layer to tackle. If the zombies are detected in our final zone then a lockdown is initiated and the safehouse has to be evacuated. 

# Routes
`check_perimeter()` generates a value between 0 to 3, based on which the breach zone is decided.
    0: Indicates all zones are secure.
    1: Indicates 1st layer has been breached. `zone_1` defenses might be ACTIVE or DISARMED.
    2: Indicates the second layer has been breached. `zone_2` guns act as our defenses and eliminate all the zombies based on `gun_perimeter`.
    3: Indicates a Critial Level breach and the safehouse has to be locked down.

`route_zone()` routes the DAG to the correct zone.

`zone_1_defense()` chooses between ["ACTIVE", "DISARMED"], based on the values if the traps are "ACTIVE" the defenses are secure and move ahead. If the traps are "DISARMED", a random value between 1 to 10 is generated and that count of traps is rearmed.

`zone_2_response()` checks on random if ZONE 1 has some zombies or not. If there are zombies then the guns are activated which eliminate the zombies.

`zone_3_lockdown()` initiates a lockdown of the safehouse.

`all_secure()` means that the safehouse is locked and safe. Perfectly guarded.

`recheck_perimeter()` is the end of our dag run.

The start goes up till route to create the DAG path to follow.
```
start -> check -> route
```
Based on the path, the route decides which to skip and which to follow.
```
route -> zone_1
route -> zone_2
route -> zone_3
route -> secure
```

From the following, finally, the end of DAG run and the next check can be initiated.
```
zone_1, zone_2, zone_3, secure -> recheck  
```
![DAG Runs](https://i.8upload.com/image/99c487d2807aaace/screenshot-2026-08-21-112239.png)

![Graph](https://i.8upload.com/image/d81443a9cfc5f0ae/screenshot-2026-08-21-112230.png)

![Listing Runs through Postman](https://i.8upload.com/image/2e815174d4563da2/screenshot-2026-08-21-151644.png)

![Initializing DAG Run through Postman](https://i.8upload.com/image/493d261d814a67c7/screenshot-2026-08-21-151851.png)
