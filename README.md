# PLC-simulator

Simulering av PLC-logik för motorstyrning i Python: start/stopp med självhållning, nödstopp, överlastlarm, givare som stoppar processen samt räkning av drifttid (scan-cykler) och antal starter.

## Resultat
5 enhetstester täcker självhållning, nödstopp, överlastlarm, givare samt drifttid och antal starter – alla godkända.

## Kör
```bash
python plc.py
```

## Tester
```bash
python -m pytest
```

## Vad jag lärde mig
Hur ladder-logikens scan-cykel fungerar och hur säkerhetsfunktioner som nödstopp prioriteras över startsignaler. Kopplat till mitt intresse för automation och mekatronik.

Av Mudi Omar, högskoleingenjörsstudent i elektroteknik vid Linnéuniversitetet.
