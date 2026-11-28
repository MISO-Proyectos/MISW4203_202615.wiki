"""Corridas de Monkey (mismo comando y procedimiento de REC-02). Uso: monkey.py serial DEV salida semilla[:sufijo]..."""
import re, subprocess, sys, time
from datetime import datetime
from pathlib import Path
SERIAL, DEV, OUT = sys.argv[1], sys.argv[2], Path(sys.argv[3])
PKG = "co.edu.uniandes.misw4203.vinilos"
ADB = ["adb", "-s", SERIAL]

def sh(c):
    return subprocess.run(ADB + ["shell", c], capture_output=True, timeout=90).stdout.decode("utf-8", "replace").strip()

def note(m):
    print(m, flush=True)
    with open(OUT / f"tiempos-{DEV}.txt", "a", encoding="utf-8") as f:
        f.write(m + "\n")

def estado():
    return sh("dumpsys battery | grep level; settings get global wifi_on; settings get global airplane_mode_on").replace("\r", "").replace("\n", " ")

def red_normal():
    """Cada semilla arranca sin modo avión y con wifi; se anota si Monkey los había cambiado."""
    antes = sh("settings get global airplane_mode_on; settings get global wifi_on").split()
    if antes[:1] == ["0"] and antes[1:] != ["0"]:
        return
    note(f"  red cambiada antes de la corrida (avion wifi = {antes}); se restablece")
    if int(sh("getprop ro.build.version.sdk")) >= 28:
        sh("cmd connectivity airplane-mode disable; svc wifi enable")
    else:
        subprocess.run(ADB + ["root"], capture_output=True); time.sleep(4)
        sh("settings put global airplane_mode_on 0; am broadcast -a android.intent.action.AIRPLANE_MODE --ez state false; svc wifi enable")
        subprocess.run(ADB + ["unroot"], capture_output=True); time.sleep(4)
    time.sleep(10)

for arg in sys.argv[4:]:
    seed, _, suf = arg.partition(":")
    name = f"{DEV}-{seed}{'-' + suf if suf else ''}"
    sh("input keyevent KEYCODE_WAKEUP")
    red_normal()
    sh(f"am force-stop {PKG}")
    sh("logcat -c")
    lc = open(OUT / f"logcat-{name}.txt", "wb")
    cat = subprocess.Popen(ADB + ["logcat", "-v", "threadtime"], stdout=lc, stderr=subprocess.STDOUT)
    time.sleep(1)
    note(f"monkey {name} inicio {datetime.now():%Y-%m-%d %H:%M:%S} estado[bateria wifi avion] {estado()}")
    t0 = time.time()
    with open(OUT / f"monkey-{name}.txt", "wb") as mk:
        try:
            rc = subprocess.run(ADB + ["shell", f"monkey -p {PKG} -s {seed} --throttle 200 --pct-syskeys 0 -v -v 5000"],
                                stdout=mk, stderr=subprocess.STDOUT, timeout=2400).returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
    dur = int(time.time() - t0)
    time.sleep(8)
    cat.kill(); cat.wait(); lc.close()
    note(f"monkey {name} fin {datetime.now():%Y-%m-%d %H:%M:%S} duracion_s {dur} rc {rc} estado {estado()}")
    sh(f"am force-stop {PKG}")
    m = (OUT / f"monkey-{name}.txt").read_text("utf-8", "replace")
    log = (OUT / f"logcat-{name}.txt").read_text("utf-8", "replace")
    inj = re.findall(r"Events injected: (\d+)", m)
    abort = [l for l in m.splitlines() if re.match(r"\s*(// CRASH|// NOT RESPONDING|\*\* Monkey aborted|\*\* System appears)", l)]
    fatal = re.findall(r"FATAL EXCEPTION.*\n.*?Process: ([\w.:]+)", log)
    anr = re.findall(r"ANR in ([^\r\n]+)", log)
    note(f"  eventos {inj[-1] if inj else '?'} terminado {'Monkey finished' in m} abortos {abort[:4]} FATAL {fatal} ANR {anr}")
    note(f"  LeakCanary: cambios {len(re.findall('Switch:', m))} a_leakcanary {len([l for l in m.splitlines() if 'Switch:' in l and 'leakcanary' in l.lower()])}")
