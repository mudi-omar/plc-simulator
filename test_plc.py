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

def test_overlast_och_givare():
    plc = MotorStyrning()
    plc.cykel(start=True)
    assert plc.cykel(overlast=True) == (False, True)
    plc.cykel(start=True)
    assert plc.cykel(givare_full=True) == (False, False)
