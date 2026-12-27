#!/usr/bin/env python3
"""A real place for a Short: measured heights and a cloud-free satellite picture, both free to use.

  python3 real/place.py <lat> <lon> <width_km> <height_km> <out folder> [--years 2022-2026] [--months 7,8] [--sea 2] [--mix 9]

Writes dem.png (heights + water mask), tci.jpg (true colour), ir.jpg (infrared: living forest is red) and place.json
(size in metres, picture date, credit line). x = east, z = south, both in metres from the centre.
--mix 9 = for cloudy places: nine pictures are laid over each other and every pixel comes from a clear one.
Heights: Terrain Tiles on AWS (USGS, SRTM and others). Pictures: Copernicus Sentinel-2, 10 m per pixel."""
import argparse, concurrent.futures as cf, io, json, math, os, re, urllib.request
import numpy as np, rasterio
from PIL import Image
from rasterio.enums import Resampling
from rasterio.transform import from_bounds as grid, from_origin
from rasterio.warp import reproject, transform, transform_bounds
from rasterio.windows import from_bounds

S2 = 'https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
DEM = 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium'
get = lambda u: urllib.request.urlopen(u, timeout=60).read()


def tiles(b, zone, north):
    """MGRS names of the 100 km squares under the box (one UTM zone only)."""
    cols = ['ABCDEFGH', 'JKLMNPQR', 'STUVWXYZ'][(zone - 1) % 3]; rows = 'ABCDEFGHJKLMNPQRSTUV'; out = set()
    for e in (b[0], b[2]):
        for n in (b[1], b[3]):
            la = transform(f'EPSG:{(32600 if north else 32700) + zone}', 'EPSG:4326', [e], [n])[1][0]
            band = 'CDEFGHJKLMNPQRSTUVWX'[min(19, int((la + 80) // 8))]
            out.add((zone, band, cols[int(e // 1e5) - 1] + rows[(int(n % 2e6 // 1e5) + (5 if zone % 2 == 0 else 0)) % 20]))
    return sorted(out)


def scenes(t, years, months):
    z, band, sq = t; found = []
    def month(y, m):
        x = get(f'{S2}?list-type=2&prefix=sentinel-s2-l2a-cogs/{z}/{band}/{sq}/{y}/{m}/&delimiter=/').decode()
        return re.findall(r'<Prefix>([^<]*_L2A/)</Prefix>', x)
    def info(p):
        try: q = json.loads(get(f"{S2}{p}{p.split('/')[-2]}.json"))['properties']
        except Exception: return None
        return (q.get('s2:nodata_pixel_percentage', 0) > 5, q.get('eo:cloud_cover', 100), p)
    with cf.ThreadPoolExecutor(12) as e:
        ps = [p for r in e.map(lambda a: month(*a), [(y, m) for y in years for m in months]) for p in r]
        found = sorted(x for x in e.map(info, ps) if x)
    return found


def main():
    a = argparse.ArgumentParser(); [a.add_argument(k, type=float) for k in ('lat', 'lon', 'w', 'h')]
    a.add_argument('out'); a.add_argument('--years', default='2022-2026'); a.add_argument('--months', default='1,2,3,4,5,6,7,8,9,10,11,12'); a.add_argument('--sea', type=float, default=2, help='land is never lower than this (m)'); a.add_argument('--mix', type=int, default=1); o = a.parse_args()
    zone = int((o.lon + 180) // 6) + 1; crs = f'EPSG:{(32600 if o.lat >= 0 else 32700) + zone}'; y0, y1 = map(int, o.years.split('-'))
    cx, cy = (v[0] for v in transform('EPSG:4326', crs, [o.lon], [o.lat])); W, H = round(o.w * 1000 / 40) * 40, round(o.h * 1000 / 40) * 40
    b = (cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2); os.makedirs(o.out, exist_ok=True); nx, ny = W // 10, H // 10
    band = {k: np.zeros((ny, nx), 'f4') for k in ('B02', 'B03', 'B04', 'B08')}; tci = np.zeros((3, ny, nx), 'u1'); have = np.zeros((ny, nx), bool); dates = []
    names = ['TCI', 'B02', 'B03', 'B04', 'B08']
    def read(q):
        with rasterio.open(S2 + q[0] + q[1] + '.tif') as s: return s.read(window=from_bounds(*b, s.transform), boundless=True, fill_value=0, out_shape=(s.count, ny, nx), resampling=Resampling.bilinear)
    for t in tiles(b, zone, o.lat >= 0):
        ps = [p for _, _, p in scenes(t, range(y0, y1 + 1), [int(m) for m in o.months.split(',')])][:max(6, o.mix)]
        if o.mix > 1:  # clouds are bright and their shadows dark: take the picture that is third darkest of nine in blue
            with cf.ThreadPoolExecutor(10) as e: S = list(e.map(read, [(p, n) for p in ps for n in names]))
            S = [S[i:i + 5] for i in range(0, len(S), 5)]; blue = np.stack([np.where(x[0].sum(0) > 0, x[1][0].astype('f4'), 9e4) for x in S])
            pick = np.argsort(blue, 0)[min(len(S) - 1, round(len(S) * .3))]; new = (np.take_along_axis(blue, pick[None], 0)[0] < 9e4) & ~have; ch = lambda k, c=0: np.take_along_axis(np.stack([x[k][c] for x in S]), pick[None], 0)[0]
            for c in range(3): tci[c][new] = ch(0, c)[new]
            for i, k in enumerate(names[1:]): band[k][new] = ch(i + 1)[new]
            have |= new; dates += [re.search(r'_(20\d{6})_', p)[1] for p in ps]; print(t, len(ps), 'pictures mixed'); continue
        for p in ps:
            with cf.ThreadPoolExecutor(5) as e: c, *bs = e.map(read, [(p, n) for n in names])
            new = (c.sum(0) > 0) & ~have
            if new.sum() < .02 * have.size: continue
            tci[:, new] = c[:, new]; have |= new; dates.append(re.search(r'_(20\d{6})_', p)[1]); print(p.split('/')[-2], f'covers {new.mean() * 100:.0f} %')
            for k, v in zip(names[1:], bs): band[k][new] = v[0][new]
            if have.mean() > .98: break
    if have.mean() < .9: raise SystemExit(f'only {have.mean() * 100:.0f} % of the place has a picture: widen --years or --months')
    # heights
    z = 13; n = 2 ** z; ll = transform_bounds(crs, 'EPSG:4326', *b); X = lambda lo: (lo + 180) / 360 * n; Y = lambda la: (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
    xs, ys = range(int(X(ll[0])), int(X(ll[2])) + 1), range(int(Y(ll[3])), int(Y(ll[1])) + 1); M = np.zeros((len(ys) * 256, len(xs) * 256), 'f4')
    def tile(q):
        p = np.asarray(Image.open(io.BytesIO(get(f'{DEM}/{z}/{q[0]}/{q[1]}.png'))).convert('RGB')).astype('f4'); return q, p[..., 0] * 256 + p[..., 1] + p[..., 2] / 256 - 32768
    with cf.ThreadPoolExecutor(12) as e:
        for (x, y), p in e.map(tile, [(x, y) for x in xs for y in ys]): M[(y - ys[0]) * 256:(y - ys[0] + 1) * 256, (x - xs[0]) * 256:(x - xs[0] + 1) * 256] = p
    R = 6378137 * math.pi; r = 2 * R / n / 256; D = np.zeros((ny // 2, nx // 2), 'f4')
    reproject(M, D, src_transform=from_origin(xs[0] * 256 * r - R, R - ys[0] * 256 * r, r, r), src_crs='EPSG:3857', dst_transform=grid(*b, nx // 2, ny // 2), dst_crs=crs, resampling=Resampling.bilinear)
    # water: dark in infrared, and flat
    g, nir = band['B03'], band['B08']; wet = ((g - nir) / (g + nir + 1) > .05) & (nir < 1200); wet = wet.reshape(ny // 2, 2, nx // 2, 2).mean((1, 3)); gy, gx = np.gradient(D, 20.); wet = np.where(np.hypot(gx, gy) < .25, wet, 0)
    sea = (wet > .5) & (D < 12); E = np.where(sea, -25, np.maximum(D, o.sea)); lo, span = float(min(-30, E.min())), float(max(500, E.max() + 60 - min(-30, E.min())))
    v = ((E - lo) / span * 65535).astype('u2'); Image.fromarray(np.stack([v >> 8, v & 255, (wet * 255).astype('u2')], -1).astype('u1')).save(f'{o.out}/dem.png')
    Image.fromarray(tci.transpose(1, 2, 0)).save(f'{o.out}/tci.jpg', quality=93)
    st = lambda x, p, q: np.clip((x - p) / (q - p), 0, 1) ** .8
    Image.fromarray((np.stack([st(nir, 300, 4800), st(band['B04'], 150, 2200), st(g, 200, 2200)], -1) * 255).astype('u1')).save(f'{o.out}/ir.jpg', quality=92)
    yrs = sorted({d[:4] for d in dates}); json.dump(dict(lat=o.lat, lon=o.lon, W=W, H=H, zmin=lo, zspan=span, crs=crs, centre=[cx, cy], dates=sorted(set(dates)), highest=float(D.max()),
        credit=f'Real terrain: Terrain Tiles heights, Copernicus Sentinel-2 image ({"-".join(dict.fromkeys([yrs[0], yrs[-1]]))}).'), open(f'{o.out}/place.json', 'w'), indent=1)
    print('place ready:', o.out, W, 'x', H, 'm, highest point', round(float(D.max())), 'm')


if __name__ == '__main__': main()
