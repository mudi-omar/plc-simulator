"""PLC-simulator: motorstyrning med start/stopp, nödstopp och givare.

Simulerar enkel ladder-logik: motorn går när start är intryckt och
inget nödstopp eller överlast larmar. Självhållning håller motorn
igång tills stopp eller larm bryter kretsen.
"""

class MotorStyrning:
    def __init__(self):
        self.motor = False
        self.larm = False
        self.drifttid_cykler = 0  # antal scan-cykler motorn har gått
        self.antal_starter = 0    # antal gånger motorn startat (AV -> PÅ)

    def cykel(self, start=False, stopp=False, nodstopp=False, overlast=False, givare_full=False):
        """En PLC-scan-cykel. Returnerar (motor, larm)."""
        self.larm = nodstopp or overlast
        var_pa = self.motor
        if self.larm or stopp or givare_full:
            self.motor = False
        elif start:
            self.motor = True
        # annars självhållning: motor behåller sitt läge
        if self.motor:
            self.drifttid_cykler += 1
            if not var_pa:
                self.antal_starter += 1
        return self.motor, self.larm

if __name__ == "__main__":
    plc = MotorStyrning()
    steg = [
        ("Start", dict(start=True)),
        ("Släpp start (självhållning)", dict()),
        ("Givare full", dict(givare_full=True)),
        ("Start igen", dict(start=True)),
        ("Nödstopp", dict(nodstopp=True)),
        ("Start med nödstopp aktivt", dict(start=True, nodstopp=True)),
        ("Återställ + start", dict(start=True)),
        ("Stopp", dict(stopp=True)),
    ]
    for namn, ingangar in steg:
        motor, larm = plc.cykel(**ingangar)
        print(f"{namn:35} motor={'PÅ' if motor else 'AV'}  larm={'JA' if larm else 'nej'}")
