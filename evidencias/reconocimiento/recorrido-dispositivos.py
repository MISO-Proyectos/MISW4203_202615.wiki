"""Recorrido sistemático de Vinilos con adb y uiautomator (REC-04).

Fase 1 (bfs): desde la selección de rol y con cada rol, recorre en anchura cada elemento
clicable de cada pantalla. Un estado es (rol, pantalla) y se expande una sola vez.
Fase 2 (formularios): llena HU07 a HU11 con datos inválidos y válidos, solo sobre
registros creados para esta prueba.

Uso: python recorrido.py bfs|formularios <carpeta_de_salida>

Varios dispositivos: ANDROID_SERIAL elige el dispositivo (lo lee adb), DISPOSITIVO va en el nombre
de los archivos y LIMITE_S corta la fase bfs guardando lo alcanzado. Los deslizamientos se
calculan según el tamaño de pantalla (las medidas originales eran de 1080x2424).
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from collections import deque
from datetime import datetime
from pathlib import Path

PKG = "co.edu.uniandes.misw4203.vinilos"
ACTIVITY = PKG + "/.MainActivity"
API = "http://localhost:3000"
MAX_DEPTH = 5
ROLES = ["Visitante", "Coleccionista"]

OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
DEV = os.environ.get("DISPOSITIVO", "")
SUF = "-" + DEV if DEV else ""
LIMITE_S = int(os.environ.get("LIMITE_S", "2400"))
LOG = open(OUT / f"recorrido-{sys.argv[1]}{SUF}.log", "w", encoding="utf-8")


def log(msg):
    line = f"{datetime.now():%H:%M:%S} {msg}"
    print(line, flush=True)
    LOG.write(line + "\n")
    LOG.flush()


def adb(*args):
    return subprocess.run(["adb", *args], capture_output=True, timeout=90).stdout.decode("utf-8", "replace")


def sh(cmd):
    return adb("shell", cmd)


SDK = int(sh("getprop ro.build.version.sdk").strip())
ANCHO, ALTO = map(int, re.findall(r"(\d+)x(\d+)", sh("wm size"))[-1]) if SDK >= 18 else (1080, 2424)


def sx(x):
    return x * ANCHO // 1080


def sy(y):
    return y * ALTO // 2424


def swipe(y1, y2, ms):
    sh(f"input swipe {sx(540)} {sy(y1)} {sx(540)} {sy(y2)} {ms}")


def short(rid):
    return rid.split("/", 1)[-1] if rid else ""


class Node:
    def __init__(self, el):
        a = el.attrib
        self.el = el
        self.id = short(a.get("resource-id", ""))
        self.text = a.get("text", "")
        self.desc = a.get("content-desc", "")
        self.cls = a.get("class", "").split(".")[-1]
        self.pkg = a.get("package", "")
        self.clickable = a.get("clickable") == "true"
        self.enabled = a.get("enabled") == "true"
        x1, y1, x2, y2 = map(int, re.findall(r"-?\d+", a.get("bounds", "[0,0][0,0]")))
        self.bounds = (x1, y1, x2, y2)
        self.center = ((x1 + x2) // 2, (y1 + y2) // 2)

    def label(self):
        if self.cls.endswith("EditText") or self.cls.endswith("TextView") and self.id.endswith("Input"):
            return self.id
        if self.desc:
            return self.desc
        if self.text:
            return self.text
        for el in self.el.iter("node"):
            t = el.attrib.get("text") or el.attrib.get("content-desc")
            if t:
                return t
        return self.id or self.cls


def dump_once():
    if SDK >= 24:
        raw = adb("exec-out", "uiautomator", "dump", "/dev/tty")
    else:
        sh("rm /data/local/tmp/window_dump.xml; uiautomator dump /data/local/tmp/window_dump.xml")
        raw = adb("exec-out", "cat", "/data/local/tmp/window_dump.xml")
    start, end = raw.find("<?xml"), raw.rfind("</hierarchy>")
    if start < 0 or end < 0:
        return None
    root = ET.fromstring(raw[start:end + len("</hierarchy>")])
    return [Node(el) for el in root.iter("node")]


def dump():
    """Volcado estable: reintenta mientras haya indicador de carga."""
    nodes = None
    for _ in range(8):
        nodes = dump_once()
        if nodes is not None and not any(n.id in ("loadingIndicator", "savingIndicator") for n in nodes):
            return nodes
        time.sleep(0.7)
    return nodes or []


def screen(nodes):
    ids = {n.id for n in nodes}
    pkgs = {n.pkg for n in nodes}
    if PKG not in pkgs:
        return "Fuera de la app (" + ", ".join(sorted(p for p in pkgs if p)) + ")"
    title = next((n.text for n in nodes if n.id == "topBarTitle"), None)
    if "visitorCard" in ids:
        return "Selección de rol"
    if "confirm_button" in ids or any(i.startswith("mtrl_") for i in ids):
        return "Selector de fecha"
    if title:
        names = {"Álbumes": "Catálogo de álbumes", "Artistas": "Listado de artistas",
                 "Coleccionistas": "Listado de coleccionistas", "Detalle del álbum": "Detalle de álbum",
                 "Detalle del artista": "Detalle de artista",
                 "Detalle del coleccionista": "Detalle de coleccionista",
                 "Agregar álbum": "Crear álbum"}
        return names.get(title, title)
    if any(n.cls == "ListView" for n in nodes):
        return "Lista desplegable"
    if any("leak" in (n.text + n.desc).lower() for n in nodes):
        return "LeakCanary"
    return "Otra ventana"


def role_of(nodes):
    chip = next((n for n in nodes if n.id == "roleChip"), None)
    if chip is None:
        return None
    text = chip.text + " " + chip.desc
    return "Coleccionista" if "Coleccionista" in text else "Visitante"


def tap(node):
    sh(f"input tap {node.center[0]} {node.center[1]}")
    time.sleep(0.8)


def back():
    sh("input keyevent KEYCODE_BACK")
    time.sleep(0.8)


def swipe_up():
    swipe(1750, 850, 600)
    time.sleep(0.6)


def swipe_down():
    swipe(850, 1750, 200)
    time.sleep(0.4)


def keyboard_shown():
    return "mInputShown=true" in sh("dumpsys input_method | grep mInputShown")


def hide_keyboard():
    if keyboard_shown():
        back()


def restart():
    sh(f"am force-stop {PKG}")
    sh(f"am start -W -n {ACTIVITY}")
    time.sleep(1.2)
    return dump()


def actions_of(nodes):
    out = []
    for n in nodes:
        if n.pkg != PKG or not n.clickable or not n.enabled:
            continue
        if n.bounds[3] - n.bounds[1] < 20:
            continue
        out.append(((n.id or n.cls, n.label()), n))
    return out


def all_actions():
    """Elementos clicables de la pantalla actual, bajando hasta que no aparezcan nuevos."""
    found = []
    nodes = dump()
    prev = None
    for _ in range(8):
        for key, _n in actions_of(nodes):
            if key not in found:
                found.append(key)
        signature = [(n.id, n.text, n.bounds) for n in nodes]
        if signature == prev:
            break
        prev = signature
        if not any(n.el.attrib.get("scrollable") == "true" for n in nodes):
            break
        swipe_up()
        nodes = dump()
    return found


def find(key, nodes=None):
    """Busca el elemento; si no está visible, vuelve arriba y baja."""
    nodes = nodes or dump()
    for k, n in actions_of(nodes):
        if k == key:
            return n
    if not any(n.el.attrib.get("scrollable") == "true" for n in nodes):
        return None
    for _ in range(4):
        swipe_down()
    for _ in range(8):
        for k, n in actions_of(dump()):
            if k == key:
                return n
        swipe_up()
    return None


def go(role, path):
    nodes = restart()
    card = "visitorCard" if role == "Visitante" else "collectorCard"
    if path is None:
        return nodes
    tap(next(n for n in nodes if n.id == card))
    for key in path:
        node = find(key)
        if node is None:
            return None
        tap(node)
    return dump()


def shot(name):
    data = subprocess.run(["adb", "exec-out", "screencap", "-p"], capture_output=True, timeout=60).stdout
    (OUT / name).write_bytes(data)


def bfs():
    transitions, states, notes = [], [], []
    started = time.time()
    n_actions = 0
    log(f"dispositivo {DEV}: API {SDK}, pantalla {ANCHO}x{ALTO}, límite {LIMITE_S} s")
    cortado = False
    for role in ROLES:
        if time.time() - started > LIMITE_S:
            cortado = True
            notes.append(f"[{role}] sin recorrer: se llegó al límite de tiempo")
            log(notes[-1])
            continue
        # La selección de rol se prueba como estado inicial de cada rol
        card = "visitorCard" if role == "Visitante" else "collectorCard"
        nodes = restart()
        log(f"[{role}] estado: Selección de rol; elementos: {[k for k, _ in actions_of(nodes)]}")
        states.append({"rol": role, "pantalla": "Selección de rol", "profundidad": 0})
        node = next(n for n in nodes if n.id == card)
        tap(node)
        first = screen(dump())
        transitions.append({"rol": role, "desde": "Selección de rol", "accion": role, "hasta": first})
        log(f"[{role}] Selección de rol --{role}--> {first}")
        n_actions += 1
        seen = {first}
        queue = deque([(first, [], 1)])
        while queue and not cortado:
            name, path, depth = queue.popleft()
            nodes = go(role, path)
            if nodes is None or screen(nodes) != name:
                notes.append(f"[{role}] no se pudo volver a {name}")
                log(notes[-1])
                continue
            keys = all_actions()
            states.append({"rol": role, "pantalla": name, "profundidad": depth, "elementos": len(keys)})
            log(f"[{role}] estado: {name} (profundidad {depth}); {len(keys)} elementos: {[k[1] for k in keys]}")
            at_state = False
            for key in keys:
                if time.time() - started > LIMITE_S:
                    cortado = True
                    notes.append(f"[{role}] cortado por el límite de tiempo en {name}")
                    log(notes[-1])
                    break
                if not at_state and go(role, path) is None:
                    notes.append(f"[{role}] no se pudo volver a {name}")
                    break
                node = find(key)
                if node is None:
                    notes.append(f"[{role}] {name}: no se encontró {key[1]}")
                    log(notes[-1])
                    at_state = False
                    continue
                tap(node)
                n_actions += 1
                after = dump()
                target = screen(after)
                new_role = role_of(after)
                transitions.append({"rol": role, "desde": name, "accion": key[1], "id": key[0], "hasta": target})
                log(f"[{role}] {name} --{key[1]} ({key[0]})--> {target}")
                if new_role and new_role != role:
                    notes.append(f"[{role}] el rol cambió a {new_role} después de {key[1]} en {name}")
                    log(notes[-1])
                if target.startswith(("Fuera", "Otra", "LeakCanary")):
                    shot(f"inesperada-{len(transitions)}.png")
                app_screen = not target.startswith(("Fuera", "Otra", "Lista desplegable", "LeakCanary"))
                if app_screen and target != "Selección de rol" and target not in seen and depth < MAX_DEPTH:
                    seen.add(target)
                    queue.append((target, path + [key], depth + 1))
                if target == name:
                    hide_keyboard()
                    at_state = screen(dump()) == name
                else:
                    back()
                    current = screen(dump())
                    transitions.append({"rol": role, "desde": target, "accion": "Atrás", "hasta": current})
                    log(f"[{role}] {target} --Atrás--> {current}")
                    at_state = current == name
    elapsed = int(time.time() - started)
    (OUT / f"recorrido-bfs{SUF}.json").write_text(json.dumps(
        {"dispositivo": DEV, "api": SDK, "pantalla": f"{ANCHO}x{ALTO}", "cortado": cortado, "duracion_s": elapsed, "acciones": n_actions, "estados": states,
         "transiciones": transitions, "notas": notes}, ensure_ascii=False, indent=1), encoding="utf-8")
    log(f"FIN duracion_s={elapsed} acciones={n_actions} estados={len(states)} "
        f"transiciones={len(transitions)} notas={len(notes)}")


# ---------- Fase 2: formularios ----------

def api(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.loads(res.read().decode())


def by_id(rid, scrolls=8):
    for _ in range(4):
        nodes = dump()
        n = next((x for x in nodes if x.id == rid and x.bounds[3] - x.bounds[1] > 20), None)
        if n:
            return n
        break
    for direction, times in ((swipe_down, 3), (swipe_up, scrolls)):
        for _ in range(times):
            direction()
            n = next((x for x in dump() if x.id == rid and x.bounds[3] - x.bounds[1] > 20), None)
            if n:
                return n
    raise RuntimeError("no se encontró " + rid)


def tapado(x, nodes):
    """El botón flotante «Agregar álbum» puede quedar encima de la última tarjeta visible."""
    f = next((y for y in nodes if y.id == "addAlbumButton"), None)
    return bool(f) and f.bounds[0] <= x.center[0] <= f.bounds[2] and f.bounds[1] <= x.center[1] <= f.bounds[3]


def by_text(text, scrolls=8):
    for i in range(scrolls + 1):
        nodes = dump()
        n = next((x for x in nodes if x.text == text and x.id != "topBarTitle" and not tapado(x, nodes)), None)
        if n:
            return n
        if i < scrolls:
            swipe_up()
    raise RuntimeError("no se encontró el texto " + text)


def type_in(rid, value):
    tap(by_id(rid))
    if SDK >= 31:
        sh("input keycombination KEYCODE_CTRL_LEFT KEYCODE_A")
    else:
        sh("input keyevent KEYCODE_MOVE_END")
    sh("input keyevent KEYCODE_DEL")
    sh("input text '%s'" % value.replace(" ", "%s"))
    time.sleep(0.4)
    hide_keyboard()


def dump_windows():
    """Volcado de todas las ventanas: las listas desplegables son una ventana aparte."""
    if SDK < 30:
        return dump_once() or []
    raw = adb("exec-out", "uiautomator", "dump", "--windows", "/dev/tty")
    start, end = raw.find("<?xml"), raw.rfind("</displays>")
    if start < 0 or end < 0:
        return []
    return [Node(el) for el in ET.fromstring(raw[start:end + len("</displays>")]).iter("node")]


LISTAS = {"genreInput": ["Clásica", "Salsa", "Rock", "Folk"],
          "recordLabelInput": ["Sony Music", "EMI", "Discos Fuentes", "Elektra", "Fania Records"]}


def choose_por_posicion(rid, option):
    """Android 5.1: uiautomator no ve la lista desplegable. Se toca la opción según el marco de
    la ventana emergente (dumpsys window) y se comprueba que el campo quede con ese valor."""
    opciones = LISTAS.get(rid) or [c["name"] for c in api("/collectors")]
    i, n = opciones.index(option), len(opciones)
    tap(by_id(rid))
    time.sleep(1.0)
    bloque = next(b for b in sh("dumpsys window windows").split("Window #")[1:] if "PopupWindow" in b.split("\n")[0])
    x1, y1, x2, y2 = map(int, re.search(r"mFrame=\[(\d+),(\d+)\]\[(\d+),(\d+)\]", bloque).groups())
    alto, margen = 118, 80  # alto de cada opción y centro de la primera, a 420 dpi
    y = y1 + margen + alto * i
    if y > y2 - 40:  # la opción no se ve: se baja la lista y se cuenta desde el final
        for _ in range(3):
            sh(f"input swipe {(x1 + x2) // 2} {y2 - 40} {(x1 + x2) // 2} {y1 + 40} 300")
        time.sleep(0.5)
        y = y2 - margen - alto * (n - 1 - i)
    sh(f"input tap {(x1 + x2) // 2} {y}")
    time.sleep(0.8)
    campo = next((x for x in dump() if x.id == rid), None)
    if campo is None or campo.text != option:
        raise RuntimeError(f"la opción {option} no quedó elegida (campo: {campo and campo.text})")


def choose(rid, option):
    if SDK < 30:
        return choose_por_posicion(rid, option)
    tap(by_id(rid))
    time.sleep(0.5)
    for _ in range(5):
        n = next((x for x in dump_windows() if x.text == option and x.pkg == PKG), None)
        if n:
            tap(n)
            return
        swipe(1900, 1600, 500)
    raise RuntimeError("no se encontró la opción " + option)


def messages():
    """Textos de error y avisos visibles, recorriendo la pantalla."""
    words = ("obligatori", "formato", "válido", "posterior", "No se pudo", "agregado", "creado", "ya ",
             "Completa", "Elige", "Selecciona una", "mayor", "entero", "publicado")
    found = []
    def collect():
        for n in dump():
            if n.id in ("topBarTitle",) or n.cls.endswith("EditText"):
                continue
            if n.id in ("textinput_error", "snackbar_text") or any(w in n.text for w in words):
                if n.text and n.text not in found:
                    found.append(n.text)
    collect()
    for _ in range(3):
        swipe_down()
    collect()
    for _ in range(2):
        swipe_up()
        collect()
    return found


results = []


def check(case, action):
    try:
        action()
        time.sleep(1.0)
        nodes = dump()
        where = screen(nodes)
        snack = [n.text for n in nodes if n.id == "snackbar_text"]
        msgs = snack if snack and where.startswith("Detalle") or snack and where.startswith("Cat") else messages()
        results.append({"caso": case, "pantalla_final": where, "mensajes": msgs})
        log(f"{case} -> {where} | {msgs}")
    except Exception as exc:  # se registra y se sigue con el siguiente caso
        shot("falla-" + re.sub(r"\W+", "-", case)[:50] + ".png")
        results.append({"caso": case, "error_del_script": str(exc)})
        log(f"{case} -> ERROR DEL SCRIPT: {exc}")


def press(rid):
    hide_keyboard()
    tap(by_id(rid))


def open_collector_role():
    nodes = restart()
    tap(next(n for n in nodes if n.id == "collectorCard"))
    dump()


def open_album(name):
    open_collector_role()
    tap(by_text(name))
    dump()


def formularios():
    started = time.time()
    stamp = f"{DEV} {datetime.now():%H%M}".strip()
    album = f"Reco Album {stamp}"
    collector = api("/collectors", {"name": f"Reco Coleccionista {stamp}", "telephone": "3000000000",
                                    "email": "reco@example.com"})
    musician = api("/musicians", {"name": f"Reco Artista {stamp}", "image": "https://example.com/a.png",
                                  "description": "Registro de prueba de reconocimiento",
                                  "birthDate": "1990-01-01T00:00:00.000Z"})
    log(f"datos propios: coleccionista {collector['id']} '{collector['name']}', músico {musician['id']} "
        f"'{musician['name']}', álbum '{album}'")

    # HU07
    open_collector_role()
    press("addAlbumButton")
    check("HU07 inválido: guardar vacío", lambda: press("saveButton"))

    def fill_album(url):
        open_collector_role()
        press("addAlbumButton")
        type_in("nameInput", album)
        type_in("coverInput", url)
        tap(by_id("releaseDateInput"))
        time.sleep(0.8)
        day = next(n for n in dump() if n.text == "1")
        tap(day)
        tap(next(n for n in dump() if n.id == "confirm_button"))
        choose("genreInput", "Rock")
        choose("recordLabelInput", "EMI")
        type_in("descriptionInput", "Album de la prueba de reconocimiento")
        press("saveButton")

    check("HU07 inválido: URL sin formato", lambda: fill_album("portada"))
    check("HU07 válido", lambda: fill_album("https://example.com/portada.png"))
    # El teclado puede autocorregir el texto: se usa el nombre tal como quedó guardado
    guardado = next((a["name"] for a in api("/albums") if a["name"].endswith(stamp)), None)
    if guardado and guardado != album:
        log(f"el teclado cambió el nombre del álbum: '{album}' quedó como '{guardado}'")
        album = guardado

    # HU08
    def track(name, duration):
        open_album(album)
        press("addTrackButton")
        if name:
            type_in("trackNameInput", name)
        if duration:
            type_in("trackDurationInput", duration)
        press("saveTrackButton")

    check("HU08 inválido: guardar vacío", lambda: track("", ""))
    check("HU08 inválido: duración 3:75", lambda: track("Reco Track", "3:75"))
    check("HU08 válido", lambda: track("Reco Track", "3:45"))

    # HU09
    def comment(fill):
        open_album(album)
        press("addCommentButton")
        if fill:
            choose("collectorInput", collector["name"])
            bar = by_id("ratingBar")
            x1, y1, x2, y2 = bar.bounds
            sh(f"input tap {x1 + int((x2 - x1) * 0.7)} {(y1 + y2) // 2}")
            time.sleep(0.5)
            type_in("descriptionInput", "Comentario de reconocimiento")
        press("saveButton")

    check("HU09 inválido: guardar vacío", lambda: comment(False))
    check("HU09 válido", lambda: comment(True))

    # HU11
    def collection(price, fill=True):
        open_album(album)
        press("addToCollectionButton")
        if fill:
            choose("collectorInput", collector["name"])
            type_in("priceInput", price)
            press("statusActiveButton")
        press("saveButton")

    check("HU11 inválido: guardar vacío", lambda: collection("", fill=False))
    check("HU11 inválido: precio 0", lambda: collection("0"))
    check("HU11 válido", lambda: collection("25000"))
    check("HU11 inválido: álbum repetido", lambda: collection("25000"))

    # HU10
    def favorite(fill):
        open_collector_role()
        tap(next(n for n in dump() if n.id == "artistListFragment"))
        tap(by_text(musician["name"]))
        press("addFavoriteButton")
        if fill:
            choose("collectorInput", collector["name"])
        press("saveButton")

    check("HU10 inválido: sin coleccionista", lambda: favorite(False))
    check("HU10 válido", lambda: favorite(True))
    check("HU10 inválido: artista repetido", lambda: favorite(True))

    found = next((a for a in api("/albums") if a["name"] == album), None)
    detail = api(f"/albums/{found['id']}") if found else {}
    verification = {
        "album": found and {"id": found["id"], "tracks": [t["name"] for t in detail.get("tracks", [])],
                            "comentarios": len(detail.get("comments", []))},
        "coleccion": api(f"/collectors/{collector['id']}/albums"),
        "favoritos": [p["name"] for p in api(f"/collectors/{collector['id']}/performers")],
    }
    log("verificación en el backend: " + json.dumps(verification, ensure_ascii=False))
    (OUT / f"recorrido-formularios{SUF}.json").write_text(json.dumps(
        {"duracion_s": int(time.time() - started), "casos": results, "verificacion": verification},
        ensure_ascii=False, indent=1), encoding="utf-8")
    log(f"FIN duracion_s={int(time.time() - started)}")


if __name__ == "__main__":
    {"bfs": bfs, "formularios": formularios}[sys.argv[1]]()
