"""Portable v2.2.0 regression checks. Run in QGIS or via run_standalone.py.
Synthetic metric geometries only. No local research paths or plugin edits.
"""
import math
import tempfile
import traceback
from pathlib import Path
from qgis.core import (QgsFeature, QgsGeometry, QgsPointXY, QgsVectorLayer,
                       QgsProcessingFeedback, QgsProcessingException)
import processing

OUT = Path(tempfile.mkdtemp(prefix='rivaplan_v220_'))
results = []
X, Y = 500000, 3000000


def line(name, coords):
    lyr = QgsVectorLayer('LineString?crs=EPSG:32644', name, 'memory')
    assert lyr.isValid()
    f = QgsFeature(lyr.fields())
    f.setGeometry(QgsGeometry.fromPolylineXY([QgsPointXY(X+x, Y+y) for x,y in coords]))
    assert lyr.dataProvider().addFeatures([f])[0]
    lyr.updateExtents()
    return lyr


def read_output(path):
    lyr = QgsVectorLayer(str(path), Path(path).stem, 'ogr')
    assert lyr.isValid() and lyr.featureCount() > 0, str(path)
    return lyr


class Log(QgsProcessingFeedback):
    def __init__(self):
        super().__init__()
        self.messages = []
    def pushInfo(self, msg):
        self.messages.append(str(msg))


def test_terminal_selection():
    left = line('left', [(0,50),(1000,50)])
    right = line('right', [(0,-50),(1000,-50)])
    log = Log()
    dest = OUT / 'terminal.gpkg'
    processing.run('rivaplan:make_centerline', {
        'LEFTBANK':left,'RIGHTBANK':right,'DENSIFY_INTERVAL':5.0,
        'BANK_EXCLUSION_DISTANCE':0.5,'MAX_TERMINAL_SNAP':100.0,
        'Centerline':str(dest)}, feedback=log)
    lyr = read_output(dest)
    assert lyr.featureCount() == 1
    geom = next(lyr.getFeatures()).geometry()
    assert geom.isGeosValid() and geom.isSimple() and geom.length() > 900
    assert all(abs(p.y()-Y) < 1 for p in geom.vertices())
    assert any('Connectivity-aware terminal selection:' in m for m in log.messages), log.messages
    assert any('Terminal snapping limits: START 100.000 m; END 100.000 m' in m for m in log.messages), log.messages


def test_invalid_banks():
    left = line('left',[(0,50),(1000,50)])
    right = line('crossing',[(0,-50),(1000,100)])
    try:
        processing.run('rivaplan:make_centerline', {'LEFTBANK':left,'RIGHTBANK':right,
            'Centerline':str(OUT/'invalid.gpkg')})
    except QgsProcessingException as exc:
        assert 'intersect' in str(exc).lower() or 'overlap' in str(exc).lower(), str(exc)
        return
    raise AssertionError('Intersecting banks were accepted')


def migration(bank, missing):
    label = ('bank' if bank else 'center') + ('_missing' if missing else '_window')
    ref = line('ref', [(0,0),(1000,0)])
    if bank:
        old = line('old', [(0,25),(800 if missing else 1000,25)])
        new = line('new', [(0,30),(1000,30)] if missing else
                   [(0,30),(400,30),(500,85),(600,30),(1000,30)])
        alg = 'rivaplan:shifting_distance'
        params = dict(CENTERLINE=ref,OLDBANKLINE=old,NEWBANKLINE=new,BANK=0)
    else:
        old = line('old', [(0,10),(800,10)] if missing else
                   [(0,10),(400,10),(500,65),(600,10),(1000,10)])
        alg = 'rivaplan:centerline_shifting_distance'
        params = dict(NEWCL=ref,OLDCL=old)
    raw_path, final_path = OUT/(label+'_raw.gpkg'), OUT/(label+'_final.gpkg')
    params.update(INTERVAL=100,BEND_THRESHOLD=175.,SPIKE_MULTIPLIER=2.,
                  OUTPUT=str(raw_path),PROCESSED=str(final_path))
    processing.run(alg, params)
    raw, final = read_output(raw_path), read_output(final_path)
    assert raw.fields().names() == final.fields().names()
    assert {'Chainage','Shift','SignedShift','QC_Status','QC_Flags','Method'} <= set(raw.fields().names())
    r = {float(f['Chainage']):f for f in raw.getFeatures()}
    p = {float(f['Chainage']):f for f in final.getFeatures()}
    assert len(r) == raw.featureCount() == 11
    assert len(p) == final.featureCount()
    assert all(str(f['Method']) == 'ORIGINAL' for f in r.values())
    assert all(str(f['QC_Status']) in ('PASS','WARNING','REVIEW') for f in p.values())
    assert all(str(f['Method']) in ('ORIGINAL','WINDOW','PROPORTIONAL') for f in p.values())
    for f in p.values():
        assert math.isclose(f.geometry().length(),float(f['Shift']),abs_tol=.002)
    if missing:
        assert set(p) == set(r)-{900.,1000.}, (set(r),set(p))
        for k in (900.,1000.):
            assert str(r[k]['QC_Status']) == 'NO_INTERSECTION'
            assert r[k]['Shift'] is None or str(r[k]['Shift']) == 'NULL'
        assert all(str(f['Method']) == 'ORIGINAL' for f in p.values())
        assert all(abs(float(f['Shift'])-(5 if bank else 10)) < .002 for f in p.values())
    else:
        assert set(r) == set(p)
        assert str(r[500.]['QC_Status']) == 'REVIEW'
        assert 'SHIFT_SPIKE' in str(r[500.]['QC_Flags'])
        assert math.isclose(float(r[500.]['Shift']),60 if bank else 65,abs_tol=.002)
        # For a straight reference the local window is also perpendicular.
        # A genuine spike remains a contextual warning, not an automatic error.
        assert str(p[500.]['Method']) == 'WINDOW', p[500.].attributes()
        assert str(p[500.]['QC_Status']) == 'WARNING', p[500.].attributes()
        assert 'SHIFT_SPIKE' in str(p[500.]['QC_Flags'])
        assert math.isclose(float(p[500.]['Shift']),float(r[500.]['Shift']),abs_tol=.002)


def check(name, fn):
    try:
        fn()
        results.append(True)
        print('PASS:',name)
    except Exception as exc:
        results.append(False)
        print('FAIL:',name,exc)
        traceback.print_exc()


for name, fn in [
    ('Connectivity-aware selection and explicit terminal limit',test_terminal_selection),
    ('Reject intersecting banks',test_invalid_banks),
    ('Centerline raw/processed window and warning',lambda:migration(False,False)),
    ('Bankline raw/processed window and warning',lambda:migration(True,False)),
    ('Centerline missing intersections preserved only in raw',lambda:migration(False,True)),
    ('Bankline missing intersections preserved only in raw',lambda:migration(True,True)),
]:
    check(name,fn)
print('RESULT: {}/{} tests passed'.format(sum(results),len(results)))
print('Outputs retained at:',OUT)
