"""Render: python3 render.py snap t1 t2 ... | python3 render.py  (600 fps -> 60 fps con motion blur real)"""
import sys, pathlib, subprocess
from concurrent.futures import ProcessPoolExecutor
A = pathlib.Path(__file__).parent; OUT = pathlib.Path(sys.argv[sys.argv.index('-o')+1]) if '-o' in sys.argv else A/'out'
HTML = '<body style="margin:0"><canvas id=c width=1080 height=1920></canvas><script>const CURVA=%s;\n%s</script>' % ((A/'curva.json').read_text(), (A/'escena.js').read_text())
SUB, FPS, DUR, NW = 10, 60, 12, 4
def frames(ts, name, out=None, **kw):
    (OUT/'escena.html').write_text(HTML) if out else None
    (OUT/f'{name}.txt').write_text(','.join(map(str, ts)))
    return subprocess.Popen(['node', str(A/'cuadros.js'), str(OUT/'escena.html'), str(OUT/f'{name}.txt')] + ([str(out)] if out else []), **kw)
def part(k):
    n = FPS*DUR//NW; f = OUT/f'p{k}.mkv'
    # obturador de 108 grados: las submuestras ocupan el 60 % del cuadro
    src = frames([(i+j/SUB*.6)/FPS for i in range(k*n, (k+1)*n) for j in range(SUB)], f't{k}', stdout=subprocess.PIPE)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS*SUB), '-i', '-', '-vf', f"scale=in_color_matrix=bt601:in_range=pc,format=gbrp,tmix=frames={SUB},select='eq(mod(n,{SUB}),{SUB-1})',setpts=N/{FPS}/TB,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", '-r', str(FPS), '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', str(f)], stdin=src.stdout)
    assert ff.wait() == 0 and src.wait() == 0; return f
if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:2] == ['snap']:
        frames([float(a) for a in sys.argv[2:] if a.replace('.', '').isdigit()], 'snap', OUT).wait()
    else:
        (OUT/'escena.html').write_text(HTML)
        with ProcessPoolExecutor(NW) as ex: fs = list(ex.map(part, range(NW)))
        (OUT/'l.txt').write_text(''.join(f"file '{f.resolve()}'\n" for f in fs))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', OUT/'l.txt', '-i', OUT/'musica.wav', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-t', str(DUR), '-movflags', '+faststart', OUT/'triweb-la-semilla.mp4'], check=True)
