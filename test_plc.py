from plc import MotorStyrning

def test_start_och_sjalvhallning():
    plc = MotorStyrning()
    assert plc.cykel(start=True) == (True, False)
    assert plc.cykel() == (True, False)

def test_stopp():
    plc = MotorStyrning()
    plc.cykel(start=True)
    assert plc.cykel(stopp=True) == (False, False)

def test_nodstopp_blockerar():
    plc = MotorStyrning()
    plc.cykel(start=True)
    assert plc.cykel(nodstopp=True) == (False, True)
    assert plc.cykel(start=True, nodstopp=True) == (False, True)

def test_drifttid_och_starter():
    plc = MotorStyrning()
    plc.cykel(start=True)   # start 1, drifttid 1
    plc.cykel()             # självhållning, drifttid 2
    plc.cykel(stopp=True)   # av, ingen drifttid
    plc.cykel(start=True)   # start 2, drifttid 3
    assert plc.antal_starter == 2
    assert plc.drifttid_cykler == 3

def test_overlast_och_givare():
    plc = MotorStyrning()
    plc.cykel(start=True)
    assert plc.cykel(overlast=True) == (False, True)
    plc.cykel(start=True)
    assert plc.cykel(givare_full=True) == (False, False)
