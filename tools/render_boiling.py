"""pvpython render.py <case.foam> <outdir> : cuadros 1920x1080 en blanco y negro"""
import sys, os
from paraview.simple import *
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
r = OpenFOAMReader(FileName=src); r.CaseType = 'Decomposed Case'
r.MeshRegions = ['internalMesh']; r.CellArrays = ['alpha.liquid', 'T']; r.UpdatePipelineInformation()
c2p = CellDatatoPointData(Input=r)
# 1 = vapor (blanco); líquido entre 0 (frío, negro) y 0.32 (caliente)
calc = Calculator(Input=c2p); calc.ResultArrayName = 'g'
calc.Function = '1-"alpha.liquid"'
v = CreateView('RenderView'); v.ViewSize = [1920, 1080]; v.OrientationAxesVisibility = 0
v.UseColorPaletteForBackground = 0; v.Background = [0.043, 0.043, 0.047]
d = Show(calc, v); ColorBy(d, ('POINTS', 'g'))
lut = GetColorTransferFunction('g')
lut.RGBPoints = [0.0, 0.043, 0.043, 0.047, 0.38, 0.043, 0.043, 0.047, 0.62, 0.94, 0.94, 0.95, 1.0, 0.94, 0.94, 0.95]
lut.ColorSpace = 'RGB'; d.SetScalarBarVisibility(v, False)
d.Interpolation = 'Flat'; d.Ambient = 1.0; d.Diffuse = 0.0
v.CameraParallelProjection = 1
v.CameraPosition = [0.1574, 0.08855, 1]; v.CameraFocalPoint = [0.1574, 0.08855, 0]; v.CameraViewUp = [0, 1, 0]
v.CameraParallelScale = 0.08855
ts = r.TimestepValues
t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
k = 0
t1 = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
for t in ts:
    if t > t1 + 1e-9: break
    if t < t0 - 1e-9: continue
    v.ViewTime = t
    SaveScreenshot(os.path.join(out, 'b_%04d.png' % k), v, ImageResolution=[1920, 1080]); k += 1
print('frames', k)
